---
name: ai-music-composer
slug: ai-music-composer
displayName: AI 音乐创作
description: 生成融合中西乐器、含 AI 演唱的歌曲或纯音乐 BGM。按文字意义编曲，精准匹配男女声部与曲风，支持多曲风融合，并提供个人非商用与可商用双轨渠道选型及内置非商用试听示例。用户要求写歌、AI 演唱、背景音乐、游戏配乐、主题曲、说唱、古风音乐、国风音乐、纯音乐、商用配乐或商用授权渠道时使用。
summary: 中西乐器融合编曲，曲风曲调与男女声部精准匹配，AI 演唱与纯音乐 BGM 双通道，个人非商用与可商用渠道分层选型，可选 Mureka 一键闭环生成与真实转谱，附《山风寄远》非商用试听示例。
agent_created: true
version: 1.0.5
author: WorkBuddy 用户
license: MIT
iconUrl: https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-icons/uploads/867997/91215efb10c545c680ea8ccc8cd353b6.png
tags: [音乐, AI演唱, 编曲, 曲风, 中西乐器, BGM, 游戏配乐, 商用授权, 可商用渠道]
---

# AI 音乐创作

把模糊需求转成结构化编曲方案，再调用可用的音乐生成后端产出音频。核心是三张映射表：曲风、乐器、声部。所有控制参数分两类，枚举字段优先，提示词兜底。默认零凭据；用户显式开启一键后端并自备密钥后，可从歌词走到音频、分轨与真实乐谱。

## 两种输出模式

| 模式 | 音频 | 附带交付 | 用户触发词 |
|---|---|---|---|
| full_song | AI 演唱完整歌曲 | 歌词文本；可选真实转谱乐谱与分轨包 | 唱歌、演唱、主题曲、说唱、完整音乐 |
| score | 纯音乐配乐 BGM | 歌词文本 + 编曲参考稿；可选真实转谱乐谱 | 配乐、BGM、背景音乐、游戏音乐、曲谱 |

两种模式都写歌词。演唱模式唱出来，配乐模式把歌词与编曲参考稿作为可编辑稿交付。编曲参考稿中的旋律段为固定示意模板，需要真实乐谱时走 Mureka 音乐转谱接口。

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
| 用途与授权 | 个人非商用 / 商业交付 | 门店播放、品牌宣传、带货视频、广告与正式发行按商用处理，须切到可商用渠道 |
| 执行方式 | 零凭据方案 / Mureka 一键闭环 | 一键闭环需用户自备密钥并确认报价 |

## 工作流

1. 读 `references/genre-catalog.md` 定曲风，读 `references/instrument-catalog.md` 定乐器，读 `references/vocal-mapping.md` 定声部与调性。
2. 用户描述模糊时，跑 `python scripts/match_music.py --brief "<用户原话>"` 取可溯源参考选项，交用户确认。
3. 复制 `assets/music-brief.json`，填曲风、乐器、声部、情绪、结构、歌词，得到 `music-brief.json`。
4. 跑 `python scripts/similarity_guard.py --config music-brief.json --library <用户参考曲库目录或空>` 做原创性预检，读 `references/originality.md` 的口径。无参考曲库时如实告知无法做全网比对，只做提示词层规避，不得宣称达标。
5. 跑 `python scripts/build_prompt.py --config music-brief.json --out prompts.json`，生成按后端区分的提示词与参数。Mureka 的 `score` 模式指向 `/v1/instrumental/generate`，`full_song` 模式指向 `/v1/song/generate`。
6. 先按用途分层选型，默认停在这一层，只给方法和官方入口。
   - 个人非商用，读 `references/free-platforms.md`。该文件按个人非商用口径收敛出可免费生成、下载并使用的平台，附排除原因、效果榜单落差与官方入口。
   - 商业交付，读 `references/commercial-platforms.md`。该文件按免费可商用与付费可商用两档列出 ACE Music ACE-Step v1.5 XL、Suno 付费档、Mureka 付费档与 API、Stable Audio、Udio 年付、ElevenLabs 付费档与火山引擎豆包音乐 API，附授权快照、下载配额、证据清单与场景选型。商用前复述生成当时模型、套餐、下载配额、水印与授权边界，由用户自行核对条款。
   - `assets/samples/山风寄远.mp3` 为非商用试听示例，仅作效果与参数参考，不得作为商用素材交付。
