# 免费可用的音频与演唱生成渠道（个人非商用收敛版）

定位口径。个人学习、试听、家庭娱乐与非营利分享。筛选条件为免费生成、免费下载、允许个人非商用三项同时成立。商用交付、门店播放、品牌宣传、带货视频与付费分发请转 `references/commercial-platforms.md` 选型；其中 ACE-Step v1.5 XL 与 Stable Audio 具备各自条件下的免费商用许可，按商用清单的条款快照核对。

信息核实日期 2026-12-24。各平台政策变动快，使用前以官网当前页面与登录后的产品内条款为准。默认走零凭据路径，用户显式开启一键后端并自备凭据后，本 skill 可代为提交、轮询与下载，凭据只从环境变量读取，不落盘、不进交付物。付费与凭据闸门见 `references/pay-gate.md`。

## 一、首选清单，含人声演唱

### 1.1 云端直出，中文演唱优先

| 渠道 | 免费额度 | 下载 | 中文演唱 | 非商用条款要点 | 入口 |
|---|---|---|---|---|---|
| ACE Music 的 ACE-Step v1.5 XL | 无限 | MP3 | 是 | 按服务条款 4.2 免费即可商用，无需持续订阅；个人非商用无争议；官方 API 与 MCP 齐备 | acemusic.ai |
| 网易天音 | 免费体验 | 基础 MP3 | 是，含虚拟歌手 | 协议授非商业可撤销许可，平台外商用须另同意 | tianyin.music.163.com |
| 海绵音乐 | 注册送积分 | 是，带平台标识 | 是，中文优化 | 协议第 9.5 条约定权利与用户共有，大陆限个人非营利，须注明来源并保留标识 | haimian.com |
| 天工音乐 SkyMusic | 免费档有次数限制 | 是 | 是，含方言 | 非会员输出知识产权独占归天工，仅给个人非商业有限权利 | music.tiangong.cn |
| 即梦 SeedMusic | 每日赠积分 | MP3 | 是 | 条款未明确，商用与非商用边界尚未书面确认，列待核 | jimeng.jianying.com |

### 1.2 云端直出，语言或风格有缺口

| 渠道 | 免费额度 | 下载 | 缺口 | 入口 |
|---|---|---|---|---|
| ElevenLabs Music v2.5 | 10,000 credits 约 11 分钟 | 每天 5 首无损 | 官方语言列表未列中文，需实测；博客与帮助中心商用条款冲突，个人非商用不受影响 | elevenlabs.io/music |
| Google Gemini 的 Lyria 3.5 | Gemini App 免费层 | 是 | 8 种语言不含中文演唱，适合纯器乐或英文；带 SynthID 水印，未见免费层书面商用授权 | gemini.google.com |

### 1.3 本地或官方 Space，完全自主

| 渠道 | 许可 | 中文演唱 | 运行条件 | 入口 |
|---|---|---|---|---|
| ACE-Step 1.5 本地版 | 代码 MIT，最干净 | 是，50 余语种 | 本地推理环境与显卡 | GitHub 开源仓库 |
| YuE / YuE2 本地版 | 代码 Apache-2.0，YuE2 权重 CC BY-NC 4.0，非商用适配 | 是，含普通话粤语 | 本地推理环境与显卡 | GitHub 开源仓库 |
| MiniMax Music 3 官方 Space 或本地 | 须显著标注，年收入超 2000 万美元另授权 | 官方未列中文上限，需实测 | 官方 Space 免部署，本地需显卡 | huggingface.co/spaces/MiniMaxAI/MiniMax-Music3 |

## 二、纯音乐与 BGM 专项

不提供人声演唱，适合背景音乐、配乐与音效。

| 渠道 | 免费额度 | 下载 | 非商用条款要点 | 入口 |
|---|---|---|---|---|
| Stable Audio | 每月 50 credits，约 12 次完整混音 | 是 | 官方知识库写明所有套餐含商用授权，个人非商用无争议 | stableaudio.com |
| AIVA | 每月 3 次下载，最长 3 分钟 | MP3 与 MIDI | 需署名，版权归 AIVA | aiva.ai |

## 三、已排除渠道与排除原因

| 渠道 | 排除原因 |
|---|---|
| Suno 免费档 | 下载受限。2026-09-03 前注册最多 7 次试用下载，之后注册仅偶尔获得，且试用下载不可商用 |
| Mureka 免费档 | 每日 4 首可生成，下载仅会员开放 |
| 天谱乐免费档 | 每日 200 创作点，下载需购买套餐 |
| 可灵 Kling | 免费下载不可用，带水印 |
| Udio 免费档 | 全档禁下载，免费歌曲公开仅在线流播 |
| MusicMint | 生成免费，下载需付费，且为二手口径 |
| Soundraw | 下载必须付费 |
| Mubert | 免费档下载受限，官方标注不可发布到音乐流媒体平台 |
| Flow Music | 可下载 MP3/WAV/M4A，条款未明确且为二手口径，仅试水 |

排除不等于否定质量。Suno v6 在 AA-Music v1.1 人声榜 Elo 1148、纯音乐榜 1145，Mureka V9.5 人声 1101，付费档效果强势。个人非商用定位下，它们的免费档拿不到可用文件，故不列入主清单。

