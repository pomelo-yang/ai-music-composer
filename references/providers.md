# 后端接口与参数

按优先级排列。所有接口信息来自官方文档，最近核实日期 2026-12-24。第三方网关不收录，避免授权风险。

## 1. ChatCut 内置音乐工具

当前环境可用，优先使用。消耗 ChatCut 积分，提交前必须经用户确认。

| 参数 | 取值 | 说明 |
|---|---|---|
| generationType | song / instrumental | song 为 AI 演唱，instrumental 为纯音乐配乐 |
| prompt | 最多 1024 字符 | 曲风、乐器、声部、调性、BPM、结构 |
| lyrics | 最多 5000 字符 | song 模式必填，支持段落标签 |
| gender | female / male | 仅 song 模式生效 |
| durationSeconds | 120 至 300 整数 | 视频短于 120 秒时不要传，避免强行拉长 |
| name | 文件名 | 便于交付识别 |

限制：无纯人声模式，song 模式可能自带伴奏。配乐模式用 instrumental，不要传歌词给演唱通道。

## 2. Mureka 官方开放平台（首个一键闭环适配器）

国内 `https://api.mureka.cn`，国际 `https://api.mureka.ai`，Bearer 鉴权。个人手机号加本人实名认证可开通 API Key，起购充值 ¥200，失败不收费（官方定价页说明，实际以控制台为准）。

本 skill 的 `scripts/mureka_client.py` 已覆盖下列完整链路。

### 2.1 歌词生成

`POST /v1/lyrics/generate`，请求 `prompt`，同步返回 `title` 与 `lyrics`。官方价 ¥0.08/首。

### 2.2 歌词生成歌曲

`POST /v1/song/generate`，异步任务，用 `GET /v1/song/query/{task_id}` 轮询，状态 `succeeded` 时读 `choices[]` 内的 `url`、`wav_url`、`flac_url`、`duration`、`lyrics_sections`。

| 字段 | 取值 | 说明 |
|---|---|---|
| lyrics | 必填，最多 5000 字符 | 支持中文段落标签 |
| model | auto / mureka-7.6 / mureka-o2 / mureka-8 / mureka-9 / mureka-9.5 | auto 选常规最新 |
| prompt | 最多 1024 字符 | 曲风、乐器、人声方向 |
| gender | female / male | 人声性别倾向，有参考音频时优先音频 |
| duration | 120 至 300 整数 | 仅 mureka-9.5 支持，指定时不可与 vocal_id、reference_id、melody_id 同用 |
| n | 默认 2，最大 3 | 按数量计费；本 skill 默认 1，避免重复扣费 |
| vocal_id | 音色克隆 ID | 由 vocal-clone 接口生成 |
| reference_id | 参考音乐 ID | 由 files/upload 生成（purpose: reference） |
| melody_id | 旋律 ID | 不可与其他控制项同用 |
| stream | boolean | 开启后进入 streaming 阶段可边生成边听 |

官方价：O2 / V8 / V9 为 ¥0.33/首，V7.6 为 ¥0.25/首，V9.5 为 ¥1/首，按 n 倍增。

### 2.3 生成纯音乐

`POST /v1/instrumental/generate`，用 `GET /v1/instrumental/query/{task_id}` 轮询。字段 `model`、`prompt`（最多 1024 字符）、`duration`（仅 mureka-9.5 支持，120 至 300 整数）、`n`、`stream`、`instrumental_id`。纯音乐不使用 `lyrics` 字段，也不传 `/v1/song/easy-generate`。

### 2.4 提示词生成歌曲

`POST /v1/song/easy-generate`。styles 枚举：pop、rock、jazz、r&b、edm、ambient、folk、latin、k-pop、j-pop、house、gospel、lo-fi、pop-rock。官方价 V7.6 / O2 / V8 / V9 为 ¥2.0/首，V9.5 为 ¥3/首。

### 2.5 单轨生成