7. 生成前复述一次编曲方案：输出模式、曲风、乐器、声部、调性、BPM、结构、原创性预检结论。用户确认后再进入执行层，避免浪费积分。
8. 选后端。有 ChatCut 音乐工具时优先用它，设置 `generationType=song` 或 `instrumental` 并传入 `gender`。无内置工具且用户要求一键闭环时，按 `references/pay-gate.md` 走 Mureka 适配器：
   - 用户自行注册、实名、充值并把密钥写入 `MUREKA_API_KEY` 环境变量。
   - 先跑 `python scripts/mureka_client.py run --prompts prompts.json --out-dir <输出目录>` 预览请求体与官方价目。
   - 复述模型、n、单价、总价、交付物与水印边界，等用户明确确认。
   - 加 `--confirm-paid` 执行提交、轮询、下载音频，输出 `manifest.json`。
   - 真实乐谱用 `mureka_client.py transcribe --song-id <歌曲ID> --download --out-dir <目录> --confirm-paid`；分轨包用 `stem`；单独补人声或乐器轨用 `/v1/track/generate`。
9. 生成后按 `references/qa-checklist.md` 逐项试听验收，记录咬字、人声机械感、声部、结构、混音与爆音。迭代时一次只改一个变量，用 `python scripts/compare_versions.py --base v1/music-brief.json --candidate v2/music-brief.json --out diff.md` 生成对比表，复述变量 diff 与报价后再提交。
10. 落地交付：音频 MP3 或 WAV、歌词文本、真实转谱乐谱或编曲参考稿、可选分轨包、提示词备份与原创性记录。用 `python scripts/export_score.py --config music-brief.json --out score.md` 生成编曲参考稿；说明水印与商用授权边界，附原创性自检记录。

## 硬约束

- 嘻哈说唱歌词积极向上。禁止暴力、毒品、歧视、炫富、性暗示、地域攻击内容。生成 Rap 时在提示词里显式写明 positive and uplifting lyrics, no explicit content。
- 男女声以枚举字段为准。Mureka 用 `gender=female|male`，火山豆包用 `Gender=Female|Male`，ChatCut 用 `gender=female|male`。提示词里再写声部画像，两者同时给。
- 曲调匹配声部。按 `vocal-mapping.md` 选调性与音域，女高音走明亮大调高音区，男中音走中低音区，避免整首压嗓或吊嗓。
- 乐器按意义选，中西可融合。主乐器 2 至 5 件，超过 5 件模型会稀释。用户给了乐器清单时优先用清单内名称。
- 配乐模式保留歌词与编曲参考稿。歌词进入附带稿，不进入生成后端的 vocals 通道；`/v1/instrumental/generate` 不传 `lyrics` 字段，防止配乐里混入人声。
- 中文演唱避开 Google Lyria。官方语言列表不含中文。中文优先 Mureka、火山豆包、天谱乐、ChatCut。
- 官方字段与提示词分开写，避免互相覆盖。豆包 v4.3 的 Genre 最多 3 个，v5.0 起 Genre 不生效，改用 Prompt 表达。Mureka 的 `duration` 仅 mureka-9.5 支持，指定时不可与 vocal_id、reference_id、melody_id 同用。
- 原创性口径诚实。生成前无法验证曲调重合率，只能做提示词规避与用户曲库音量包络粗筛；生成后可通过 Mureka 真实转谱做音符级人工核对。不得承诺任何全网重合率百分比。用户指定阈值时，说明当前工具能力边界，请其提供比对曲库后再执行。
- 曲谱口径诚实。`export_score.py` 的旋律段对所有输入固定不变，不得当成生成音频的真实乐谱。真实乐谱必须走 `/v1/song/transcribe`。
- 生成属于外部付费动作。未确认前不提交任务，不并行生成多个版本。
- 授权边界。默认零凭据。用户显式开启一键后端后，账号注册、实名、充值与 API Key 申请仍由用户自行完成；密钥只从环境变量 `MUREKA_API_KEY` 读取，不落盘、不进交付物。付费提交前必须复述报价并等用户明确确认，详见 `references/pay-gate.md`。不索要账号密码或密钥明文，不代存凭据，不共享账号，不规避平台用量限制。
- 商用边界。免费档生成通常不因事后升级而获得商用许可；Suno 与 Mureka 的 Remix 输出原则禁商用；商业许可不保证版权登记或独占性；公共场所播放与分发平台规则另行核对。商用选型与证据清单见 `references/commercial-platforms.md`。
- 交付物保留平台水印，不去除 SynthID、C2PA 或隐式水印。
- 示例素材边界。`assets/samples/山风寄远.mp3` 用于试听、参数对照与提示词示例，属非商用素材，不含任何商业授权，不得以该音频直接交付给门店、品牌或广告客户。

