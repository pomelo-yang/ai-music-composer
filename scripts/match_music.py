#!/usr/bin/env python3
"""模糊音乐需求匹配。输出可溯源参考选项，不替代用户确认。"""
import argparse
import json
import re

GENRES = {
    "流行": "Pop", "电子": "Electronic", "爵士": "Jazz", "嘻哈": "Hip-Hop/Rap",
    "说唱": "Hip-Hop/Rap", "古典": "Classical", "民谣": "Folk", "节奏布鲁斯": "R&B",
    "蓝调": "Blues", "乡村": "Country", "雷鬼": "Reggae", "拉丁": "Latin",
    "金属": "Metal", "世界音乐": "World", "民歌": "Folk", "新民族风": "New Ethnic",
    "国风": "Chinese Style", "古风": "Chinese Style", "游戏": "Electronic/Ambient",
    "幼儿": "Pop/Folk", "幼儿园": "Pop/Folk", "儿歌": "Pop/Folk", "童谣": "Pop/Folk",
}

INSTRUMENTS = {
    "山水": ["笛", "古筝", "二胡"], "江湖": ["二胡", "琵琶", "鼓"],
    "宫廷": ["编钟", "编磬", "唢呐"], "草原": ["马头琴", "长笛", "大提琴"],
    "孤独": ["大提琴", "二胡", "钢琴"], "喜庆": ["唢呐", "锣", "鼓"],
    "科技": ["电子琴", "合成器"], "战斗": ["定音鼓", "大军鼓", "小号"],
    "禅意": ["古琴", "埙", "箫"], "童真": ["木琴", "短笛", "柳琴"], "幼儿": ["木琴", "短笛", "柳琴"], "幼儿园": ["木琴", "短笛", "三角铁", "柳琴"], "儿歌": ["木琴", "短笛", "三角铁"],
    "浪漫": ["钢琴", "小提琴", "萨克斯"], "离别": ["大提琴", "二胡", "箫"],
    "沙漠": ["琵琶", "埙", "手鼓"], "悲伤": ["大提琴", "二胡", "钢琴"],
}

REGISTER = {
    "女高音": "Female Soprano", "女中音": "Female Alto",
    "男高音": "Male Tenor", "男中音": "Male Baritone", "男低音": "Male Bass",
    "童声": "Child Vocal", "幼儿": "Child Vocal", "幼儿园": "Child Vocal", "儿歌": "Child Vocal", "沙哑": "Weathered Rocker",
}

SOURCES = {
    "genre": "references/genre-catalog.md",
    "instrument": "references/instrument-catalog.md",
    "register": "references/vocal-mapping.md",
}


def match(text, table):
    out = []
    for key, val in table.items():
        if key in text:
            out.append({"keyword": key, "value": val, "source": SOURCES.get("genre", "")})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    text = a.brief
    result = {
        "input": text,
        "genres": match(text, GENRES),
        "instruments": [],
        "registers": [],
        "mode": None,
        "questions": [],
    }
    for i, (key, val) in enumerate(INSTRUMENTS.items()):
        if key in text:
            result["instruments"].append({"keyword": key, "value": val, "source": SOURCES["instrument"]})

    direct = []
    for name in ["笛", "箫", "唢呐", "笙", "葫芦丝", "埙", "巴乌", "二胡", "京胡", "板胡", "高胡", "马头琴",
                 "古琴", "古筝", "琵琶", "阮", "三弦", "月琴", "柳琴", "鼓", "锣", "钹", "梆子", "木鱼", "编钟", "编磬",
                 "小提琴", "中提琴", "大提琴", "低音提琴", "竖琴", "古典吉他", "长笛", "短笛", "单簧管", "双簧管",
                 "大管", "萨克斯", "小号", "圆号", "长号", "大号", "短号", "定音鼓", "木琴", "三角铁", "小军鼓",
                 "大军鼓", "钢琴", "管风琴", "手风琴", "电子琴", "古钢琴"]:
        if name in text and name not in direct:
            direct.append(name)
    if direct:
        result["instruments"].append({"keyword": "直接指定", "value": direct, "source": SOURCES["instrument"]})
    for key, val in REGISTER.items():
        if key in text:
            result["registers"].append({"keyword": key, "value": val, "source": SOURCES["register"]})

    if re.search(r"完整|演唱|唱歌|唱一首|主题曲|说唱|传唱|歌词|幼儿|幼儿园|儿歌", text):
        result["mode"] = {"value": "full_song", "label": "完整音乐含演唱"}
    elif re.search(r"配乐|BGM|背景音乐|游戏|曲谱|纯音乐", text):
        result["mode"] = {"value": "score", "label": "配乐含歌词曲谱"}
    else:
        result["mode"] = None
        result["questions"].append("要完整音乐含演唱，还是配乐含歌词曲谱？")

    if not result["genres"]:
        result["questions"].append("曲风未识别，请从流行、电子、爵士、嘻哈、古典、民谣、R&B、蓝调、乡村、雷鬼、拉丁、金属、世界音乐、民歌、新民族风中选。")
    if not result["instruments"]:
        result["questions"].append("意象未识别，可指定中西乐器，或让我按意义编曲。")
    if result["mode"] and result["mode"]["value"] == "full_song" and not result["registers"]:
        result["questions"].append("人声性别未识别，请选男声、女声、童声或对唱。")

    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(payload)
        print("saved:", a.out)
    else:
        print(payload)


if __name__ == "__main__":
    main()