## 四、个人非商用仍需避开的四个坑

1. **个人使用容易越界。** 门店背景播放、品牌短视频、外卖平台宣传、带货视频与商品配乐都属于商用，即使没有直接收钱。网易天音、海绵音乐与天工音乐的免费许可均不覆盖这类用途。
2. **条款冲突与过期口径。** ElevenLabs 博客写明 Free 每天 5 首无损可商用须标注 ElevenMusic，帮助中心旧页仍写不含商业许可。正式商用前留档博客与产品内条款截图，或升 Starter。Udio 中文站流传的「免费每月 1200 首」失效，官方现为每天 2 次生成工具尝试。
3. **商业许可不等于可主张版权。** 多家平台条款不保证输出可获得版权。需要可主张的权利，须自行写词或做实质性人工创作并保留创作记录。海绵音乐还约定权利共有，天工音乐约定非会员输出知识产权独占归平台。
4. **免费档模型与榜单模型有落差。** 榜单前列 Mureka V9.6 Elo 1166、ACE Music v1 1157、Suno v6 1148，而免费档分别给 v7.5-all、v1.5 XL、v6-mini（1139）。Artificial Analysis 未收录本清单中的网易天音、海绵音乐、天工音乐、即梦、ACE-Step、YuE 与 MiniMax Music 3，效果只能引厂商自评或社区评测。

## 五、按场景快速选

| 场景 | 首选 | 备选 |
|---|---|---|
| 中文女声完整歌曲，云端直出 | ACE-Step v1.5 XL | 网易天音、海绵音乐 |
| 中文方言、戏腔、虚拟歌手 | 天工音乐 SkyMusic、网易天音 | 海绵音乐 |
| 完全自主、不依赖平台账号 | ACE-Step 1.5 本地版 | YuE / YuE2 本地版、MiniMax Music 3 |
| 英文或纯器乐，追求无损下载 | ElevenLabs Music v2.5 | Google Gemini Lyria 3.5 |
| 纯音乐 BGM | Stable Audio Free | AIVA |

## 六、授权边界

分两层执行，默认停在零凭据层。

**零凭据层（默认）**

1. 把模糊需求转成结构化编曲方案，含曲风、乐器、声部、调性、BPM、结构。
2. 生成歌词、提示词、编曲参考稿与原创性自检记录。
3. 给出渠道选型建议与官方入口说明。
4. 用 `mureka_client.py` 不带 `--confirm-paid` 输出请求体与预估费用，不联网、不扣费。

**一键后端层（用户显式开启后才启用）**

1. 用户自行完成账号注册、实名、充值与 API Key 申请，把密钥写入环境变量 `MUREKA_API_KEY`，不发给本 skill，不写入 skill 目录。
2. 提交前复述模型、数量、单价、总价、交付物与水印边界，等用户明确确认。
3. 确认后由 `mureka_client.py` 代为提交、轮询、下载音频、分轨与转谱包。

以下事项始终由用户自行完成，本 skill 不参与。平台账号注册、登录、实名、订阅购买与账户充值；API Key 申请、密钥保管与轮换；MCP 服务授权、令牌获取与权限配置；商用授权范围核对与第三方权利清理。

禁止行为。不得在文档、脚本、提示词或对话中要求用户提供账号密码或 API Key 明文。不得代用户保存凭据到 skill 目录。不得将凭据写入任何交付文件、日志或版本库。不得共享账号或规避平台用量限制。

## 七、官方信源

- ACE Music 免费写歌 https://acemusic.ai/zh/help/articles/make-songs-for-free
- ACE Music 套餐与价格 https://acemusic.ai/zh/pricing
- ACE Music 服务条款 https://acemusic.ai/terms/
- ACE Music 商用授权 https://acemusic.ai/help/articles/commercial-use-and-privacy
- ElevenLabs Music v2.5 公告 https://elevenlabs.io/zh/blog/music-v2-5-model
- Suno 下载政策更新 https://help.suno.com/en/articles/13876865
- Udio 套餐 https://www.udiomusic.com/pricing
- Stable Audio 商用授权 https://kb.stability.ai/knowledge-base/stable-audio-commerical-and-usage-licensing
- Google 音乐生成文档 https://ai.google.dev/gemini-api/docs/music-generation?hl=zh-cn
- MiniMax Music 3 官方模型卡 https://huggingface.co/MiniMaxAI/MiniMax-Music3
- MiniMax Music 3 Diffusers 文档 https://huggingface.co/docs/diffusers/zh/api/pipelines/minimax_music3
- Mureka 套餐 https://www.mureka.ai/subscribe
- 天谱乐收费标准 https://www.tianpuyue.cn/pricing
- 网易天音官网 https://tianyin.music.163.com
- 网易天音服务协议 https://tianyin.163.com/terms/user-agreement
- 海绵音乐用户服务协议 https://lf3-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/music/haimian_terms.html
- 天工音乐付费会员服务协议 https://static.tiangong.cn/fe/prod/music/vip_service_terms.html
- Artificial Analysis 音乐榜 https://artificialanalysis.ai/music/leaderboard/vocals
- 商用渠道选型与证据清单 references/commercial-platforms.md
- 示例素材非商用说明 assets/samples/README.md
