---
name: ai-music-composer
slug: ai-music-composer
displayName: AI 音乐创作
description: 生成融合中西乐器、含 AI 演唱的歌曲或纯音乐 BGM。按文字意义编曲，精准匹配男女声部与曲风，支持多曲风融合。用户要求写歌、AI 演唱、背景音乐、游戏配乐、主题曲、说唱、古风音乐、国风音乐、纯音乐时使用。
summary: 中西乐器融合编曲，曲风曲调与男女声部精准匹配，AI 演唱与纯音乐 BGM 双通道。
agent_created: true
version: 1.0.3
author: WorkBuddy 用户
license: MIT
iconUrl: https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-icons/uploads/867997/91215efb10c545c680ea8ccc8cd353b6.png
tags: [音乐, AI演唱, 编曲, 曲风, 中西乐器, BGM, 游戏配乐]
---

# AI 音乐创作

把模糊需求转成结构化编曲方案，再调用可用的音乐生成后端产出音频。核心是三张映射表：曲风、乐器、声部。所有控制参数分两类，枚举字段优先，提示词兜底。

## 两种输出模式

| 模式 | 音频 | 附带交付 | 用户触发词 |
|---|---|---|---|
| full_song | AI 演唱完整歌曲 | 歌词文本 | 唱歌、演唱、主题曲、说唱、完整音乐 |
| score | 纯音乐配乐 BGM | 歌词文本 + 简谱曲谱 | 配乐、BGM、背景音乐、游戏音乐、曲谱 |

两种模式都写歌词。演唱模式唱出来，配乐模式把歌词与简谱作为可编辑稿交付，方便用户自行演唱或请真人演奏。

## 生成前确认

用户未明确时，逐项确认，已给信息不再反问。

| 项 | 选项 | 说明 |
|---|---|---|
| 输出类型 | 完整音乐含演唱 / 配乐含歌词曲谱 | 游戏与业务场景默认配乐 |
| 曲风 | 单一曲风 / 多曲风融合 | 融合最多 3 个主曲风 |
| 乐器 | 指定 / 按意义自动编曲 | 中西可混搭，给出主乐器 2 至 5 件 |
| 人声 | 男声 / 女声 / 童声 / 对唱 | 纯音乐跳过此项 |
| 声部 | 女高音女中音 / 男高音男中音男低音 | 按曲风和歌词情绪推荐 |
| 时长 | 30 至 300 秒 | 后端上限不同，见 providers.md |
| 语言 | 中文 / 英文 / 其他 | 中文演唱避开无中文能力的后端 |

## 工作流

1. 读 `references/genre-catalog.md` 定曲风，读 `references/instrument-catalog.md` 定乐器，读 `references/vocal-mapping.md` 定声部与调性。
2. 用户描述模糊时，跑 `python scripts/match_music.py --brief "<用户原话>"` 取可溯源参考选项，交用户确认。
3. 复制 `assets/music-brief.json`，填曲风、乐器、声部、情绪、结构、歌词，得到 `music-brief.json`。
4. 跑 `python scripts/similarity_guard.py --config music-brief.json --library <用户参考曲库目录或空>` 做原创性预检，读 `references/originality.md` 的口径。无参考曲库时如实告知无法做全网比对，只做提示词层规避，不得宣称达标。
5. 跑 `python scripts/build_prompt.py --config music-brief.json --out prompts.json`，生成按后端区分的提示词与参数。
6. 需要免费渠道时，读 `references/free-platforms.md` 选型。该文件列出当前免费且同时支持音频与演唱的平台、效果榜单、下载与商用限制、官方入口。按文件的授权边界执行，只给方法和入口，注册、API、MCP、付费、生成提交全部由用户自行完成。
7. 按 `references/providers.md` 选后端。有 ChatCut 音乐工具时优先用它，设置 `generationType=song` 或 `instrumental`，传入 `gender`。无内置工具时提示用户自行开通账号、获取 API key 或完成 MCP 授权，按 providers.md 调用官方接口。
8. 生成前复述一次编曲方案：输出模式、曲风、乐器、声部、调性、BPM、结构、原创性预检结论。用户确认后再提交，避免浪费积分。
9. 生成后落地三项交付：音频文件、歌词文本、简谱曲谱。配乐模式尤其不能漏曲谱。用 `python scripts/export_score.py --config music-brief.json --out score.md` 生成简谱可编辑稿。
10. 交付 MP3 或 WAV，说明水印与商用授权边界，附原创性自检记录。

