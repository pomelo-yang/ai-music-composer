# 后端接口与参数

按优先级排列。所有接口信息来自官方文档，检索日期 2026-12-22。第三方网关不收录，避免授权风险。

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

## 2. Mureka 官方开放平台

国内 `https://api.mureka.cn`，国际 `https://api.mureka.ai`，Bearer 鉴权。

### 歌词生成歌曲

`POST /v1/song/generate`，异步任务，用 `/v1/song/query/{task_id}` 轮询。

| 字段 | 取值 | 说明 |
|---|---|---|
| lyrics | 必填，最多 5000 字符 | 支持中文段落标签 |
| model | auto / mureka-7.6 / o2 / 8 / 9 / 9.5 | auto 选常规最新 |
| prompt | 最多 1024 字符 | 曲风、乐器、人声方向 |
| gender | female / male | 人声性别倾向，有参考音频时优先音频 |
| duration | 120 至 300 整数 | 仅 mureka-9.5 支持，不能与 vocal_id 等同时使用 |
| n | 默认 2，最大 3 | 按数量计费 |
| vocal_id | 音色克隆 ID | 由 vocal-clone 接口生成 |
| reference_id | 参考音乐 ID |由 files/upload 生成 |
| melody_id | 旋律 ID | 不可与其他控制项同用 |

### 提示词生成歌曲

`POST /v1/song/easy-generate`。styles 枚举：pop、rock、jazz、r&b、edm、ambient、folk、latin、k-pop、j-pop、house、gospel、lo-fi、pop-rock。prompt 最多 2000 字符。duration 仅 9.5 支持。

### 单轨生成

`POST /v1/track/generate`。generate_type 枚举：Vocals、Instrumental、Drums、Bass、Guitar、Keyboard、Percussion、Strings、SynthFX、Brass、Woodwinds。vocal_gender 仅 Vocals 时生效。这是官方接口里少见的乐器单轨控制。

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

## 4. Google Lyria 4

`https://generativelanguage.googleapis.com/v1beta/interactions`，API 版本必须 v1beta，付费层。`lyria-4` 生成 45 秒至 5 分钟 48kHz 立体声，`$0.10` 每次请求，每次编辑单独计费。

- Input 写完整提示词，含结构标签、时间戳、声部画像、乐器。
- 支持上传纯器乐音频做参考，多轮编辑可改单个乐器层。
- 人声语言列表不含中文。中文演唱改用其他后端。
- 所有输出带 SynthID 水印，lyria-4 另带 C2PA 元数据。

## 5. 天谱乐 TemPolor

`POST https://api.tianpuyue.cn/open-apis/v1/song/generate`，Bearer 鉴权，异步回调或轮询。中文提示词友好，支持文、音、图、视频生音乐，`instrumental=true` 出纯音乐，不传 lyrics 时自动写词另计费。

## 官方信源

- Mureka 歌词生成歌曲 https://platform.mureka.cn/docs/api/operations/post-v1-song-generate.html
- Mureka 单轨生成 https://platform.mureka.cn/docs/api/operations/post-v1-track-generate.html
- 火山引擎生成人声歌曲 https://volcengine.com/docs/84992/2091679
- Google Lyria 音乐生成 https://ai.google.dev/gemini-api/docs/music-generation
- Google Lyria Prompt Guide https://ai.google.dev/gemini-api/docs/lyria-prompt-guide
- 天谱乐开放平台 https://api.tianpuyue.cn/open-apis/v1/song/generate
- Suno API 状态说明 https://docs.sunoapi.com/guides/does-suno-have-an-api （第三方文档，仅作状态参考）
- Udio API 状态说明 https://apis.io/providers/udio （目录站，仅作状态参考）

## 选型建议

| 需求 | 首选 |
|---|---|
| 中文演唱，需要性别字段 | ChatCut 或 Mureka |
| 中文演唱，需要曲风乐器调性全枚举 | 豆包 v4.3 |
| 纯音乐 BGM，需要单轨控制 | Mureka track 或豆包 |
| 英文演唱，需要分段编辑 | Lyria 4 |
| 中文提示词，图生音乐 | 天谱乐 |

Suno 与 Udio 均无公开官方 API，本 skill 不接入其第三方网关。
