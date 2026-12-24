# 试听验收与版本对比

生成完成后逐项听检，再决定是否迭代。验收结论写入交付说明，不凭提示词自检代替听检。

## 一、试听验收清单

| 维度 | 检查动作 | 不合格表现 | 处理优先级 |
|---|---|---|---|
| 咬字与歌词对齐 | 对照 `lyric.md` 逐段听 | 错字、吞字、抢拍、漏句 | 必改 |
| 人声机械感 | 听副歌长音与转音 | 电子味重、声调平直、尾音抖动 | 必改 |
| 声部匹配 | 对照 `vocal-mapping.md` 音域 | 整首压嗓或吊嗓、男女声不符 | 必改 |
| 段落结构 | 标出 intro、verse、chorus、bridge、outro | 副歌提前、无桥段、突然中断 | 必改 |
| 混音平衡 | 分别听人声与主乐器 | 人声被盖、低频轰鸣、乐器抢中频 | 可迭代 |
| 爆音与静音 | 听首尾与段落衔接 | 削波、咔哒、异常静音 | 必改 |
| 水印 | 检查尾部 | 平台水印音频被裁切或去除 | 必改，禁止去水印 |
| 曲风与配器 | 对照 `music-brief.json` | 与主乐器清单或融合曲风明显不符 | 可迭代 |
| 原创性 | 记前八小节与主歌记忆点 | 与用户曲库明显相似 | 必改，走真实转谱复核 |

中文演唱额外核对声调是否唱倒，例如「山」唱成去声、「雾」唱成阳平。

## 二、单变量版本对比

一次只改一个变量，其他参数全部固定，才能把听感变化归因到该变量。

| 想验证什么 | 唯一改动的变量 | 固定项 |
|---|---|---|
| 模型差异 | `model` | brief、歌词、prompt、gender、n |
| 人声性别与声部 | `gender`、`register` | 曲风、乐器、调性、结构 |
| 配器密度 | `instruments.primary` | 曲风、BPM、歌词 |
| 曲风融合比例 | `genre.primary` 或 `secondary` | 乐器、声部、结构 |
| 时长与段落 | `duration_seconds` | 歌词密度、调性 |
| 原创规避 | `originality` 提示词声明 | 全部音乐参数 |

禁止同时改模型与提示词后归因为模型。每次生成前复述变量 diff 与费用，确认后再提交。

用 `scripts/compare_versions.py` 生成参数 diff 表：

```bash
python scripts/compare_versions.py --base v1/music-brief.json --candidate v2/music-brief.json --out diff.md
```

## 三、迭代动作映射

| 听检问题 | 首选动作 | 后端能力 |
|---|---|---|
| 伴奏可用但人声不理想 | 从伴奏补人声或重生成人声 | Mureka `/v1/track/generate` 的 `Vocals` |
| 人声好但伴奏弱 | 从人声补伴奏 | Mureka `/v1/track/generate` 的 `Instrumental` |
| 想拆出鼓组或贝斯做混音 | 导出分轨包 | Mureka `/v1/song/stem` |
| 只差某一段 | 局部编辑或续写 | Mureka 局部编辑与续写接口 |
| 需要真实简谱或五线谱 | 音乐转谱 | Mureka `/v1/song/transcribe` |
| 用 Suno 套餐积分迭代 | 对话内 Remix、Extend | Suno 官方 MCP `https://api.suno.com/mcp` |

所有迭代动作同样走 `references/pay-gate.md` 的报价确认闸门，不自动重试，不并行多版本。
