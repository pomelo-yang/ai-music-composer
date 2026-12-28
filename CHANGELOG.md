# 更新说明

## 1.0.5

- 新增可商用渠道选型。新建 `references/commercial-platforms.md`，按免费可商用与付费可商用两档列出 ACE Music ACE-Step v1.5 XL、ACE Music Creator/Artist、Suno Pro/Premier/Platinum、Mureka 付费订阅与 API、Stable Audio 3.0、UdioMusic Studio 年付 Starter/Plus、ElevenLabs Music 与火山引擎豆包音乐大模型 API；补场景矩阵、四项授权判断、商业交付证据清单与官方信源。
- 生成前确认新增用途与授权一项，明确门店播放、品牌宣传、带货视频、广告与正式发行按商用处理；工作流第 6 步拆成个人非商用与商业交付两轨，默认停在选型层，付费提交仍走 `references/pay-gate.md`。
- 明确授权快照与水印边界。免费档生成通常不因事后升级获得商用许可，Suno 与 Mureka 的 Remix 输出原则禁商用，商业许可不保证版权登记或独占性，平台水印与深度合成标识不得移除。
- 新增非商用示例素材。将 AI 创作的《山风寄远.mp3》纳入 `assets/samples/`，附 `assets/samples/README.md`，记录 135 秒、48kHz 立体声、约 192 kbps、mean -18.2 dB、max -1.3 dB、MD5 `9eea94df52070bda483718205905acee`、完整歌词、Style 提示词、复现步骤与官方入口；明确仅作试听与参数参考，不含商业授权。
- 处理分发包差异。SkillHub 文件类型黑名单包含 `.mp3`，其发布包不带音频文件，仅保留示例说明；完整 MP3 随 GitHub 仓库与 Release 分发。
- `assets/music-brief.json` 增加可选 `usage` 字段，用于记录用途、渠道与授权边界；`SKILL.md`、`README.md` 与 `references/free-platforms.md` 同步补齐入口与引用。
- 所有渠道条款、价格与政策标注官方信源，最近核实日期 2026-12-28。
- 辩证提示。可商用渠道给出的是平台条款下的使用权，与版权登记、独占性或免于第三方权利主张相互独立，付费订阅不自动解决著作权归属问题。授权按生成当时的模型与档位快照判定，免费档生成通常不因事后升级获得商用许可，Suno 与 Mureka 的 Remix 输出原则禁商用，条款与价格随时变动，商业交付前须以生成当日官网条款、订单与下载凭据为准。随包《山风寄远.mp3》限定非商用试听与参数对照，尽管其底层 ACE-Step v1.5 XL 在 ACE Music 条款下允许免费商用，仍不得以该示例文件直接交付门店、品牌或广告客户。水印与深度合成标识不得移除，公共场所播放与分发平台规则另行核对。原创性无法事前承诺全网重合率，商业交付须保留创作记录并做人工审听与必要法务复核。

## 1.0.4