`POST /v1/track/generate`。generate_type 枚举：Vocals、Instrumental、Drums、Bass、Guitar、Keyboard、Percussion、Strings、SynthFX、Brass、Woodwinds。vocal_gender 仅 Vocals 时生效。官方价 ¥0.6/首。

### 2.6 分轨音频

`POST /v1/song/stem`，请求歌曲 `url`（mp3 或 m4a，支持不超过 10MB 的 base64 URL），返回 `zip_url`、`midi_zip_url`、`expires_at`。模型 `audio-separation-1` 输出 5 轨 wav（¥0.5/首），`audio-separation-2` 输出最多 12 轨 wav 与 MIDI（¥3/首），`audio-separation-3` 输出人声与伴奏 wav 与 MIDI（¥1.5/首）。

### 2.7 音乐转谱（真实曲谱来源）

`POST /v1/song/transcribe`，`song_id`、`upload_audio_id`、`url` 三选一，可选 `title`（最多 50 字符）。返回 `zip_url` 与 `expires_at`，ZIP 内含 `.musicxml`、`.pdf` 与带时间戳歌词 JSON。音频需 10 秒至 10 分钟、不超过 100MB，仅支持 1 个月内生成的 song_id。官方价 ¥1.5/首。适用于人声清晰、速度稳定的独唱，变速或节奏多变歌曲准确度下降。

这是本 skill 获取真实乐谱的推荐路径，`export_score.py` 的编曲参考稿不再冒充真实旋律。

### 2.8 文件上传与任务轮询

`POST /v1/files/upload` 用 multipart/form-data，purpose 取 reference、melody、instrumental、voice、audio、remix、soundtrack、lyrics-video，返回文件 `id`。生成任务返回 `id`、`status`、`model`、`watermarked`、`choices`，状态枚举 preparing、queued、running、streaming、reviewing、succeeded、failed、timeouted、cancelled。尾部带 5 秒水印音频时 `watermarked=true`，交付时保留。

## 3. 火山引擎豆包音乐

`https://open.volcengineapi.com`，Action=GenSongV4 预付费或 GenSongForTime 后付费，Version=2024-08-12，HMAC V4 签名。

| 字段 | 说明 |
|---|---|
| Prompt | 中文 5 至 700 字符，英文 5 至 2000 字符 |
| Lyrics | 与 Prompt 二选一，v4.0/4.3 优先 |
| ModelVersion | v4.0 / v4.3 / v5.0 |
| Genre | v4.3 最多 3 个，逗号分隔，v5.0 不生效 |
| GenreExtra | v4.3 次级曲风，最多 2 个 |
| Mood | v4.3 最多 2 个 |
| Gender | Female / Male，v5.0 不生效 |
| Timbre | v4.3 最多 3 个，v5.0 不生效 |
| Instrument | v4.3 最多 5 个，v5.0 不生效 |
| Key | v4.3 枚举，v5.0 不生效 |
| Kmode | Major / Minor |
| Tempo | v4.3 速度术语，v5.0 不生效 |
| Scene | v4.3 最多 3 个 |
| Duration | 30 至 240 秒 |
| Lang | 默认 Chinese |
| VodFormat | wav / mp3 |
| AigcWatermark | 显式水印开关 |

歌词标签：`[intro]` `[verse]` `[inst]` `[chorus]` `[bridge]` `[hook]` `[drop]` `[solo]` `[outro]`。

结构化控制最全的是 v4.3。若用户要求精细控制曲风、乐器、调性、声部，优先选 v4.3，不用 v5.0。

## 4. Google Lyria

`https://generativelanguage.googleapis.com/v1beta/interactions`，API 版本必须 v1beta，付费层。

| 模型 | 规格 | 价格 | 输入 |
|---|---|---|---|
| lyria-4 | 48kHz 立体声，约 45 秒至 5 分钟 | $0.10/请求，含每轮编辑 | 文字、纯器乐音频参考 |
| lyria-3.5 | 44.1kHz 立体声，约 3 分钟 | $0.08/首 | 文字、最多 10 张图片 |
| lyria-3-clip-preview | 44.1kHz，30 秒片段 | 见官方定价 | 文字、图片 |

