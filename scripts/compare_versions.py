#!/usr/bin/env python3
"""对比两份 music-brief.json，输出参数 diff 表，用于单变量迭代。"""
import argparse
import json
from pathlib import Path

TRACKED = [
    "title", "output_mode", "language", "duration_seconds",
    "genre.primary", "genre.secondary", "genre.bpm", "genre.mood",
    "instruments.primary", "instruments.support", "instruments.rationale",
    "vocal.gender", "vocal.register", "vocal.timbre", "vocal.key", "vocal.kmode",
    "structure", "lyrics", "originality.avoid_named_artists",
    "originality.original_statement", "originality.threshold_percent",
]


def get(dotted, cfg):
    cur = cfg
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def fmt(v):
    if v is None:
        return "(空)"
    if isinstance(v, list):
        return "、".join(fmt(x) for x in v)
    if isinstance(v, bool):
        return "是" if v else "否"
    return str(v).replace("|", "\\|").replace("\n", " / ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--out", default="diff.md")
    a = ap.parse_args()
    base = json.loads(Path(a.base).read_text(encoding="utf-8"))
    cand = json.loads(Path(a.candidate).read_text(encoding="utf-8"))
    diffs = []
    for k in TRACKED:
        b, c = get(k, base), get(k, cand)
        if b != c:
            diffs.append((k, fmt(b), fmt(c)))
    lines = [
        "# 版本参数对比",
        "",
        f"- 基准：`{a.base}`",
        f"- 候选：`{a.candidate}`",
        f"- 改动字段数：{len(diffs)}",
        "",
    ]
    if len(diffs) > 1:
        lines += ["> 提示：本次同时改动多个变量，听感差异无法归因到单一变量。建议固定其余参数后重出候选。", ""]
    if not diffs:
        lines += ["两份 brief 在追踪字段内完全一致。", ""]
    else:
        lines += ["| 字段 | 基准 | 候选 |", "|---|---|---|"]
        lines += ["| %s | %s | %s |" % (k, b, c) for k, b, c in diffs]
        lines += ["", "## 提交前确认", "", "- 复述上述变量 diff 与本次报价，等用户明确确认后再提交。", ""]
    Path(a.out).write_text("\n".join(lines), encoding="utf-8")
    print("saved:", a.out, "changed_fields:", len(diffs))


if __name__ == "__main__":
    main()
