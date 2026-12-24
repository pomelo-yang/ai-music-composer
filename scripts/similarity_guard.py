#!/usr/bin/env python3
"""原创性预检：提示词规避 + 用户曲库音量包络粗筛。

只计算前 60 秒 RMS 音量包络的余弦相似度，不提取音高或旋律，
不做全网比对，不给版权判定，也不支撑任何旋律重合率百分比。
"""
import argparse
import json
import math
import os
import shutil
import struct
import subprocess
import wave

AUDIO_EXT = (".mp3", ".wav", ".m4a", ".ogg", ".flac")
TARGET_SR = 22050
MAX_SECONDS = 60

LIMITATIONS = [
    "只计算前 60 秒 RMS 音量包络余弦，与旋律、和声、歌词重合无关",
    "无法给出版权意义上的重合率，不支撑 5% 等阈值判定",
    "仅对用户提供的曲库有效，不代表全网",
]


def read_wav_mono(path, max_seconds=MAX_SECONDS, target_sr=TARGET_SR):
    """读取 16-bit PCM WAV 并重采样到目标单声道。"""
    with wave.open(path, "rb") as w:
        sr = w.getframerate()
        n = w.getnframes()
        sw = w.getsampwidth()
        if sw != 2:
            raise ValueError("需要 16-bit PCM WAV")
        frames = w.readframes(min(n, sr * max_seconds))
    if sr != target_sr:
        step = sr / target_sr
        out = bytearray()
        i = 0
        while i + 1 < len(frames) // 2:
            idx = int(i * step)
            if idx * 2 + 1 >= len(frames):
                break
            v = struct.unpack_from("<h", frames, idx * 2)[0]
            out += struct.pack("<h", v)
            i += 1
        frames = bytes(out)
    return [x[0] / 32768.0 for x in struct.iter_unpack("<h", frames)]


def decode_with_ffmpeg(path, max_seconds=MAX_SECONDS, target_sr=TARGET_SR):
    """本机有 ffmpeg 时解码任意常见音频格式为单声道 PCM。"""
    cmd = [
        "ffmpeg", "-v", "error", "-i", path, "-t", str(max_seconds),
        "-ac", "1", "-ar", str(target_sr), "-f", "s16le", "-",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if p.returncode != 0 or not p.stdout:
        detail = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise ValueError("ffmpeg 解码失败: %s" % (detail[-1][:120] if detail else "无输出"))
    return [x[0] / 32768.0 for x in struct.iter_unpack("<h", p.stdout)]


def read_mono(path):
    if os.path.isfile(path) and path.lower().endswith(".wav"):
        try:
            return read_wav_mono(path)
        except ValueError:
            pass
    if not shutil.which("ffmpeg"):
        raise ValueError("仅支持 16-bit PCM WAV；其他格式需本机安装 ffmpeg 或先转换")
    return decode_with_ffmpeg(path)


def envelope(data, window=1024):
    n = len(data) // window
    if n == 0:
        return []
    return [math.sqrt(sum(x * x for x in data[i * window:(i + 1) * window]) / window) for i in range(n)]


def norm(v):
    m = math.sqrt(sum(x * x for x in v))
    return [x / m for x in v] if m else [0.0] * len(v)


def cosine(a, b):
    n = min(len(a), len(b))
    if n == 0:
        return 0.0
    aa, bb = norm(a[:n]), norm(b[:n])
    return sum(x * y for x, y in zip(aa, bb))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--library", default="", help="用户小样曲库目录，空表示无曲库")
    ap.add_argument("--generated", default="", help="生成后的音频，用于生成后粗筛")
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf-8"))
    o = cfg.get("originality", {})
    report = {
        "stage": "pre_generation" if not a.generated else "post_generation",
        "prompt_guard": {
            "avoid_named_artists": o.get("avoid_named_artists", False),
            "original_statement": o.get("original_statement", False),
            "threshold_percent": o.get("threshold_percent", 5),
        },
        "library": a.library or "(none)",
        "method": "RMS amplitude envelope cosine over first 60 seconds",
        "limitations": LIMITATIONS,
        "comparison": [],
        "claim": "生成前无法测量全网重合率，生成后本工具也只做音量包络粗筛，不判定旋律重合",
    }
    if a.library and a.generated and os.path.isdir(a.library):
        cand = [os.path.join(a.library, f) for f in os.listdir(a.library) if f.lower().endswith(AUDIO_EXT)]
        try:
            gen_env = envelope(read_mono(a.generated))
            for p in cand:
                try:
                    sc = cosine(gen_env, envelope(read_mono(p)))
                    report["comparison"].append({"file": os.path.basename(p), "score": round(sc, 4)})
                except Exception as e:
                    report["comparison"].append({"file": os.path.basename(p), "score": None, "note": str(e)[:160]})
            report["comparison"].sort(key=lambda x: (x["score"] is None, -(x["score"] or 0)))
        except Exception as e:
            report["error"] = str(e)[:200]
    elif not a.library:
        report["note"] = "无用户曲库，无法量化比对。仅完成提示词层规避。"
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
