#!/usr/bin/env python3
"""原创性预检：提示词规避 + 用户曲库旋律轮廓粗筛。

不做全网比对，不给版权判定。分数仅供人工复核。
"""
import argparse
import json
import math
import os
import struct
import wave

AUDIO_EXT = (".mp3", ".wav", ".m4a", ".ogg", ".flac")


def read_wav_mono(path, max_seconds=60, target_sr=22050):
    """仅处理 PCM WAV。其他格式提示用户转换。"""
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


def envelope(data, window=1024):
    n = len(data) // window
    if n == 0:
        return []
    return [math.sqrt(sum(x * x for x in data[i*window:(i+1)*window]) / window) for i in range(n)]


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
    ap.add_argument("--generated", default="", help="生成后的 WAV，用于生成后粗筛")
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
        "comparison": [],
        "claim": "生成前无法测量全网重合率，本工具仅做提示词规避与用户曲库粗筛",
    }
    if a.library and a.generated and os.path.isdir(a.library):
        cand = [os.path.join(a.library, f) for f in os.listdir(a.library) if f.lower().endswith(AUDIO_EXT)]
        try:
            gen_env = envelope(read_wav_mono(a.generated))
            for p in cand:
                if not p.lower().endswith(".wav"):
                    report["comparison"].append({"file": os.path.basename(p), "score": None, "note": "仅支持 WAV 粗筛，请先转换"})
                    continue
                try:
                    sc = cosine(gen_env, envelope(read_wav_mono(p)))
                    report["comparison"].append({"file": os.path.basename(p), "score": round(sc, 4)})
                except Exception as e:
                    report["comparison"].append({"file": os.path.basename(p), "score": None, "note": str(e)[:120]})
            report["comparison"].sort(key=lambda x: (x["score"] is None, -(x["score"] or 0)))
        except Exception as e:
            report["error"] = str(e)[:200]
    elif not a.library:
        report["note"] = "无用户曲库，无法量化比对。仅完成提示词层规避。"
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
