# AI 音乐创作 Skill

生成融合中西乐器与多元曲风的音乐。支持 AI 演唱完整歌曲与纯音乐配乐两种模式，按文字意义编曲，精准匹配男女声部与调性。

## 能力

- 两种输出：完整音乐含演唱，配乐含歌词与编曲参考稿。开启 Mureka 转谱后可附真实 MusicXML 与 PDF 乐谱。
- 曲风覆盖流行、电子、爵士、嘻哈说唱、古典、民谣、R&B、蓝调、乡村、雷鬼、拉丁、金属、世界音乐、民歌、新民族风，支持最多 3 个主曲风融合。
- 乐器覆盖西式弦乐、木管、铜管、打击、键盘，以及中式吹管、拉弦、弹拨、打击，中西可融合。
- 声部匹配：女高音、女中音、男高音、男中音、男低音、童声、沙哑摇滚嗓，配合调性与音域。
- 嘻哈说唱歌词强制积极向上，禁止暴力、毒品、歧视、炫富、性暗示。
- 原创性预检：提示词规避与用户曲库音量包络粗筛，不承诺全网重合率百分比。
- 双轨渠道选型。个人非商用免费渠道收敛于 `references/free-platforms.md`；可商用渠道按免费可商用与付费可商用两档列出 ACE Music、Suno、Mureka、Stable Audio、Udio、ElevenLabs 与火山引擎豆包音乐，附场景矩阵、授权快照与证据清单，见 `references/commercial-platforms.md`。
- 非商用试听示例。内置 AI 创作歌曲《山风寄远.mp3》，135 秒，48kHz 立体声，附歌词、Style 提示词、生成步骤与参数记录；仅作试听与参考，不含商业授权，见 `assets/samples/README.md`。

## 安装

在新会话中发给 WorkBuddy

```text
请安装 ai-music-composer 技能
```

## 依赖

Python 3.10 及以上。脚本只使用标准库。实际音频生成依赖下列后端之一。

- ChatCut 内置音乐工具，环境自带，消耗积分
- Mureka 官方 API，需 API key，已内置一键闭环适配器（歌词、生成、轮询、下载、分轨、真实转谱）
- 火山引擎豆包音乐 v4.3，需账号与签名凭据
- Google Lyria 4，需 API key，中文演唱不支持
- 天谱乐开放平台，需 API key
- Suno 官方 MCP，OAuth 授权，无需 API key，消耗 Suno 套餐积分

## 使用

1. 模糊需求先跑选项匹配

```bash
python scripts/match_music.py --brief "做一首国风励志歌曲，男声，二胡和鼓"
```

2. 复制 `assets/music-brief.json` 为 `music-brief.json`，填曲风、乐器、声部、结构、歌词。
3. 原创性预检

```bash
python scripts/similarity_guard.py --config music-brief.json --library <可选曲库目录>
```

4. 生成提示词

```bash
python scripts/build_prompt.py --config music-brief.json --out prompts.json
```

5. 用户确认后调用后端。选择 Mureka 一键闭环时，先预览请求体与报价，再复述并等用户确认。

```bash
python scripts/mureka_client.py run --prompts prompts.json --out-dir ./out
# 确认后加 --confirm-paid 执行；真实乐谱用 transcribe，分轨用 stem
```

6. 导出编曲参考稿，或走 Mureka `/v1/song/transcribe` 取真实乐谱

```bash
python scripts/export_score.py --config music-brief.json --out score.md
python scripts/compare_versions.py --base v1/music-brief.json --candidate v2/music-brief.json --out diff.md
```

## 文件结构

```text
SKILL.md                      工作流与硬约束
references/genre-catalog.md   曲风全表与融合规则
references/instrument-catalog.md 中西乐器全表与意象编曲
references/vocal-mapping.md   声部与调性匹配
references/providers.md       后端参数与官方信源
references/free-platforms.md  个人非商用免费渠道、效果榜单与授权边界
references/commercial-platforms.md 可商用渠道、场景矩阵、授权快照与证据清单
references/pay-gate.md        付费与凭据闸门、官方价目速查
references/qa-checklist.md    试听验收与单变量版本对比
references/lyric-guide.md     歌词结构与积极内容约束
references/originality.md     原创性预检口径
references/score-guide.md     真实转谱与编曲参考稿规则
assets/music-brief.json       输入模板，含用途与授权字段
assets/icon.svg               技能图标矢量源（双八分音符，无文字）
assets/icon-512.png           技能图标 512 位图预览
assets/samples/README.md      《山风寄远》非商用示例说明与提示词
assets/samples/山风寄远.mp3    AI 创作试听示例，非商用，GitHub 版随包分发
scripts/match_music.py        模糊需求匹配
scripts/similarity_guard.py   音量包络粗筛
scripts/build_prompt.py       多后端提示词生成
scripts/mureka_client.py      Mureka 一键闭环适配器
scripts/export_score.py       编曲参考稿导出
scripts/compare_versions.py   版本参数 diff
```

## 技能图标

`assets/icon.svg` 为当前主版图标源文件，风格为霓虹电音。双八分音符主体，深墨底配青紫粉发光音符与均衡器柱，无文字。改配色或造型时编辑 SVG，再用 Edge headless 重出 `assets/icon-512.png`。

另有 4 个候选风格放在 `assets/icons/`，与主版共用音符主体：`icon-neon.svg` 霓虹电音、`icon-guofeng.svg` 国风朱红、`icon-macaron.svg` 马卡龙清新、`icon-minimal.svg` 极简线描，各配同名 512 PNG。选定后把对应 SVG 与 PNG 复制为 `assets/icon.svg` 与 `assets/icon-512.png` 即可定稿。

SkillHub 发布分两步。图标 PNG 不能放进技能包，包内带 PNG 会触发文件类型拦截。图标需单独上传到 SkillHub 拿到外链，再把外链写入 `SKILL.md` frontmatter 的 `iconUrl` 字段。GitHub 仓库可同时放 SVG 与 PNG。

## 授权边界

默认零凭据，只提供方案、提示词、编曲参考稿与渠道选型。用途分个人非商用与商业交付两轨。用户显式开启一键后端后，账号注册、实名、充值与 API Key 申请仍由用户自行完成；密钥只从环境变量 `MUREKA_API_KEY` 读取，不落盘、不进交付物，付费提交前复述报价并等明确确认。skill 不索要账号密码或密钥明文，不代存凭据，不共享账号，不规避平台用量限制。详见 `references/pay-gate.md`、`references/free-platforms.md` 与 `references/commercial-platforms.md`。随包示例《山风寄远》仅作非商用试听，不含商业授权。

## 其他边界

AI 生成随机性高，同一提示词两次结果不同。声部与调性为概率性匹配，枚举字段可提高命中率。当前工具无法测量全网旋律重合率，无法保证 5% 阈值。商用前核对平台条款与授权范围。交付物保留平台水印。
