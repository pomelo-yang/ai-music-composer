# 《山风寄远》非商用试听示例

定位。AI 创作歌曲的试听样本，用于对照曲风、声部、歌词结构与音频参数。仅作个人试听、效果参考与提示词示例，不附带任何商业授权，不得用于门店播放、品牌宣传、广告、带货视频或正式发行。

## 音频参数

| 项 | 值 |
|---|---|
| 文件 | `山风寄远.mp3` |
| SHA 校验 | MD5 `9eea94df52070bda483718205905acee` |
| 时长 | 135 秒 |
| 编码 | MP3，48kHz，立体声，约 192 kbps |
| 响度 | mean -18.2 dB，max -1.3 dB，无削波 |
| 生成渠道 | ACE Music 免费档，ACE-Step v1.5 XL，Custom 模式 |
| 输出模式 | full_song，女声国风流行，D 大调，96 BPM |

生成日期与条款快照见 `CHANGELOG.md` 1.0.4 与 `references/commercial-platforms.md`。ACE-Step v1.5 XL 在 ACE Music 服务条款 4.2 下允许商用，本 skill 仍将该随包示例限定为非商用，避免下游误把示例文件直接当作可交付商用素材。

## 歌词

```text
[Intro]

[Verse]
晨光漫过青石山岗
风把炊烟轻轻拉长
一盏茶香陪我望远方
云在坡上慢慢流淌

[Chorus]
山风寄远，天光正好
一程山水，一路歌谣
心随长笛向云梢
温暖在人间环绕

[Inst]

[Chorus]
山风寄远，天光正好
一程山水，一路歌谣
心随长笛向云梢
温暖在人间环绕

[Outro]
雾散山青，人未走远
余音落在晴天
```

## Style 提示词

```text
温暖辽阔的女声国风流行歌，新民族风融合流行，96 BPM，D 大调。以竹笛吹出开阔山风的长线条，古筝五声分解铺底，钢琴与大提琴托住温暖和声，轻手鼓只做克制的流行律动点缀，中西打击乐不同时打满。女高音清亮通透、温暖舒展、带轻气声，主歌叙述自然，副歌舒展上扬，结尾渐弱留白。Intro 由笛声与古筝轻起，间奏笛与古筝对答，整体明亮干净，编曲不堆砌厚重。
```

## 复现步骤

1. 登录 ACE Music，入口 https://acemusic.ai/create/?mode=lyrics ，出现套餐页时选免费套餐继续。
2. 模型菜单手动确认 ACE-Step v1.5 XL，切换 Custom 模式。
3. Lyrics 粘贴上方歌词，Style 粘贴上方风格描述，制作要求不放进歌词行。
4. 核对模型与费用显示为免费，点 Generate，到作品库试听并下载 MP3。
5. 按 `references/qa-checklist.md` 逐项听检，迭代时一次只改一个变量。

## 分发说明

SkillHub 文件类型黑名单包含 `.mp3`，故 SkillHub 发布包不包含本音频，仅保留本说明与该参数记录。完整 MP3 随 GitHub 仓库及 Release 分发，可从仓库 `assets/samples/` 路径获取。

## 官方信源

- ACE Music 免费写歌指南 https://acemusic.ai/zh/help/articles/make-songs-for-free
- ACE Music 套餐与价格 https://acemusic.ai/zh/pricing
- ACE Music 服务条款 https://acemusic.ai/terms/
- ACE Music 商用许可说明 https://acemusic.ai/zh/help/articles/commercial-use-and-privacy
