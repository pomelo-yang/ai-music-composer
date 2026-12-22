# 免费可用的音频与演唱生成渠道

本文件只描述方式方法与能力边界。所有平台的账号注册、订阅、API Key 获取、MCP 授权、密钥保管、生成提交与费用承担，均由用户自行完成。本 skill 不代注册、不代付费、不持有用户凭据、不代用户调用付费接口。

信息核实日期 2026-12-22。各平台政策变动快，使用前以官网当前页面为准。

## 一、免费且同时支持音频与演唱的渠道

判定口径。音频指纯音乐或伴奏生成，演唱指含人声歌声的完整歌曲。两列都为是才入选。

| 渠道 | 免费生成 | 免费下载 | 免费商用 | 中文演唱 | 官方 API | 官方 MCP | 入口 |
|---|---|---|---|---|---|---|---|
| ACE Music 的 ACE-Step v1.5 XL | 是，无限 | 是，MP3 | 是，按条款 | 是 | 是，独立美元余额 | 是 | acemusic.ai |
| Suno 免费档 | 是，每日 50 积分 | 终身最多 7 次试用下载 | 否 | 是 | 否 | 否 | suno.com |
| Mureka 免费档 | 是，每日 4 首 | 否 | 否 | 是 | 是 | 是 | mureka.ai |
| 天谱乐 | 是，每日 200 创作点 | 否，需下载套餐 | 否，需书面授权 | 是，强项 | 是 | 未见 | tianpuyue.cn |
| 即梦 SeedMusic | 是，每日赠积分 | 是，MP3 | 条款未明确 | 是 | 火山引擎 API | 未见 | jimeng.jianying.com |
| 可灵 Kling | 是，每日灵感值 | 否，免费有水印 | 否 | 是 | 是 | 是 | kling.ai |
| Udio 免费档 | 是，每日 10 积分 | 否，全档禁下载 | 否，全档禁商用 | 是 | 否 | 否 | udio.com |
| ACE-Step 1.5 本地版 | 是，无次数限制 | 是，本地文件 | 是，MIT | 是，50 余语种 | 本地 REST | 无 | GitHub 开源仓库 |
| YuE / YuE2 本地版 | 是，无次数限制 | 是，本地文件 | 代码 Apache-2.0，YuE2 权重 CC BY-NC 4.0 | 是，含普通话粤语 | 本地脚本 | 无 | GitHub 开源仓库 |

## 二、效果实现

### 权威榜单口径

Artificial Analysis 音乐竞技场 AA-Music v1.1 采用盲听 Elo 评分，数据截至 2026-12-18 前后。该榜单未收录 ACE-Step、YuE、天谱乐、即梦、可灵，这些平台的效果判断只能引用厂商自评或社区评测，可信度低于盲听榜单。

| 榜单 | 前列模型 | Elo |
|---|---|---|
| 人声 AA-Music-Vocal v1.1 | Mureka V9.6，厂商口径，内测中 | 1166 |
| 人声 | ACE Music v1 | 1157 |
| 人声 | Suno v6 | 1148 |
| 人声 | Suno v6-mini | 1139 |
| 人声 | Mureka V9.5 | 1101 |
| 纯音乐 AA-Music-Instrumental v1.1 | Suno v6 | 1145 |
| 纯音乐 | Mureka V9.6，厂商口径 | 1144 |
| 纯音乐 | Suno v6-mini | 1110 |
| 纯音乐 | Mureka V9.5 | 1082 |

### 免费档能用到的模型与榜单模型有落差

这是选型时最容易被忽略的一点。榜单高分模型多数在付费档。

