# 乐器目录

完整收录用户给定乐器清单，按中西与演奏法分组。编曲时从表中选 2 至 5 件主乐器，其余作为隐含铺底由模型补足。

## 西式乐器

### 弦乐器

小提琴 Violin、中提琴 Viola、大提琴 Cello、低音提琴 Double Bass、竖琴 Harp、古典吉他 Classical Guitar

### 木管乐器

长笛 Flute、短笛 Piccolo、单簧管（黑管）Clarinet、双簧管 Oboe、大管（巴松）Bassoon、萨克斯管 Saxophone

### 铜管乐器

小号 Trumpet、圆号 French Horn、长号 Trombone、大号 Tuba、短号 Cornet

### 打击乐器

定音鼓 Timpani、木琴 Xylophone、三角铁 Triangle、钹 Cymbal、小军鼓 Snare Drum、大军鼓 Bass Drum

### 键盘乐器

钢琴 Piano、管风琴 Organ、手风琴 Accordion、电子琴 Keyboard、古钢琴 Harpsichord

## 中式乐器

### 吹管乐器

笛、箫、唢呐、笙、葫芦丝、埙、巴乌

### 拉弦乐器

二胡、京胡、板胡、高胡、马头琴

### 弹拨乐器

古琴、古筝、琵琶、阮、三弦、月琴、柳琴

### 打击乐器

鼓、锣、钹、梆子、木鱼、编钟、编磬

## 意象编曲映射

用户用文字描述画面时，按语义选乐器。下列映射为启发式建议，用于生成提示词，不作为唯一答案。

| 意象关键词 | 首选乐器 | 备选 |
|---|---|---|
| 清晨、露水、山雾 | 长笛、箫 | 竖琴、古筝 |
| 江湖、武侠、远行 | 二胡、琵琶 | 鼓、低音提琴 |
| 宫廷、庆典、庄严 | 编钟、编磬、唢呐 | 定音鼓、管风琴 |
| 江南、水乡、烟雨 | 古筝、笛、琵琶 | 钢琴、竖琴 |
| 草原、马群、辽阔 | 马头琴、长笛 | 大提琴、小号 |
| 深夜、孤独、思念 | 大提琴、二胡、钢琴 | 埙、萨克斯 |
| 喜庆、年节、热闹 | 唢呐、锣、鼓 | 小号、钹 |
| 科技、赛博、机械 | 电子琴、合成器 | 低音提琴、三角铁 |
| 战斗、冲锋、史诗 | 定音鼓、大军鼓、铜管 | 电吉他、唢呐 |
| 禅意、冥想、空灵 | 古琴、埙、箫 | 钢琴、编磬 |
| 童真、轻快、游戏 | 木琴、短笛、柳琴 | 小号、钢片琴 |
| 浪漫、亲密、告白 | 钢琴、小提琴、萨克斯 | 古筝、竖琴 |
| 离别、悲伤、追忆 | 大提琴、二胡、钢琴 | 箫、巴乌 |
| 沙漠、异域、神秘 | 琵琶、手鼓、埙 | 大管、钹 |

## 中西融合规则

- 一件中国旋律乐器配一组西式铺底。例：二胡主旋律，弦乐群铺底，低音提琴走根音。
- 中西打击乐不同时打满。锣与大军鼓二选一，梆子与小军鼓二选一。
- 五声音阶旋律配西式和声时，避开与偏音冲突的和弦，用挂留和弦或五度和声。
- 唢呐与铜管都属强穿透乐器，同曲出现时错开段落，不叠在同一小节。
- 古琴音量小，编曲时写成近麦独奏段落，周围留白，不压在鼓组上。

## 后端乐器字段对照

| 后端 | 乐器控制方式 | 上限 |
|---|---|---|
| ChatCut | 提示词写 instrument 短语 | 建议 2 至 5 件 |
| Mureka | 提示词写乐器；单轨端点 generate_type 可指定 Drum/Bass/Guitar/Keyboard/Percussion/Strings/SynthFX/Brass/Woodwinds | 单轨 1 类，混音靠提示词 |
| 火山豆包 v4.3 | Instrument 枚举字段 | 最多 5 个 |
| Google Lyria | 提示词 + 多轮单轨编辑 | 每段 1 次编辑 |
| 天谱乐 | 中文提示词 | 建议 2 至 5 件 |

## 豆包 Instrument 可用枚举

Flute、Electric Piano、Electric Guitar、Saxophone、Organ、Clean Electric Guitar、Brass、Strings、Distorted Electric Guitar、Trumpet、Violin、Synthesizers、Percussion、Cello、Banjo、Drums、Bass、Congas/Bongos、Keys、Guitar、Acoustic Piano、Acoustic Guitar

中文乐器名不在豆包 Instrument 枚举内，写进 Prompt 字段，或用 Genre=Chinese Style 配合提示词。