## 后端能力速查

| 后端 | 演唱 | 纯音乐 | 男女声字段 | 乐器字段 | 中文演唱 |
|---|---|---|---|---|---|
| ChatCut 内置 | 是 | 是 | gender | 提示词 | 是 |
| Mureka 一键闭环 | 是 | 是 | gender / vocal_gender | generate_type 单轨枚举 | 是 |
| 火山豆包 v4.3 | 是 | 是 | Gender | Instrument 最多 5 个 | 是 |
| Google Lyria 4 | 是 | 是 | 提示词画像 | 提示词与单轨编辑 | 否 |
| 天谱乐统一接口 | 是 | 是 | 提示词 | 提示词 | 是 |
| Suno 官方 MCP | 是 | 是 | 提示词 | 提示词 | 是 |

渠道分层速查。个人非商用免费渠道看 `references/free-platforms.md`；可商用渠道与付费档看 `references/commercial-platforms.md`。ACE-Step v1.5 XL 在免费档即含商用许可，属特定模型例外。

## 示例素材（非商用）

`assets/samples/山风寄远.mp3` 为本 skill 自带的 AI 创作试听示例。女声国风流行，ACE Music ACE-Step v1.5 XL 免费云端 Custom 模式生成，135 秒，48kHz 立体声，约 192 kbps，mean -18.2 dB、max -1.3 dB 无削波。歌词、Style 提示词、操作步骤与验收要点见 `assets/samples/README.md`。

该音频仅供试听与参数参考，不含商业授权。SkillHub 发布包因平台禁止上传 `.mp3` 不带音频文件，示例说明保留在包内；完整 MP3 随 GitHub 仓库与 Release 分发。

## 参考文件

- `references/genre-catalog.md` 曲风全表与融合规则
- `references/instrument-catalog.md` 中西乐器全表与意象编曲
- `references/vocal-mapping.md` 男女声部、调性、音域匹配
- `references/providers.md` 后端接口参数与官方信源
- `references/free-platforms.md` 个人非商用免费渠道、效果榜单、授权边界
- `references/commercial-platforms.md` 可商用渠道选型、授权快照、场景矩阵与证据清单
- `references/pay-gate.md` 付费与凭据闸门、官方价目速查
- `references/qa-checklist.md` 试听验收清单与单变量版本对比
- `references/lyric-guide.md` 歌词结构与积极内容约束
- `references/originality.md` 原创性预检口径与重合率边界
- `references/score-guide.md` 真实转谱与编曲参考稿规则
- `assets/samples/README.md` 《山风寄远》非商用示例说明

## 边界

AI 生成结果随机，同一提示词两次结果可能不同。声部与调性属于概率性匹配，枚举字段可提高命中率，无法保证每个音都在目标音域。商用前核对平台条款与授权范围。