- `lyria-4` 支持多轮编辑，含局部替换、扩展、前置、改歌词与单乐器层编辑，每次编辑单独计费。
- `lyria-4` 的音频参考必须是纯器乐，检测到人声、说话或哼唱会返回 `prohibited_content`。
- 所有人声语言列表不含中文演唱。中文演唱改用 Mureka、豆包、天谱乐或 ChatCut。
- 所有输出带 SynthID 水印，`lyria-4` 另带 C2PA 元数据，分发时须保留。
- Lyria RealTime（`lyria-realtime-exp`）与 Live Music API 已于 2026-12-15 关停，无自动迁移。

## 5. 天谱乐 TemPolor 统一接口

`POST https://api.tianpuyue.cn/open-apis/v1/song/generate`，Bearer 鉴权。一个 API Key 可切换 TemPolor 旗舰、Mureka、MiniMax Music 等模型，旗舰 ¥0.3/首起。中文提示词友好，`instrumental=true` 出纯音乐，不传 lyrics 时自动写词另计费。支持 4 轨与 8 轨分离、音乐转 MIDI，响应中 `audio_url` 为 MP3、`audio_hi_url` 为无损 WAV，下载地址 3 天内有效。提供面向 Claude、Codex、WorkBuddy、豆包等 Agent 的接入指南，未见独立 MCP。

## 6. Suno 官方 MCP

`https://api.suno.com/mcp`，官方直连 MCP，无需 API Key，OAuth 登录 Suno 账号授权，消耗当前 Suno 套餐积分，歌曲保存到 Suno 曲库。支持对话内生成、上传音频起歌、Cover、Mashup、Extend 与歌曲视觉。Suno 无面向公众的 REST 生成 API，本 skill 不接入第三方 Suno 网关。【来源：Suno 官方 MCP 页 https://suno.com/mcp 】

## 官方信源

- Mureka 歌词生成歌曲 https://platform.mureka.cn/docs/api/operations/post-v1-song-generate.html
- Mureka 生成纯音乐 https://platform.mureka.cn/docs/api/operations/post-v1-instrumental-generate.html
- Mureka 生成歌词 https://platform.mureka.cn/docs/api/operations/post-v1-lyrics-generate.html
- Mureka 单轨生成 https://platform.mureka.cn/docs/api/operations/post-v1-track-generate.html
- Mureka 分轨歌曲 https://platform.mureka.cn/docs/api/operations/post-v1-song-stem.html
- Mureka 音乐转谱 https://platform.mureka.cn/docs/api/operations/post-v1-song-transcribe.html
- Mureka 上传文件 https://platform.mureka.cn/docs/api/operations/post-v1-files-upload.html
- Mureka 定价 https://platform.mureka.cn/pricing
- Mureka 更新日志 https://platform.mureka.cn/docs/cn/changelog.html
- 火山引擎生成人声歌曲 https://volcengine.com/docs/84992/2091679
- Google Lyria 音乐生成 https://ai.google.dev/gemini-api/docs/music-generation
- Google Lyria 3.5 Pro 预览版 https://ai.google.dev/gemini-api/docs/models/lyria-3.5-pro-preview?hl=zh-cn
- 天谱乐开放平台首页 https://platform.tianpuyue.cn/home
- Suno 官方 MCP https://suno.com/mcp

## 选型建议

| 需求 | 首选 |
|---|---|
| 中文演唱，一键从歌词到音频与真实乐谱 | Mureka 适配器 |
| 中文演唱，需要曲风乐器调性全枚举 | 豆包 v4.3 |
| 中文演唱，多模型按单价切换 | 天谱乐统一接口 |
| 纯音乐 BGM，需要单轨控制 | Mureka track 或豆包 |
| 英文演唱，需要多轮分段编辑 | Lyria 4 |
| 对话内 OAuth 授权，用现有套餐积分 | Suno 官方 MCP |
| 上传图片生成音乐 | Lyria 3.5 |
