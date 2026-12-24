# 付费与凭据闸门

一键后端能补上从无到有的体验断层，同时引入凭据安全、费用失控与平台政策漂移三项风险。本文件把风险收在两道闸门内。

## 一、默认零凭据

未获用户明确开启前，本 skill 只做编曲方案、歌词、提示词、编曲参考稿、原创性预检和渠道选型。`mureka_client.py` 所有扣费子命令默认 dry-run，只打印请求体与官方价目，不联网、不扣费。

零凭据层可完成 `build_prompt.py`、`export_score.py`、`similarity_guard.py`、`compare_versions.py` 以及 `mureka_client.py` 不带 `--confirm-paid` 的全部预览。

## 二、凭据闸门

用户自行完成实名认证、API Key 申请与账户充值，然后把密钥写入当前运行环境的环境变量 `MUREKA_API_KEY`。密钥不发给助手，不写入 skill 目录，不写进 `music-brief.json`、`prompts.json`、`manifest.json` 或任何交付文件。

脚本只从 `os.environ["MUREKA_API_KEY"]` 读取，请求头使用 Bearer 鉴权，错误输出不回显密钥。

禁止行为。不得索要账号密码或 API Key 明文。不得代存凭据。不得共享账号或规避平台用量限制。不得把密钥提交到版本库或分享包。

## 三、报价闸门（提交前复述并等确认）

任何 `--confirm-paid` 动作之前，先把下表复述给用户，得到明确同意后再执行。

| 项 | 内容 |
|---|---|
| 后端与端点 | Mureka 国内站 `https://api.mureka.cn`，具体端点如 `/v1/song/generate` |
| 模型与数量 | 例如 `mureka-9.5`，`n=1` |
| 单价与总价 | 按官方定价页当前显示，注明 `n` 倍增与附加项单价 |
| 交付物 | 音频文件、歌词、真实转谱包或分轨包，按所选动作列明 |
| 水印与授权 | 保留平台水印与尾部 5 秒水印音频，商用授权按平台条款自行核对 |
| 失败与时效 | 生成失败不收费；转谱与分轨下载链接有 `expires_at`，生成后及时下载 |
| 确认语句 | 请回复「确认以该价格提交」 |

报价速查（Mureka 官方中国站定价页，核实 2026-12-24，实际以提交当日页面为准）

| 动作 | 单价 |
|---|---|
| 歌词生曲 auto / O2 / V8 / V9 | ¥0.33/首，按 n 倍增 |
| 歌词生曲 V7.6 | ¥0.25/首，按 n 倍增 |
| 歌词生曲 V9.5 | ¥1/首，按 n 倍增 |
| 提示词生曲 V7.6 / O2 / V8 / V9 | ¥2.0/首，按 n 倍增 |
| 提示词生曲 V9.5 | ¥3/首，按 n 倍增 |
| 纯音乐生成 | 以官方定价页当前显示为准 |
| 歌词生成 | ¥0.08/首 |
| 单轨生成 | ¥0.6/首 |
| 分轨 audio-separation-1 / 2 / 3 | ¥0.5 / ¥3 / ¥1.5 每首 |
| 音乐转谱 | ¥1.5/首 |
| 起购充值 | ¥200，失败不收费 |

【来源：Mureka 官方定价 https://platform.mureka.cn/pricing ；Mureka 更新日志 https://platform.mureka.cn/docs/cn/changelog.html 】

## 四、执行与降级

1. 先跑 dry-run，核对请求体字段与 `n` 值，默认 `n=1`。
2. 收到明确确认后执行 `--confirm-paid`，保存任务 ID 与 `manifest.json`，其中不含凭据。
3. 轮询遇到 `failed`、`timeouted`、`cancelled` 时如实报告 `failed_reason`，不自动重试，不并行多版本，避免重复扣费。
4. 网络中断时先用 `poll --task-id` 查询已提交任务，避免在不确定状态下重复提交。
5. 无凭据或用户拒绝付费时回退零凭据层，交付编曲方案、歌词、提示词与编曲参考稿，并给出官方入口由用户自行操作。

## 五、官方入口

- Mureka 国内 API https://platform.mureka.cn
- Mureka 国际 API https://platform.mureka.ai
- 天谱乐开放平台 https://platform.tianpuyue.cn/home
- Suno 官方 MCP https://suno.com/mcp
- ACE Music 免费写歌 https://acemusic.ai/zh/help/articles/make-songs-for-free
