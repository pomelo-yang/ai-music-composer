#!/usr/bin/env python3
"""导出简谱曲谱可编辑稿。旋律为参考稿，需人工校订。"""
import argparse
import json
import re

SCALE = {"C": 1, "D": 2, "E": 3, "F": 4, "G": 5, "A": 6, "B": 7}


def title_line(cfg):
    g = cfg.get("genre", {})
    v = cfg.get("vocal", {})
    reg = str(v.get("register", ""))
    gender = str(v.get("gender", ""))
    voice = reg if ("童" in reg or "Child" in reg or gender not in ("female", "male")) else f"{reg}（{gender}）"
    return [
        f"# {cfg.get('title', '未命名曲')} · 简谱",
        "",
        "> AI 辅助生成简谱，音高与时值需人工校订。",
        "",
        f"- 曲风：{g.get('primary', '')} / {' / '.join(g.get('secondary', []))}",
        f"- 调性：{v.get('key', 'C')} {v.get('kmode', 'Major')}",
        f"- 拍号：4/4　BPM：{g.get('bpm', 100)}",
        f"- 声部建议：{voice}",
        f"- 主乐器：{'、'.join(cfg.get('instruments', {}).get('primary', []))}",
        f"- 辅乐器：{'、'.join(cfg.get('instruments', {}).get('support', []))}",
        "",
    ]


MELODY_FULL = [
    "[intro]  5 - - - | 3 - 2 - | 1 - - - | 0 0 0 0 |",
    "[verse]  1 1 2 3 | 5 - 3 - | 2 2 3 5 | 1 - - - |",
    "[chorus] 5 6 1' 6 | 5 - 3 - | 2 3 5 6 | 1' - - - |",
    "[inst]   3 5 6 1' | 2' - 1' - | 6 5 3 2 | 1 - - - |",
    "[outro]  5 - 3 - | 1 - - - |",
]

MELODY_NARROW = [
    "[intro]  5 - 3 - | 2 - 1 - | 5 - - - | 0 0 0 0 |",
    "[verse]  1 1 2 3 | 5 - 3 - | 2 2 3 5 | 1 - - - |",
    "[chorus] 5 6 5 6 | 5 - 3 - | 2 3 5 6 | 5 - - - |",
    "[inst]   3 5 6 5 | 6 - 5 - | 6 5 3 2 | 1 - - - |",
    "[outro]  5 - 3 - | 1 - - - |",
]


def melody_hint(cfg):
    g = cfg.get("genre", {})
    v = cfg.get("vocal", {})
    reg = str(v.get("register", ""))
    p = str(g.get("primary", ""))
    pentatonic = any(k in p for k in ["民族", "国风", "古风", "民歌", "Chinese"])
    scale = "1 2 3 5 6" if pentatonic else "1 2 3 4 5 6 7"
    narrow = "童" in reg or "Child" in reg
    melody = MELODY_NARROW if narrow else MELODY_FULL
    note = "音域控制在八度内，不使用高音点，适合童声。" if narrow else "每句 4 小节，主歌落音 1 或 5，副歌首音比主歌高 3 至 5 度。"
    return [
        "## 旋律骨架（示意）",
        "",
        f"可用音级：{scale}",
        note,
        "一字一音为主，句末长音用延音线。",
        "",
        "```text",
        *melody,
        "```",
        "",
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", default="score.md")
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf-8"))
    lines = title_line(cfg)
    lines += ["## 歌词", "", cfg.get("lyrics", ""), ""]
    lines += melody_hint(cfg)
    ins = cfg.get("instruments", {})
    lines += [
        "## 和弦与编曲提示",
        "",
        f"- 主奏：{'、'.join(ins.get('primary', []))}，承担主旋律与记忆点。",
        f"- 铺底：{'、'.join(ins.get('support', []))}，控制在低中频，不与主奏抢中频。",
        "- 前奏只用主乐器，副歌加入全部乐器，间奏给主乐器独奏。",
        "- 每段最后一小节做渐弱，为下一段留气口。",
        "",
        "## 交付边界",
        "",
        "本稿为简谱参考稿，非出版级总谱。多乐器分谱、MIDI 或五线谱请转专业制谱工具。",
    ]
    text = "\n".join(lines)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(text)
    print("saved:", a.out)


if __name__ == "__main__":
    main()