## 硬约束

- 嘻哈说唱歌词积极向上。禁止暴力、毒品、歧视、炫富、性暗示、地域攻击内容。生成 Rap 时在提示词里显式写明 positive and uplifting lyrics, no explicit content。
- 男女声以枚举字段为准。Mureka 用 `gender=female|male`，火山豆包用 `Gender=Female|Male`，ChatCut 用 `gender=female|male`。提示词里再写声部画像，两者同时给。
- 曲调匹配声部。按 `vocal-mapping.md` 选调性与音域，女高音走明亮大调高音区，男中音走中低音区，避免整首压嗓或吊嗓。
- 乐器按意义选，中西可融合。主乐器 2 至 5 件，超过 5 件模型会稀释。用户给了乐器清单时优先用清单内名称。
- 配乐模式保留歌词与曲谱。歌词进入附带稿，不进入生成后端的 vocals 通道，防止配乐里混入人声。
- 中文演唱避开 Google Lyria。官方语言列表不含中文。中文优先 Mureka、火山豆包、天谱乐、ChatCut。
- 官方字段与提示词分开写，避免互相覆盖。豆包 v4.3 的 Genre 最多 3 个，v5.0 起 Genre 不生效，改用 Prompt 表达。
- 原创性口径诚实。生成前无法验证曲调重合率，只能做提示词规避与用户曲库比对。不得承诺任何全网重合率百分比。用户指定阈值时，说明当前工具能力边界，请其提供比对曲库后再执行。
- 生成属于外部付费动作。未确认前不提交任务，不并行生成多个版本。
- 授权边界。本 skill 只提供方式方法。账号注册、订阅付费、API Key、MCP 授权、密钥保管、生成提交与费用承担全部由用户自行完成。不索要账号密码，不代存凭据到 skill 目录，不共享账号，不规避平台用量限制。详见 `references/free-platforms.md` 第四节。
- 交付物保留平台水印，不去除 SynthID 或隐式水印。

## 后端能力速查

| 后端 | 演唱 | 纯音乐 | 男女声字段 | 乐器字段 | 中文演唱 |
|---|---|---|---|---|---|
| ChatCut 内置 | 是 | 是 | gender | 提示词 | 是 |
| Mureka | 是 | 是 | gender / vocal_gender | generate_type 单轨枚举 | 是 |
| 火山豆包 v4.3 | 是 | 是 | Gender | Instrument 最多 5 个 | 是 |
| Google Lyria 4 | 是 | 是 | 提示词画像 | 提示词与单轨编辑 | 否 |
| 天谱乐 | 是 | 是 | 提示词 | 提示词 | 是 |

## 参考文件

- `references/genre-catalog.md` 曲风全表与融合规则
- `references/instrument-catalog.md` 中西乐器全表与意象编曲
- `references/vocal-mapping.md` 男女声部、调性、音域匹配
- `references/providers.md` 后端接口参数与官方信源
- `references/free-platforms.md` 免费音频与演唱渠道、效果榜单、授权边界
- `references/lyric-guide.md` 歌词结构与积极内容约束
- `references/originality.md` 原创性预检口径与重合率边界
- `references/score-guide.md` 简谱曲谱生成规则

## 边界

AI 生成结果随机，同一提示词两次结果可能不同。声部与调性属于概率性匹配，枚举字段可提高命中率，无法保证每个音都在目标音域。商用前核对平台条款与授权范围。
