# 曲谱与编曲参考稿规则

曲谱分两类，交付时必须区分，禁止把编曲参考稿说成生成音频的真实乐谱。

| 类型 | 来源 | 内容 | 适用 |
|---|---|---|---|
| 真实转谱乐谱 | Mureka `/v1/song/transcribe` | ZIP 含 `.musicxml`、`.pdf` 与带时间戳歌词 JSON | 人声清晰、速度稳定的独唱或纯音乐，时长 10 秒至 10 分钟 |
| 编曲参考稿 | `export_score.py` | Markdown，含元信息、歌词排布、固定示意骨架与编曲提示 | 尚未生成音频时的前期方案 |

## 真实转谱路径

用 `mureka_client.py transcribe` 提交，支持 `song_id`、`upload_audio_id` 或音频 `url` 三选一，官方价 ¥1.5/首。返回 `zip_url` 与 `expires_at`，下载后解压即得到真实乐谱。变速、节奏型变化多的歌曲转谱准确度会下降，交付时说明该限制。

多乐器分轨与 MIDI 走 `/v1/song/stem`，`audio-separation-2` 与 `audio-separation-3` 支持 MIDI 压缩包输出。

## 编曲参考稿格式

`export_score.py` 输出 Markdown，包含以下区块。

1. 标题与元信息。曲名、曲风、调性、拍号、BPM、声部建议。
2. 主乐器与配器清单。
3. 歌词全文，带段落标签。
4. 编曲参考骨架。固定示意模板，对所有输入相同，仅用于观察段落长度与歌词字数排布。
5. 和弦与编曲提示。各段乐器进出。

稿首必须写明「旋律段为固定示意模板，与本次输入及生成音频无关，不得当作真实曲谱使用」。

## 简谱记法（读真实转谱 PDF 时用）

- 数字 1 至 7 对应 do re mi fa sol la si，高音点用上标 `1`，低音点用下标 `1`。
- 时值用短横线。`5 -` 为二分音符，`5` 为四分音符，`5/5` 为两个八分音符。
- 休止符用 0。
- 升号用 `#` 前缀，降号用 `b` 前缀。
- 拍号写在开头，例如 `4/4`。
- 和弦名写在小节上方，例如 `C`、`Am7`、`G7`。

## 交付清单

| 文件 | 内容 | 来源 |
|---|---|---|
| 音频 | mp3 或 wav，保留水印 | 生成任务 `choices[]` 下载 |
| 歌词 | lyric.md，带段落标签 | `music-brief.json` 或 `/v1/lyrics/generate` |
| 真实乐谱 | `.musicxml` 与 `.pdf` 压缩包 | `/v1/song/transcribe` |
| 编曲参考稿 | score.md | `export_score.py` |
| 分轨包 | wav 与 MIDI 压缩包 | `/v1/song/stem` |
| 提示词 | prompts.json | `build_prompt.py` |
| 原创性记录 | originality.json | `similarity_guard.py` |

## 边界

编曲参考稿不是出版级总谱，也不对应生成音频的实际音高。真实乐谱必须走转谱接口。需要多乐器分谱、MIDI 或五线谱时，走分轨接口或专业制谱工具。
