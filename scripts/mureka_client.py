#!/usr/bin/env python3
"""Mureka 官方 API 一键闭环适配器（仅 Python 标准库）。

凭据只从环境变量 MUREKA_API_KEY 读取，不落盘、不进交付物、不打印。
所有可能产生扣费的子命令默认 dry-run，只有显式传入 --confirm-paid 才发起 POST。
官方接口文档 https://platform.mureka.cn/docs/api/operations/post-v1-song-generate.html
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

DEFAULT_BASE = "https://api.mureka.cn"
TERMINAL_OK = "succeeded"
TERMINAL_BAD = {"failed", "timeouted", "cancelled"}

PRICE_NOTES = [
    "歌词生曲 auto/mureka-o2/mureka-8/mureka-9 为 ¥0.33/首，mureka-7.6 为 ¥0.25/首，mureka-9.5 为 ¥1/首，按 n 倍增",
    "提示词生曲 V7.6/O2/V8/V9 为 ¥2.0/首，V9.5 为 ¥3/首，按 n 倍增",
    "歌词生成 ¥0.08/首，单轨生成 ¥0.6/首，音乐转谱 ¥1.5/首",
    "分轨 audio-separation-1 ¥0.5/首，audio-separation-2 ¥3/首，audio-separation-3 ¥1.5/首",
    "纯音乐生成单价与起购充值以官方定价页当前显示为准 https://platform.mureka.cn/pricing",
]


def fail(msg, code=1):
    print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False))
    raise SystemExit(code)


def api_key():
    key = os.environ.get("MUREKA_API_KEY", "").strip()
    if not key:
        fail("未检测到环境变量 MUREKA_API_KEY。请自行在 shell 中设置，不要把密钥发给助手或写入文件。")
    return key


def request_json(method, path, body=None, base_url=DEFAULT_BASE, timeout=90):
    url = base_url.rstrip("/") + path
    data = None
    headers = {"Authorization": "Bearer " + api_key(), "Accept": "application/json"}
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        fail("HTTP %s %s" % (e.code, raw[:400]))
    except urllib.error.URLError as e:
        fail("网络请求失败: %s" % str(e.reason)[:200])
    try:
        return json.loads(raw)
    except ValueError:
        fail("响应不是合法 JSON: %s" % raw[:300])


def download_file(url, out_path, base_url=DEFAULT_BASE, timeout=180):
    headers = {"Authorization": "Bearer " + api_key()} if url.startswith(base_url.rstrip("/")) else {}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp, open(out_path, "wb") as f:
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                f.write(chunk)
    except urllib.error.HTTPError as e:
        fail("下载失败 HTTP %s" % e.code)
    except urllib.error.URLError as e:
        fail("下载失败: %s" % str(e.reason)[:200])
    return os.path.getsize(out_path)


def dry_run_report(action, payload, endpoint=None):
    print(json.dumps({
        "ok": True,
        "dry_run": True,
        "action": action,
        "endpoint": endpoint,
        "request_body": payload,
        "price_notes": PRICE_NOTES,
        "notice": "仅供确认报价与参数，未提交、未扣费。确认后加 --confirm-paid 执行。",
    }, ensure_ascii=False, indent=2))


def load_mureka_payload(prompts_path):
    cfg = json.loads(Path(prompts_path).read_text(encoding="utf-8"))
    m = cfg.get("mureka", {})
    endpoint = m.get("endpoint", "")
    if endpoint == "/v1/song/generate":
        payload = {
            "lyrics": m.get("lyrics") or "",
            "model": m.get("model", "auto"),
            "prompt": m.get("prompt", ""),
            "n": int(m.get("n", 1)),
            "stream": bool(m.get("stream", False)),
        }
        if m.get("gender"):
            payload["gender"] = m["gender"]
        if m.get("duration"):
            payload["duration"] = int(m["duration"])
        if not payload["lyrics"]:
            fail("歌词生曲需要 lyrics，请先填写 music-brief.json 的 lyrics 字段并重跑 build_prompt.py")
        return endpoint, "/v1/song/query/{task_id}", "song", payload
    if endpoint == "/v1/instrumental/generate":
        payload = {
            "model": m.get("model", "auto"),
            "prompt": m.get("prompt", ""),
            "n": int(m.get("n", 1)),
            "stream": bool(m.get("stream", False)),
        }
        if m.get("duration"):
            payload["duration"] = int(m["duration"])
        return endpoint, "/v1/instrumental/query/{task_id}", "instrumental", payload
    fail("无法识别 prompts.json 的 mureka.endpoint: %s" % endpoint)


def summarize_task(task):
    choices = []
    for c in task.get("choices") or []:
        choices.append({
            "id": c.get("id"),
            "url": c.get("url"),
            "wav_url": c.get("wav_url"),
            "flac_url": c.get("flac_url"),
            "duration": c.get("duration"),
            "lyrics_sections": c.get("lyrics_sections"),
        })
    return {
        "task_id": task.get("id"),
        "status": task.get("status"),
        "model": task.get("model"),
        "watermarked": task.get("watermarked"),
        "failed_reason": task.get("failed_reason"),
        "choices": choices,
    }


def cmd_lyrics(a):
    payload = {"prompt": a.prompt}
    if not a.confirm_paid:
        return dry_run_report("lyrics", payload, "/v1/lyrics/generate")
    r = request_json("POST", "/v1/lyrics/generate", payload, a.base_url)
    print(json.dumps({"ok": True, "title": r.get("title"), "lyrics": r.get("lyrics")}, ensure_ascii=False, indent=2))


def cmd_generate(a):
    endpoint, poll_ep, mode, payload = load_mureka_payload(a.prompts)
    if not a.confirm_paid:
        return dry_run_report("generate", payload, endpoint)
    r = request_json("POST", endpoint, payload, a.base_url)
    print(json.dumps({
        "ok": True, "mode": mode, "endpoint": endpoint, "poll_endpoint": poll_ep,
        "task": summarize_task(r), "price_notes": PRICE_NOTES,
    }, ensure_ascii=False, indent=2))


def cmd_poll(a):
    path = "/v1/%s/query/%s" % ("song" if a.mode == "song" else "instrumental", urllib.parse.quote(a.task_id))
    deadline = time.time() + a.timeout
    last = None
    while True:
        r = request_json("GET", path, base_url=a.base_url, timeout=30)
        last = r
        status = r.get("status")
        if status == TERMINAL_OK or status in TERMINAL_BAD:
            out = {"ok": status == TERMINAL_OK, "task": summarize_task(r)}
            if a.out:
                Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
            print(json.dumps(out, ensure_ascii=False, indent=2))
            if status != TERMINAL_OK:
                raise SystemExit(1)
            return
        if time.time() >= deadline:
            fail("轮询超时，最后状态 %s，任务 ID %s" % (status, a.task_id))
        time.sleep(a.interval)


def cmd_download(a):
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    size = download_file(a.url, str(out), a.base_url)
    print(json.dumps({"ok": True, "file": str(out), "bytes": size, "watermark_preserved": True}, ensure_ascii=False))


def cmd_stem(a):
    payload = {"url": a.url}
    if a.model:
        payload["model"] = a.model
    if not a.confirm_paid:
        return dry_run_report("stem", payload, "/v1/song/stem")
    r = request_json("POST", "/v1/song/stem", payload, a.base_url)
    result = {"ok": True, "zip_url": r.get("zip_url"), "midi_zip_url": r.get("midi_zip_url"), "expires_at": r.get("expires_at")}
    if a.download and r.get("zip_url"):
        out_dir = Path(a.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        zp = out_dir / "stems.zip"
        result["zip_file"] = str(zp)
        result["bytes"] = download_file(r["zip_url"], str(zp), a.base_url)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def cmd_transcribe(a):
    chosen = [k for k, v in [("song_id", a.song_id), ("upload_audio_id", a.upload_audio_id), ("url", a.url)] if v]
    if len(chosen) != 1:
        fail("song_id、upload_audio_id、url 必须且只能传一个")
    payload = {chosen[0]: getattr(a, chosen[0])}
    if a.title:
        payload["title"] = a.title
    if not a.confirm_paid:
        return dry_run_report("transcribe", payload, "/v1/song/transcribe")
    r = request_json("POST", "/v1/song/transcribe", payload, a.base_url)
    result = {"ok": True, "zip_url": r.get("zip_url"), "expires_at": r.get("expires_at")}
    if a.download and r.get("zip_url"):
        out_dir = Path(a.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        zp = out_dir / "score_transcribe.zip"
        result["zip_file"] = str(zp)
        result["bytes"] = download_file(r["zip_url"], str(zp), a.base_url)
        with zipfile.ZipFile(zp) as z:
            names = z.namelist()
            z.extractall(out_dir)
        result["extracted"] = names
        result["score_files"] = [n for n in names if n.lower().endswith((".musicxml", ".pdf", ".json"))]
    print(json.dumps(result, ensure_ascii=False, indent=2))


def cmd_run(a):
    endpoint, _, mode, payload = load_mureka_payload(a.prompts)
    if not a.confirm_paid:
        return dry_run_report("run", payload, endpoint)
    created = request_json("POST", endpoint, payload, a.base_url)
    task_id = created.get("id")
    if not task_id:
        fail("提交未返回任务 id: %s" % json.dumps(created, ensure_ascii=False)[:300])
    path = "/v1/%s/query/%s" % ("song" if mode == "song" else "instrumental", urllib.parse.quote(task_id))
    deadline = time.time() + a.poll_timeout
    result = None
    while True:
        result = request_json("GET", path, base_url=a.base_url, timeout=30)
        if result.get("status") == TERMINAL_OK or result.get("status") in TERMINAL_BAD:
            break
        if time.time() >= deadline:
            fail("轮询超时，任务 ID %s" % task_id)
        time.sleep(a.interval)
    if result.get("status") != TERMINAL_OK:
        fail("生成失败，任务 ID %s，原因 %s" % (task_id, result.get("failed_reason")))
    choices = result.get("choices") or []
    if a.choice_index >= len(choices):
        fail("choice_index 越界，共 %d 条候选" % len(choices))
    choice = choices[a.choice_index]
    url = choice.get("url")
    if not url:
        fail("任务成功但未返回音频 url")
    out_dir = Path(a.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or ".mp3"
    audio = out_dir / ("audio_%s%s" % (task_id, ext))
    size = download_file(url, str(audio), a.base_url)
    manifest = {
        "ok": True, "mode": mode, "task_id": task_id, "model": result.get("model"),
        "watermarked": result.get("watermarked"), "choice_index": a.choice_index,
        "audio_file": str(audio), "audio_bytes": size, "choices": summarize_task(result)["choices"],
        "price_notes": PRICE_NOTES,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description="Mureka 官方 API 一键闭环适配器（默认 dry-run）")
    ap.add_argument("--base-url", default=DEFAULT_BASE, help="API 基址，默认官方中国站")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("lyrics", help="生成歌词")
    p.add_argument("--prompt", required=True)
    p.add_argument("--confirm-paid", action="store_true")
    p.set_defaults(func=cmd_lyrics)

    p = sub.add_parser("generate", help="提交歌曲或纯音乐生成任务")
    p.add_argument("--prompts", required=True)
    p.add_argument("--confirm-paid", action="store_true")
    p.set_defaults(func=cmd_generate)

    p = sub.add_parser("poll", help="轮询生成任务")
    p.add_argument("--task-id", required=True)
    p.add_argument("--mode", choices=["song", "instrumental"], default="song")
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--interval", type=int, default=5)
    p.add_argument("--out", default="")
    p.set_defaults(func=cmd_poll)

    p = sub.add_parser("download", help="下载音频，保留平台水印")
    p.add_argument("--url", required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_download)

    p = sub.add_parser("stem", help="分轨音频包")
    p.add_argument("--url", required=True, help="歌曲 mp3 或 m4a 链接，或不超过 10MB 的 base64 URL")
    p.add_argument("--model", choices=["audio-separation-1", "audio-separation-2", "audio-separation-3"], default="")
    p.add_argument("--download", action="store_true")
    p.add_argument("--out-dir", default=".")
    p.add_argument("--confirm-paid", action="store_true")
    p.set_defaults(func=cmd_stem)

    p = sub.add_parser("transcribe", help="真实乐谱转谱包")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--song-id", default="")
    g.add_argument("--upload-audio-id", default="")
    g.add_argument("--url", default="")
    p.add_argument("--title", default="")
    p.add_argument("--download", action="store_true")
    p.add_argument("--out-dir", default=".")
    p.add_argument("--confirm-paid", action="store_true")
    p.set_defaults(func=cmd_transcribe)

    p = sub.add_parser("run", help="端到端：提交、轮询、下载音频并写 manifest")
    p.add_argument("--prompts", required=True)
    p.add_argument("--out-dir", default=".")
    p.add_argument("--choice-index", type=int, default=0)
    p.add_argument("--poll-timeout", type=int, default=600)
    p.add_argument("--interval", type=int, default=5)
    p.add_argument("--confirm-paid", action="store_true")
    p.set_defaults(func=cmd_run)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