| 渠道 | 免费档可用模型 | 榜单高分模型是否免费可用 |
|---|---|---|
| ACE Music | ACE-Step v1.5 XL，v1 需积分 | 否，v1 免费档可试听但下载与商用需付费 |
| Suno | v6-mini | 部分，v6-mini 人声 1139、纯音乐 1110，属前列但非最高 |
| Mureka | v7.5-all | 否，V9.5 与 V9.6 需 Pro |
| 天谱乐 | 免费模型 | 未入榜，无法对比 |
| 即梦 | SeedMusic | 未入榜，厂商称擅长中文人声与复杂指令 |
| 可灵 | 基础模型 | 未入榜，音乐为视频模型附带能力 |
| Udio | 免费模型 | 旧模型 Elo 954，已不在前列 |
| ACE-Step 本地 | 1.5 | 未入榜，官方称介于 Suno v4.5 与 v5 |
| YuE 本地 | YuE / YuE2 | 未入榜，WildSongBench 自报 YuE2 均分 6.73，高于 ACE-Step 1.5 的 6.01 |

### 用户实测反馈

2026-12-22 童谣《快乐天天伴着我》实测。ACE Music v1 版本听感温和，语调接近真人演唱。ACE-Step v1.5 XL 版本节奏和演唱可用，人声机械感略强。该反馈来自单次同提示词对比，样本量小，仅作参考，不作普遍结论。

## 三、按需求选渠道

| 需求 | 首选 | 理由 |
|---|---|---|
| 免费且可下载可商用，云端 | ACE-Step v1.5 XL | 三项同时满足，中文演唱可用 |
| 免费且可下载可商用，完全自主 | ACE-Step 1.5 本地版 | MIT 许可，无次数限制，需本地硬件 |
| 追求榜单级人声质量 | Suno v6 或 ACE Music v1 | 需付费订阅，免费档仅有有限试用 |
| 中文国风戏腔 | 天谱乐或即梦 | 厂商定位中文场景，需订阅下载或商用 |
| 需要官方 API 与 MCP | Mureka 或 ACE Music | 文档完整，API 需单独充值 |
| 仅试听对比，不落地 | 任意免费档 | 注意下载与商用限制 |

## 四、授权边界

本 skill 的职责限于以下四项。

1. 把模糊需求转成结构化编曲方案，含曲风、乐器、声部、调性、BPM、结构。
2. 生成歌词、提示词、简谱曲谱与原创性自检记录。
3. 给出渠道选型建议与官方入口说明。
4. 在用户确认后，协助整理某个渠道所需的输入格式。

以下事项全部由用户自行完成，本 skill 不参与。

1. 平台账号注册、登录、实名与订阅购买。
2. API Key 申请、充值、密钥保管与轮换。
3. MCP 服务授权、令牌获取与权限配置。
4. 密钥写入环境变量或服务端配置。
5. 生成任务的最终提交、费用确认与下载。
6. 商用授权范围核对与第三方权利清理。

禁止行为。不得在文档、脚本、提示词或对话中要求用户提供账号密码。不得代用户保存 API Key 到 skill 目录。不得将用户凭据写入任何交付文件。不得共享账号或规避平台用量限制。

## 五、官方信源

- ACE Music 免费写歌 https://acemusic.ai/zh/help/articles/make-songs-for-free
- ACE Music 套餐与价格 https://acemusic.ai/zh/pricing
- ACE Music 服务条款 https://acemusic.ai/terms/
- ACE Music API 条款 https://acemusic.ai/api-terms/
- ACE Music 商用授权 https://acemusic.ai/help/articles/commercial-use-and-privacy
- Suno 套餐 https://suno.com/account
- Suno 下载政策更新 https://suno.com/blog/suno-updates-tos
- Suno 下载帮助 https://help.suno.com/en/articles/13876865
- Udio 套餐 https://www.udio.com/pricing
- Mureka 套餐 https://www.mureka.ai/subscribe
- Mureka API https://platform.mureka.ai
- 天谱乐收费标准 https://www.tianpuyue.cn/pricing
- Artificial Analysis 音乐榜 https://artificialanalysis.ai/music/leaderboard/vocals
