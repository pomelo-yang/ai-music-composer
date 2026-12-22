# 曲风目录

主流曲风大类与融合规则。曲风名同时给中文与后端可识别的英文枚举，减少模型误读。

## 大类总表

| 大类 | 英文 | Mureka styles 枚举 | 豆包 Genre 常用值 | 典型 BPM | 情绪基调 |
|---|---|---|---|---|---|
| 流行 | Pop | pop | Pop | 90至130 | 明亮、亲近、传唱 |
| 电子 | Electronic | edm / house | Electronic | 120至150 | 律动、合成器、科技感 |
| 爵士 | Jazz | jazz | Jazz | 60至140 | 摇摆、即兴、慵懒 |
| 嘻哈说唱 | Hip-Hop/Rap | 无枚举，提示词 | Hip-Hop | 80至110 | 节奏强、歌词积极 |
| 古典 | Classical | 无枚举，提示词 | Classical | 自由 | 结构严谨、管弦 |
| 民谣 | Folk | folk | Folk | 70至120 | 叙事、木吉他、朴素 |
| 节奏布鲁斯 | R&B | r&b | R&B/Soul | 60至100 | 律动、转音、柔滑 |
| 蓝调 | Blues | 无枚举，提示词 | Blues | 60至95 | 忧郁、十二小节、弯音 |
| 乡村 | Country | 无枚举，提示词 | Country | 80至120 | 吉他、口琴、叙事 |
| 雷鬼 | Reggae | 无枚举，提示词 | Reggae | 70至100 | 反拍、松弛、阳光 |
| 拉丁 | Latin | latin | Latin | 90至140 | 打击乐、热烈、舞动 |
| 金属 | Metal | rock | Metal | 120至200 | 失真、力量、紧张 |
| 世界音乐 | World | 无枚举，提示词 | World | 自由 | 民族节奏、地域音色 |
| 民歌 | Folk | folk | Folk | 自由 | 旋律朴素、口传感 |
| 新民族风 | New Ethnic | 无枚举，提示词 | Chinese Style | 70至130 | 五声音阶、中西融合 |

## 细分标签

曲风下可叠加细分标签，提高识别度。单个主曲风最多配 2 个细分标签。

| 大类 | 细分标签 |
|---|---|
| 流行 | City Pop、Dream Pop、Indie Pop、Mandopop、Synth Pop |
| 电子 | House、Techno、Ambient、Trap、Lo-fi、Future Bass |
| 爵士 | Bebop、Cool Jazz、Bossa Nova、Swing、Jazz Ballad |
| 嘻哈说唱 | Boom Bap、Trap Rap、Melodic Rap、Old School |
| 古典 | Baroque、Romantic、Minimalism、Film Score |
| 民谣 | Acoustic Folk、Folk Rock、Indie Folk、校园民谣 |
| R&B | Neo Soul、Contemporary R&B、PBR&B |
| 蓝调 | Delta Blues、Electric Blues、Chicago Blues |
| 乡村 | Country Pop、Americana、Bluegrass |
| 雷鬼 | Roots Reggae、Dancehall、Dub |
| 拉丁 | Salsa、Bachata、Bossa Nova、Reggaeton |
| 金属 | Heavy Metal、Power Metal、Metalcore、Doom Metal |
| 世界音乐 | Celtic、Afrobeat、Flamenco、Andean |
| 新民族风 | 国风、古风、戏腔流行、民族电子 |

## 融合规则

- 主曲风最多 3 个。豆包 v4.3 Genre 字段逗号分隔最多 3 个，Mureka styles[] 可多选，ChatCut 写在 prompt 里。
- 融合按主次排序。第一个是主曲风，决定鼓组与整体律动；第二个决定色彩乐器；第三个只做点缀。
- 节奏差距大于 40 BPM 的曲风不硬融。例如 Doom Metal 与 Ambient 融合时取中间速度，并明确交代由哪一方主导。
- 民族曲风与电子曲风融合时，用五声音阶旋律配电子鼓组，避免中西乐器同时占满中频。
- 说唱融合其他曲风时，歌词约束不放松。无论 Trap 还是 Boom Bap，内容保持积极向上。

## 推荐组合

| 场景 | 组合 | 理由 |
|---|---|---|
| 游戏战斗 | Electronic + Metal | 电子节拍推速度，金属吉他给力量 |
| 游戏探索 | Ambient + World | 氛围铺底，民族音色制造地域感 |
| 国风短视频 | 新民族风 + Pop | 五声旋律可记忆，流行结构易传播 |
| 深夜电台 | Jazz + R&B | 慵懒律动，适合人声近讲 |
| 励志主题曲 | Pop + Electronic + Classical | 流行抓耳，电子推进，弦乐抬情绪 |
| 睡前故事 | Classical + Ambient | 低对比，慢速，少打击乐 |
