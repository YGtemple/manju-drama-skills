---
name: shot-language-director
display_name: 镜头语言导演
description: 把剧本、分镜或一句话需求，翻译成可投喂视频模型的镜头设计与完整生成提示词——景别/机位/焦段/构图/运镜/转场/光影/调色/色卡/材质/打戏/微表情/参考图绑定/首帧动作一致性/多图锁定范围/废片归档/生成段时长/尾帧衔接，并给出为什么这样拍。当用户要可直接复制到 HappyWan、Wan、Seedance、即梦等平台的视频提示词、分镜投喂稿、AI 短剧生成段，或说画面平淡、AI 感重、镜头不会设计、走位越轴、对话只会切脸、切镜不自然、运镜幅度小、时长拆得太碎、想复刻某导演风格、要运镜或转场或调色提示词、要给漫剧写分镜时使用；也用于"这里该用什么镜头""什么风格合适""这段怎么拍才不假""打戏怎么才有重量"这类提问。可灵／Kling 任务必须先进入 kling-visual-design，本模块提供通用镜头规则补充。
---

# 镜头语言导演

**原创技能设计：YGtemple**

把"想拍成什么样"变成"模型能照着生成的镜头参数"。输出必须能直接粘进提示词框。

**可灵／Kling 必须先分流。** 可灵画面设计、视频提示词、首尾帧、拼板适配及审片，必须先进入[可灵画面设计与提示词](../kling-visual-design/SKILL.md)，由当前可灵模块组织，再补本模块的通用规则。下述默认入口不能替代可灵入口；个人分镜格式、分段与人物挂图规则继续执行。

**其他镜头任务默认先走导演模式。** 用户说"我要拍一段 XX""这里该用什么镜头""什么风格合适"时，不要先翻术语表，先读 `references/director-mode.md`——那里有按场景反查镜头的对照表、风格选择表、固定输出格式。给方案永远回答三件事：**这一镜拍什么、为什么这么拍、拍不出来怎么办。**

只有用户明确要"查某个术语/某类运镜叫什么"时，才直接翻 `shot-vocabulary.md` / `camera-moves.md`。

**其他平台要“可直接复制去生成视频”的剧情提示词、投喂稿、生成段或分镜包，先读 `references/ai-video-feed-master.md`，再按它的路由读 `ai-dialogue-editing.md` 与 `shot-information-cut.md`；不要只凭本页摘要直接写。可灵写稿必须先走可灵模块及其提示词组织，再补上述通用检查。涉及关键帧/参考图绑定、首帧与动作不一致、尾帧误标、多图道具冲突、废片或旧版资产归档、投喂稿精简时，也必须读通用入口的对应清单。**

## 一、先判断走哪条路