- 补齐执行闭环。新增 `scripts/mureka_client.py`，仅用 Python 标准库，覆盖歌词生成、歌曲与纯音乐生成、任务轮询、音频下载、分轨与真实转谱。凭据只从环境变量 `MUREKA_API_KEY` 读取，不落盘、不进交付物；所有扣费动作默认 dry-run，须显式 `--confirm-paid` 才提交。已用本地模拟服务完成端到端验证，零扣费、零凭据泄漏。
- 修正端点错误。`build_prompt.py` 的 `score` 模式 Mureka 端点由 `/v1/song/easy-generate` 改为 `/v1/instrumental/generate`，移除不存在的 `instrumental` 字段，prompt 上限按官方 1024 字符；`duration` 限定 mureka-9.5 与 120 至 300 秒。
- 修正文档过期条目。`providers.md` 补 Mureka 歌词生成、纯音乐、分轨、转谱、上传与官方价目；确认 `lyria-4` 为官方现行 48kHz、45 秒至 5 分钟、$0.10/请求模型，补充 `lyria-3.5` 与 RealTime 关停信息；`free-platforms.md` 将 Suno 官方 MCP `https://api.suno.com/mcp` 标为可用，无需 API Key、OAuth 授权。
- 降格曲谱与原创性承诺。`export_score.py` 明确旋律段为对所有输入固定的编曲示意模板；`similarity_guard.py` 改名为音量包络粗筛，支持 ffmpeg 解码并输出方法局限；真实乐谱改走 `/v1/song/transcribe`，返回 MusicXML、PDF 与带时间戳歌词 JSON。
- 补付费与凭据闸门。新增 `references/pay-gate.md`，含报价复述模板、官方价目速查、凭据禁止项与失败降级路径；更新 `SKILL.md` 授权边界。
- 补验收与迭代回路。新增 `references/qa-checklist.md` 与 `scripts/compare_versions.py`，支持逐项听检与单变量版本对比。
- 所有接口、价格与政策信息标注官方信源，最近核实日期 2026-12-24。
- 免费渠道按个人非商用口径收敛。`references/free-platforms.md` 保留云端含演唱 7 条、本地或官方 Space 3 条、纯音乐 2 条，排除 9 条并逐条注明原因，明确门店播放、品牌宣传与带货视频属商用，须另走付费档。
- 实测 ACE Music ACE-Step v1.5 XL 免费云端直出。女声国风流行《山风寄远》按 Custom 模式提交 179 字歌词与 174 字风格，生成 2 首备选并下载 MP3；实测时长 135 秒，48kHz 立体声，mean -18.2 dB、max -1.3 dB 无削波，免费档不支持精确锁时长。

## 1.0.3

- 主版图标定稿为霓虹电音风格。深墨底，青紫粉发光双八分音符，底部均衡器柱，无文字。`assets/icon.svg` 与 `assets/icon-512.png` 已替换为该版，与 `assets/icons/icon-neon.*` 内容一致。

## 1.0.2

- 新增技能图标。双八分音符主体，配五线谱与声波弧线，无文字。深靛紫底与金色音符。源文件 `assets/icon.svg`，512 位图预览 `assets/icon-512.png`。
- 图标上传规范写入 README。SkillHub 发布包不带 PNG，图标单独上传拿外链后写入 frontmatter 的 `iconUrl`。GitHub 仓库可同放 SVG 与 PNG。

## 1.0.1

- 新增 `references/free-platforms.md`。列出当前免费且同时支持音频与演唱生成的渠道，含 ACE Music ACE-Step v1.5 XL、Suno、Mureka、天谱乐、即梦 SeedMusic、可灵、Udio 与本地开源 ACE-Step 1.5、YuE。逐项标注免费额度、下载、商用、中文演唱、API、MCP 与官方入口。
- 新增效果实现说明。收录 Artificial Analysis AA-Music v1.1 盲听 Elo 榜单，指出免费档可用模型与榜单高分模型存在落差，记录童谣实测反馈并标注样本局限。
- 明确授权边界。skill 只提供方式方法，账号注册、订阅付费、API Key、MCP 授权、密钥保管、生成提交与费用承担全部由用户自行完成。禁止索要密码、代存凭据、共享账号、规避用量限制。写入 SKILL.md 硬约束与新参考文件第四节。
- 所有新增政策信息标注官方信源，核实日期 2026-12-22。

## 1.0.0

- 首次发布。生成融合中西乐器与多元曲风的音乐，支持 AI 演唱完整歌曲与纯音乐配乐两种模式。
- 曲风覆盖流行、电子、爵士、嘻哈说唱、古典、民谣、R&B、蓝调、乡村、雷鬼、拉丁、金属、世界音乐、民歌、新民族风，最多 3 个主曲风融合。
- 乐器覆盖西式弦乐、木管、铜管、打击、键盘，以及中式吹管、拉弦、弹拨、打击。提供意象编曲映射表。
- 男女声部与调性匹配表。女高音、女中音、男高音、男中音、男低音、童声、沙哑摇滚嗓，配推荐调性与音域。
- 嘻哈说唱歌词积极向上硬约束，提示词自动追加正面内容声明。
- 配乐模式交付歌词与简谱曲谱，含 `export_score.py` 导出脚本。
- 原创性预检 `similarity_guard.py`。明确生成前无法测量全网重合率，不承诺任何百分比，只做提示词规避与用户曲库粗筛。
- 多后端适配：ChatCut 内置、Mureka、火山豆包 v4.3、Google Lyria 4、天谱乐。所有接口信息标注官方信源。
