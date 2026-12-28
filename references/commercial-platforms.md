# 可商用渠道选型（商业交付版）

用途口径。门店背景播放、品牌宣传、短视频带货、客户广告、付费素材包与正式发行均按商用处理，即使没有直接收取音乐费用。个人试听、家庭娱乐与非营利分享请留在 `references/free-platforms.md`。

核实日期 2026-12-28。授权随平台条款与订阅档位变动，交付前以生成当日官网条款、账户内订单与下载凭据为准。本文件只给出渠道选型、授权边界与证据要求；账号注册、订阅购买、实名认证、API Key 申请与费用承担由用户自行完成。

## 一、商用渠道速查

| 渠道 | 商用档位与价格 | 中文演唱 | 下载与交付 | 授权边界与标识约束 |
|---|---|---|---|---|
| ACE Music ACE-Step v1.5 XL | 免费档即可商用；无生成额度与 MP3 下载限制 | 是 | MP3 无限下载；首次读取乐谱消耗 1 积分 | 服务条款 4.2 明确免费与商用许可，无需持续订阅；4.4 不保证版权与独占；署名非必需 |
| ACE Music 其他模型 | Creator $7.90/月，Artist $16.58/月 | 是 | 无限下载、优先队列、分轨；Artist 含 ACE Studio | 服务条款 4.3 按生成当时订阅判定；免费档生成不追溯补商用许可；退订不撤销已获许可 |
| Suno Pro / Premier / Platinum | Pro $10/月或 $96/年；Premier $30/月或 $288/年；Platinum $100/月或 $1200/年 | 是 | 每月 20 / 60 / 120 首下载；分轨与 Song Editor | 服务条款 `Permitted Commercial Use` 要求按档位配额经认可渠道下载；Remix 一律禁商用；不得移除指纹、水印与元数据；已获下载的商用权永久 |
| Mureka 付费订阅或 API 积分 | 国内 API 起充 ¥200；歌词生曲 ¥0.25 至 ¥1/首，提示词生曲 ¥2 至 ¥3/首 | 是 | 音频、分轨、真实转谱；人民币按官方定价页实时显示 | 服务条款 3(e) 规定购买积分或付费订阅者拥有 Output；免费档 Output 归平台且每次需署名；Remix 原则禁商用；保留平台水印与尾部 5 秒水印音频 |
| Stable Audio 3.0 | 托管 Solo $12/月起；自托管社区许可在年营收低于 $100 万时免费；超出需 Enterprise | 否，纯器乐与音效 | 无下载上限；支持分轨；最长约 6 分 20 秒 | 训练数据全授权并公布归因；社区许可营收门槛按主体及关联方合计；不得移除来源标识；不得用于训练竞品模型 |
| UdioMusic Studio 年付 Starter / Plus | Starter $120/年，Plus $174/年 | 是 | MP3 与可能存在的 WAV，须活跃付费档 | 商用授权与证书仅面向有效年付 Starter 或 Plus；月付与免费档不含商用授权；证书记录平台许可，不构成版权登记或独占保证 |
| ElevenLabs Music | Starter $6/月或 $60/年；约 900 积分/分钟 | 是 | 订阅内含音乐商用许可 | 自助套餐排除影视、电视与大型游戏，需 Enterprise；免费档不含商用权 |
| 火山引擎豆包音乐大模型 API | 企业实名认证首次套餐包可 0 元试用；套餐包与按时长计费并行 | 是，中英文 | API 输出完整人声歌曲与纯音乐 | 依《生成式模型服务专用条款》与订单授权；禁止删除、篡改或隐匿深度合成标识；面向公众提供生成服务须自行完成安全评估与算法备案 |

## 二、按业务场景选渠道

| 场景 | 首选 | 备选 | 关键核对 |
|---|---|---|---|
| 门店与办公场所背景播放 | ACE-Step v1.5 XL 免费档 | Stable Audio 自托管社区许可 | 平台许可覆盖音轨使用，公共场所公开表演是否另涉集体管理或地方许可，需单独核对 |
| 品牌短视频、外卖平台宣传与带货视频 | ACE Music Creator | Suno Pro、Mureka 付费 API | 自有歌词、出镜肖像与配音声音的权利链；平台下载配额 |
| 中文古风、国风与方言演唱 | ACE-Step v1.5 XL | Mureka 付费 API | 中文咬字与声部稳定性；生成后按 `qa-checklist.md` 试听 |
| 正式发行与流媒体上架 | Suno Pro 或 Premier | Mureka 付费订阅 | 分发平台自身规则、内容识别系统与 AI 生成披露要求 |
| 客户广告、影视与游戏交付 | Mureka API 加书面授权 | Stable Audio Enterprise、ElevenLabs Enterprise | 合同赔偿条款、独占需求、格式与分轨、目标地区合规 |
| 纯器乐 BGM 与音效素材库 | Stable Audio 3.0 | ACE Music Creator 的纯音乐输出 | 自托管社区许可的 $100 万营收线；禁止宣称纯 AI 作品由人类制作 |

