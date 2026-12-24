#!/usr/bin/env python3
"""把 music-brief.json 转成各后端提示词与参数。"""
import argparse
import json

ORIGINAL_EN = "original composition, newly written melody, no existing song reference"
ORIGINAL_ZH = "原创旋律，全新创作，不参考任何已发布歌曲"
POSITIVE_RAP = "positive and uplifting lyrics, no explicit content, no violence, no discrimination, no substance abuse"


def base_desc(cfg):
    g = cfg.get("genre", {})
    v = cfg.get("vocal", {})
    ins = cfg.get("instruments", {})
    parts = []
    parts.append(" / ".join([x for x in [g.get("primary"), *g.get("secondary", [])] if x]))
    parts.append("BPM " + str(g.get("bpm", 100)))
    parts.append("key " + str(v.get("key", "C")) + " " + str(v.get("kmode", "Major")))
    ins_all = list(ins.get("primary", [])) + list(ins.get("support", []))
    if ins_all:
        parts.append("instruments: " + ", ".join(ins_all))
    if ins.get("rationale"):
        parts.append("arrangement: " + ins["rationale"])
    return ", ".join(parts)


def vocal_desc(cfg):
    v = cfg.get("vocal", {})
    if cfg.get("output_mode") == "score":
        return "instrumental, no vocals"
    return ", ".join(x for x in [v.get("register"), v.get("timbre"), "singing in " + str(v.get("key", "C")) + " " + str(v.get("kmode", "Major"))] if x)


def is_rap(cfg):
    g = cfg.get("genre", {})
    txt = str(g.get("primary", "")) + " " + " ".join(g.get("secondary", []))
    return "说唱" in txt or "Rap" in txt or "Hip-Hop" in txt or "嘻哈" in txt


def build(cfg):
    mode = cfg.get("output_mode", "score")
    orig = cfg.get("originality", {})
    zh = cfg.get("language", "zh") == "zh"
    original = ORIGINAL_ZH if zh else ORIGINAL_EN
    s = base_desc(cfg)
    v = vocal_desc(cfg)
    structure = " -> ".join(cfg.get("structure", []))
    core = f"{s}. {v}. structure: {structure}. {original}."
    if is_rap(cfg):
        core += " " + POSITIVE_RAP
    # 童声/对唱无对应 gender 枚举，各后端 gender 置空，靠 prompt 声部画像表达
    reg = str(cfg.get("vocal", {}).get("register", ""))
    gender = cfg.get("vocal", {}).get("gender")
    if "Child" in reg or "童" in reg or cfg.get("vocal", {}).get("duet"):
        gender = None

    out = {
        "title": cfg.get("title", ""),
        "output_mode": mode,
        "core_prompt": core,
        "chatcut": {
            "generationType": "song" if mode == "full_song" else "instrumental",
            "prompt": core[:1024],
            "lyrics": cfg.get("lyrics", "") if mode == "full_song" else None,
            "gender": gender if mode == "full_song" else None,
            "durationSeconds": cfg.get("duration_seconds") if cfg.get("duration_seconds", 0) >= 120 else None,
        },
        "mureka": {
            "base_url": "https://api.mureka.cn",
            "lyrics_endpoint": "/v1/lyrics/generate",
            "lyrics_prompt": cfg.get("title") or core[:200],
            "endpoint": "/v1/song/generate" if mode == "full_song" else "/v1/instrumental/generate",
            "poll_endpoint": "/v1/song/query/{task_id}" if mode == "full_song" else "/v1/instrumental/query/{task_id}",
            "stem_endpoint": "/v1/song/stem",
            "transcribe_endpoint": "/v1/song/transcribe",
            "lyrics": cfg.get("lyrics", "") if mode == "full_song" else None,
            # duration 仅 mureka-9.5 支持，取值范围 [120, 300]，指定后不可与 vocal_id/reference_id/melody_id 同用
            "model": "mureka-9.5" if 120 <= cfg.get("duration_seconds", 0) <= 300 else "auto",
            "prompt": core[:1024],
            "gender": gender if mode == "full_song" else None,
            "duration": cfg.get("duration_seconds") if 120 <= cfg.get("duration_seconds", 0) <= 300 else None,
            "n": 1,
            "stream": False,
        },
        "volcengine": {
            "ModelVersion": "v4.3",
            "Prompt": core[:700] if zh else core[:2000],
            "Lyrics": cfg.get("lyrics", "") if mode == "full_song" else "",
            "Genre": ",".join([str(cfg.get("genre", {}).get("primary", "")), *cfg.get("genre", {}).get("secondary", [])])[:120],
            "Gender": ("Female" if gender == "female" else ("Male" if gender == "male" else "")),
            "Key": cfg.get("vocal", {}).get("key", ""),
            "Kmode": cfg.get("vocal", {}).get("kmode", ""),
            "Instrument": ",".join(cfg.get("instruments", {}).get("primary", []))[:200],
            "Duration": cfg.get("duration_seconds", 0),
            "Lang": "Chinese" if zh else "English",
            "VodFormat": "mp3",
        },
        "lyria": {
            "model": "lyria-4",
            "api_version": "v1beta",
            "input": core,
            "note": "lyria-4 为 48kHz、约 45 秒至 5 分钟、$0.10/请求（含每轮编辑），带 SynthID 与 C2PA；中文演唱不支持，英文可用；需要图片输入时改用 lyria-3.5（$0.08/首，约 3 分钟，44.1kHz）",
        },
        "originality": {
            "prompt_guard": original,
            "reference_library": orig.get("reference_library", ""),
            "threshold_percent": orig.get("threshold_percent", 5),
            "claim": "生成前无法测量全网重合率，不得承诺达标",
        },
    }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf-8"))
    result = build(cfg)
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(payload)
        print("saved:", a.out)
    else:
        print(payload)


if __name__ == "__main__":
    main()
