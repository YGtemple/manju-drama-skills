---
name: shot-language-director
display_name: 镜头语言导演
description: 把剧本、分镜或一句话需求，翻译成可投喂视频模型的镜头设计——景别/机位/焦段/构图/运镜/转场/光影/调色/打戏/微表情，并给出为什么这样拍。当用户说画面平淡、AI 感重、镜头不会设计、想复刻某导演风格、要运镜或转场或打光或调色提示词、要给漫剧写分镜时使用。
---

# 镜头语言导演

把"想拍成什么样"变成"模型能照着生成的镜头参数"。输出必须能直接粘进提示词框。

## 一、先判断走哪条路

| 用户给的输入 | 走法 | 加载 |
|---|---|---|
| 一段剧本 / 剧情梗概 | 拆场 → 每场定景别节奏 → 逐镜给参数 | `references/shot-vocabulary.md` + `references/camera-moves.md` |
| 一句情绪或画面描述 | 反向选镜头：先定情绪，再倒推景别与运镜 | `references/emotion-to-shot.md` |
| 已有分镜，嫌平淡 | 查病灶（镜头雷同/无反应镜/无景别跳变）再改 | `references/editing-rhythm.md` |
| 要能直接抄的镜头参数 | 用五件套配方：焦段/机位/运动/停止触发/收尾景别 | `references/shot-recipes.md` |
| 一整场戏怎么排 | 按场景选镜头串：目击者/对峙/超能动作/角色登场/对话戏 | `references/scene-recipes.md` |
| 要写分镜提示词 | 套九条解剖式写法（景别+焦段+材质句+微动作+声音+台词） | `references/prompt-anatomy.md` |
| 要"电影感" | 光 + 色 + 颗粒三项一起给，缺一项就假 | `references/lighting.md` + `references/color-grading.md` |
| 人物脸总是崩 | 改成不拍脸：关键道具 + 肢体语言 + 手部特写 | `references/no-face-shots.md` |
| 想知道底层为什么这么拍 | 九条电影语法：轴线/跟焦/手持分级/后撤/静镜/景深/吞噬/甩镜/尺度 | `references/cinema-grammar.md` |
| 要从零做一条片子 | 五步流程：提示词三段 → 角色三视图 → 分镜 → 音效 → 配乐 | `references/production-workflow.md` |
| 要转场 | 按前后镜的"可连接点"选类型 | `references/transitions.md` |
| 打戏 / 人物脸假 | 走动作与表演分支 | `references/action-and-expression.md` |
| 要复刻某导演/某片 | 调作者签名镜头，不做笼统模仿 | `references/auteur-signatures.md` |

## 二、五条硬规则

1. **一镜只写一件事**。AI 一次只生成几秒，逼它演完整过程必穿帮。想拍流程，就拆成高峰瞬间的短单镜头。
2. **每个动作镜后跟一个反应镜**。没有反应镜，观众不知道这件事对他意味着什么，画面就"平"。
3. **景别必须有跳变**。相邻两镜景别相同就是剪辑断点；要么跳一级（中景→特写），要么换轴。
4. **运镜必须写"什么时候停"**。写 `运动 → 触发条件（人物停步/回头/入中景/落地）→ 收尾景别`，三样缺一模型就乱停。写不出动机的运镜删掉。具体填法见 `references/shot-recipes.md`。
5. **光、色、颗粒成组给**。只写"电影感"等于没写；要写清主光方向、暗部色相、高光色相、颗粒规格。
6. **每镜带一句材质要求**。写"皮肤必须具有真实毛孔、雀斑和自然纹理"，不写"皮肤真实"。这句单独成行，是反 AI 塑料脸的总开关。

## 三、单镜输出格式（固定六字段，不许缺项）

```
镜号 · 时长
景别 / 机位高度 / 焦段
构图（主体在画面哪一格、前景遮挡、留白方向）
运镜（起幅→落幅，速度，动机）
光影（主光方向+色温，暗部色相，高光色相）
画面描述（谁在做什么，动作到哪一帧停）
衔接（接哪一镜，靠什么连接点）
```

漫剧/短剧交付时用表格；单条镜头试拍时用上面这段文本。

## 四、标准工作流

1. 读剧本，标出**情绪拐点**（人物态度变化的那一下）。
2. 拐点前用中景/中近景铺，拐点用特写砸，拐点后用空镜或拉远收。
3. 每场挑 1 个"主镜头"定调（低机位压迫 / 高机位渺小 / 平视中立），全场不换轴。
4. 按六字段写满，再回头删掉所有"没有新信息"的过场镜。
5. 自查三问：这场删掉一半镜头还讲得通吗？有没有连续两镜同景别？每个运镜说得出动机吗？

## 五、脚本

`scripts/build_shot_prompt.py` 把结构化字段拼成中英文提示词，避免手写漏项。

```bash
python3 scripts/build_shot_prompt.py --demo
python3 scripts/build_shot_prompt.py --json shot.json --lang zh
```

## 六、参考文件

- `references/shot-vocabulary.md` — 20 个镜头词 + 景别/机位/焦段/构图对照
- `references/camera-moves.md` — 9 种运镜 + 7 种情绪命名运镜 + 组镜 + 作者签名
- `references/shot-recipes.md` — **逐镜配方**：焦段/机位/运动/停止触发/收尾景别五件套，附八个实拍镜头原样拆解
- `references/scene-recipes.md` — **场景镜头串**：目击者/对峙/超能动作/角色登场/对话戏五套整场排法
- `references/prompt-anatomy.md` — **提示词解剖**：九条写法 + 填空模板 + 自检五问
- `references/cinema-grammar.md` — **电影语法**：轴线/跟焦/手持三档/后撤揭示/静镜/景深/视角吞噬/甩镜/过肩建尺度
- `references/no-face-shots.md` — **不拍脸的分镜法**：围绕道具找切入点，四种可抄镜头
- `references/production-workflow.md` — **创作流程**：提示词三段、角色三视图设定卡、音效按秒写、配乐指定乐器
- `references/auteur-signatures.md` — 斯皮尔伯格反应镜头、王家卫抽帧拖影、迈克尔贝环绕、希区柯克变焦、荷兰角等作者签名
- `references/transitions.md` — 9 种转场与选择条件
- `references/lighting.md` — 侧逆光/逆光/斑驳光等布光法与提示词要素
- `references/color-grading.md` — 7 种情绪调性与完整提示词模板
- `references/action-and-expression.md` — 4 类高燃打戏 + 微表情词表
- `references/editing-rhythm.md` — 高峰瞬间、时间遥控器、拼图法 vs 切蛋糕法
- `references/emotion-to-shot.md` — 情绪→镜头反查表
- `references/sources.md` — 知识来源与可追溯的视频清单

## 七、边界

本技能只解决**镜头语言**——景别、机位、焦段、运镜、光、色、转场、表演、流程。

**题材逻辑不在这里。** 惊悚片怎么吓人、喜剧怎么抖包袱、科幻怎么建立世界观、悬疑怎么埋线，各是另一套创作逻辑，不能靠同一个技能包打所有题材。接到这类需求时，先用本技能把镜头写对，题材层面的结构另找对应技能，或者问用户要题材参考。

判断依据：同一个"中近景固定机位"，放在恐怖片里是压迫，放在喜剧里是等待笑点——镜头一样，逻辑不同。