## 三、四个关键判断

1. **商用授权与版权保护分离。** ACE Music 4.4、Suno 条款与 Udio 证书说明均不保证输出可获得版权登记或独占性。可主张的权利通常来自自有歌词、实质性人工编曲与完整创作记录。
2. **下载配额正在取代生成额度成为瓶颈。** Suno 自 2026-09-03 起按档位限制每月下载，Udio 曾关闭下载入口。ACE-Step v1.5 XL 的免费无限 MP3 下载因此在工程交付上具备实际价值，其代价是队列、格式与精确时长控制能力较弱。
3. **授权按生成当时的快照判定。** ACE Music 4.3 明确免费档生成不因事后升级获得商用权，Suno 与 Udio 则把商用权绑定在已获下载或年付证书上。交付留档应包含模型、生成日期、套餐、订单与下载记录，形成可追溯证据链。
4. **免费可商用属特例，需防误读。** ACE-Step v1.5 XL 的免费商用只覆盖该模型，ACE Music 其他模型在免费档仍限个人非商用；Stable Audio 社区许可的免费商用以主体年营收低于 $100 万为界，超过门槛须另签 Enterprise 许可。

## 四、执行边界与证据清单

**选型层，默认。** 只输出场景、档位、授权边界、估算费用与官方入口，不代购订阅、不代持凭据、不提交付费任务。

**一键提交层，用户显式开启后。** Mureka 适配器仍按 `references/pay-gate.md` 执行 dry-run 预览、报价复述与 `--confirm-paid` 闸门。密钥只从环境变量 `MUREKA_API_KEY` 读取。

**商业交付前四项核对。**

1. 生成当时的模型、套餐、订阅有效期与订单记录。
2. 通过官方认可渠道下载的原始文件，保留 SynthID、C2PA、音频尾部水印与元数据。
3. 歌词、参考音频、声音克隆与目标人物的权利证明。
4. 分发平台规则与所在地 AI 生成内容标识要求。

**示例素材隔离。** `assets/samples/山风寄远.mp3` 仅作试听与效果参考，不附带商业授权。商用交付须由用户按上述可商用渠道重新生成并自行核对授权。

## 五、官方信源（核实日期 2026-12-28）

- ACE Music 套餐与价格 https://acemusic.ai/zh/pricing
- ACE Music 服务条款第 4.1 至 4.4 节 https://acemusic.ai/terms/
- ACE Music 商用许可、歌词权利与隐私 https://acemusic.ai/zh/help/articles/commercial-use-and-privacy
- Suno 套餐与价格 https://suno.com/
- Suno Terms of Service，2026-09-03 生效 https://suno.com/terms
- Suno 官方 MCP https://suno.com/mcp
- Mureka Terms of Service 第 3(e)、3(f)、4(b)、9 节 https://www.mureka.ai/terms
- Mureka 国内 API 定价 https://platform.mureka.cn/pricing
- Stability AI 发布公告 Stable Audio 3.0 https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models
- Stability AI 授权与部署说明 https://stability.ai/deployment
- Stability AI 可商用性分析 https://stability.ai/explainers/can-ai-generated-music-be-used-commercially
- UdioMusic Studio 套餐 https://www.udiomusic.com/pricing
- UdioMusic Studio 商用授权与证书 https://www.udiomusic.com/commercial-license
- UdioMusic Studio Terms of Service，2026-11-02 更新 https://www.udiomusic.com/terms
- ElevenLabs 定价 https://elevenlabs.io/pricing
- 火山引擎《生成式模型服务专用条款》 https://volcengine.com/docs/6461/1408109
- 火山引擎控制台开通服务指南 https://volcengine.com/docs/audio-video-understanding-and-processing/console-service-activation-guide?lang=zh
- ACE-Step 1.5 开源模型页 https://modelscope.cn/models/ACE-Step/Ace-Step1.5/summary