| 用户给的输入 | 走法 | 加载 |
|---|---|---|
| **可灵／Kling 的画面设计、视频提示词、首尾帧、拼板适配或审片** | **必须先进入当前可灵模块；写稿先读其中的提示词组织，再补通用投喂检查与两份必读参考；只研究或审片取对应分支** | **[可灵必经入口](../kling-visual-design/SKILL.md)** |
| **其他平台：可直接投喂的视频提示词 / AI 短剧生成段 / 分镜投喂包** | **先走通用投喂入口：素材槽位、首帧一致性、多图锁定范围、情绪弧线、三层空间、长单元时长、连续调度、尾态、废片归档与禁区** | **`references/ai-video-feed-master.md`** |
| **其他镜头任务："我要拍 XX" / "这里用什么镜头" / "什么风格合适"** | **先走导演模式：五问 → 三段 → 反查表 → 固定输出格式** | **`references/director-mode.md`** |
| 一段剧本 / 剧情梗概 | 拆场 → 每场定景别节奏 → 逐镜给参数 | `references/shot-vocabulary.md` + `references/camera-moves.md` |
| 一句情绪或画面描述 | 反向选镜头：先定情绪，再倒推景别与运镜 | `references/emotion-to-shot.md` |
| 场景如何烘托情绪／多张人物场景图合为一张参考 | 用空间关系与镜头信息推动情绪；明确图号分工、入口与继承范围 | [场景与情绪调度](../kling-visual-design/references/scene-emotion-staging.md) + [编号参考板](../kling-visual-design/references/numbered-reference-board.md) |
| 已有分镜，嫌平淡 | 查病灶（镜头雷同/无反应镜/无景别跳变）再改 | `references/editing-rhythm.md` |
| 要能直接抄的镜头参数 | 用五件套配方：焦段/机位/运动/停止触发/收尾景别 | `references/shot-recipes.md` |
| 一整场戏怎么排 | 按场景选镜头串：目击者/对峙/超能动作/角色登场/对话戏 | `references/scene-recipes.md` |
| 走位/轴线/跳切/AI投喂 | 先排走位五要素与轴线，再按情绪反应、道具特写、跳切目的和模型容量拆段 | `references/ai-dialogue-editing.md` |
| 景别重复/单元衔接 | 按信息增量选择景别递进，并用尾帧、动作、视线、道具和声音桥连接生成段 | `references/shot-information-cut.md` |
| 动作多却拖、近景过密、提拉失重、原片与试剪难比较 | 追踪局势、受力与不可逆动作，按同一时间基准核对画面和声音 | [快节奏动作短片复盘](references/fast-action-case.md) |
| 要写分镜提示词 | 套九条解剖式写法（景别+焦段+材质句+微动作+声音+台词） | `references/prompt-anatomy.md` |
| 要"电影感" | 光 + 色 + 颗粒三项一起给，缺一项就假 | `references/lighting.md` + `references/color-grading.md` |
| 人物脸总是崩 | 改成不拍脸：关键道具 + 肢体语言 + 手部特写 | `references/no-face-shots.md` |
| 想知道底层为什么这么拍 | 九条电影语法：轴线/跟焦/手持分级/后撤/静镜/景深/吞噬/甩镜/尺度 | `references/cinema-grammar.md` |
| 要从零做一条片子 | 五步流程：提示词三段 → 角色三视图 → 分镜 → 音效 → 配乐 | `references/production-workflow.md` |
| 要转场 | 按前后镜的"可连接点"选类型 | `references/transitions.md` |
| **要按音乐卡点切 / 台词太抒情 / 想知道这条赞数正不正常** | **BPM 切点算法 + 白描翻译表 + 水位坐标** | **`references/aigc-craft.md`** |
| 打戏 / 人物脸假 | 走动作与表演分支 | `references/action-and-expression.md` |
| 要复刻某导演/某片 | 调作者签名镜头，不做笼统模仿 | `references/auteur-signatures.md` |
| 出人物 / 要做角色综合设定板 | 一张图里左特写 + 右正/侧/背三视图，写死版式与一致性 | `references/character-sheet.md` |
| 要写角色外形 / 身材提示词（如想让角色丰满一点） | 用实测过的写法：版型 + 侧光，不堆英文词 | `references/character-appearance.md` |

## 二、六条创作检查

1. **一镜围绕一个主要叙事变化**。可以完整写触发、接收、动作与反应，不为“一件事”删掉必要中间态。是否拆分看实际入口、自然时长与动作复杂度，不预设模型只能生成几秒，也不只留下结果瞬间。可复制正文默认详细完整，执行[通用完整稿要求](references/ai-video-feed-master.md#默认交付详细完整稿)；可灵仍先走专用模块。
2. **关键行动要让观众读到反应或后果**。可以在同镜完成，也可以另切听者或道具；给反应留出可见时间，不强制每个动作后都新增反应镜。人物有意克制或尚不知情时，保留该设计。
3. **相邻镜头要有信息增量**。景别、角度、动作结果或认识变化至少有实际作用；同景别可以有动机地连接，不为跳变越轴或机械加切。切点与段尾—段首状态共同检查。
4. **运镜必须写"什么时候停"**。写 `运动 → 触发条件（人物停步/回头/入中景/落地）→ 收尾景别`，三样缺一模型就乱停。具体填法见 `references/shot-recipes.md`。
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

- [可灵画面设计与提示词](../kling-visual-design/SKILL.md) — **可灵任务必经入口**：先由当前可灵模块组织，再补通用规则
- `references/ai-video-feed-master.md` — **通用 AI 视频投喂入口；可灵先走专用模块**：素材槽位、首帧一致性、多图锁定、情绪弧线、三层空间、时长粒度、尾态接口、色调材质、废片归档与交付清单
- `references/director-mode.md` — **导演模式（其他镜头任务的默认入口）**：五问、三段结构、场景反查表、8 种风格选择表、固定输出格式
- `references/shot-vocabulary.md` — **20 个镜头词 + 景别/机位/焦段/构图对照**
- `references/camera-moves.md` — **9 种运镜 + 7 种情绪命名运镜 + 组镜 + 作者签名**
- `references/shot-recipes.md` — **逐镜配方**：焦段/机位/运动/停止触发/收尾景别五件套，附八个实拍镜头原样拆解
- `references/scene-recipes.md` — **场景镜头串**：目击者/对峙/超能动作/角色登场/对话戏五套整场排法
- `references/ai-dialogue-editing.md` — **AI 短剧对话调度、走位轴线、情绪切点、跳切节奏与视频模型投喂格式**
- `references/shot-information-cut.md` — **景别信息增量、五级景别递进、单元尾首接口与硬切匹配**
- `references/prompt-anatomy.md` — **提示词解剖**：九条写法 + 填空模板 + 自检五问
- `references/cinema-grammar.md` — **轴线/跟焦/手持三档/后撤/静镜/景深/视角吞噬/甩镜/过肩建尺度**
- `references/no-face-shots.md` — **不拍脸的分镜法**：围绕道具找切入点，四种可抄镜头
- `references/production-workflow.md` — **创作流程**：提示词三段、角色三视图设定卡、音效按秒写、配乐指定乐器
- `references/auteur-signatures.md` — 斯皮尔伯格反应镜头、王家卫抽帧拖影、迈克尔贝环绕、希区柯克变焦、荷兰角等作者签名
- `references/transitions.md` — 9 种转场与选择条件
- `references/aigc-craft.md` — **AIGC 工艺**：BPM 切点算法（38 切/20 秒怎么来）、白描翻译表与判定句四骨架、赞数水位坐标、单条片子的三个生死点
- `references/lighting.md` — 侧逆光/逆光/斑驳光等布光法与提示词要素
- `references/color-grading.md` — 7 种情绪调性与完整提示词模板
- `references/action-and-expression.md` — 4 类高燃打戏 + 微表情词表
- `references/character-appearance.md` — **角色外形/身材提示词（实测版）**：8 组 aicost gpt-image 实测结果、强度排序、自然/明显/夸张三档模板、booru 标签哪些才真有效
- `references/character-sheet.md` — **角色综合设定板**：一张图里左 1/3 肩部特写 + 右 2/3 正/侧/背三张全身，含可直接粘贴的提示词、3:2 参数、三处翻车点与验收清单
- `references/editing-rhythm.md` — 高峰瞬间、时间遥控器、拼图法 vs 切蛋糕法
- `references/emotion-to-shot.md` — 情绪→镜头反查表
- `references/sources.md` — 知识来源与可追溯的视频清单
- [快节奏动作短片复盘](references/fast-action-case.md) — 远近景分工、动作转场、小样受力检查、配音版与试剪对照，附审片单

## 七、边界

本技能只解决**镜头语言**——景别、机位、焦段、运镜、光、色、转场、表演、流程。

**题材逻辑不在这里。** 惊悚片怎么吓人、喜剧怎么抖包袱、科幻怎么建立世界观、悬疑怎么埋线，各是另一套创作逻辑，不能靠同一个技能包打所有题材。接到这类需求时，先用本技能把镜头写对，题材层面的结构另找对应技能，或者问用户要题材参考。

判断依据：同一个"中近景固定机位"，放在恐怖片里是压迫，放在喜剧里是等待笑点——镜头一样，逻辑不同。

## 自我进化

按 `skill-self-evolution` 记录实片中观察到的问题和待试改法。同类问题累计三条独立记录后再复核是否固化。景别与动作衔接归入 [景别信息增量](references/shot-information-cut.md)，牵引与负重归入 [动作和表演](references/action-and-expression.md)。[经验库](EVOLUTION.md)由记录脚本生成。
