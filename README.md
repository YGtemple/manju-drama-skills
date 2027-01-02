# 慢剧与漫剧创作技能

我在这里整理慢剧、漫剧和短剧制作中反复用到的规则，让剧本、资产、表演与镜头之间能够接上。遇到不同技能互相冲突时，我先用导航技能确定约束和执行顺序。

## 从这里开始

| 文件或目录 | 内容 |
| --- | --- |
| [skills/](skills/) | 13 项技能及其参考资料 |
| [skills/manju-skill-navigator/](skills/manju-skill-navigator/) | 技能选择、衔接与约束冲突裁决 |
| [skills/manju-storyboard/](skills/manju-storyboard/) | 分镜撰写与格式规范 |
| [skills/kling-visual-design/](skills/kling-visual-design/) | 参考片细读、情绪烘托、镜头因果、可灵提示词与审片 |
| [skills/performance-prompt-director/](skills/performance-prompt-director/) | 表演提示词与实验记录 |
| [skills/manju-prompt-library/](skills/manju-prompt-library/) | 提示词检索资料 |

## 使用方法

**视频提示词默认详细完整：**交付覆盖用户约定全部时段、可独立复制的实际正文，不以概要、局部示例或内部镜头表代替。细节应落实人物意图、信息触发与接收、关系依据、反应过程、动作空间、美术声音及段落接续；物理动作写细之后，继续检查叙事因果。可灵按[专用完整稿要求](skills/kling-visual-design/references/prompt-workflow.md#6-默认交付详细完整稿)执行，其他平台按[通用完整稿要求](skills/shot-language-director/references/ai-video-feed-master.md#默认交付详细完整稿)执行。不机械限定字数；只有用户明确要求精简或核实入口确有限制时，才另列短版或拆分版，保留完整母稿并说明取舍。

**可灵任务必经入口：**用户指定可灵／Kling 的画面设计、视频提示词、首尾帧、拼板适配或审片时，必须先进入[可灵画面设计与提示词](skills/kling-visual-design/SKILL.md)，由该模块组织任务。写可复制提示词时，按“可灵模块 → [可灵提示词组织](skills/kling-visual-design/references/prompt-workflow.md) → [通用投喂检查](skills/shot-language-director/references/ai-video-feed-master.md)及其两份必读参考”执行。只学习或只审片走模块内对应分支；其他平台仍从通用投喂入口进入。

我先把现有稿件、已经确定的角色和场景、这次想做到哪一步交给[技能导航](skills/manju-skill-navigator/SKILL.md)。下面是我拆一场戏时常用的说法：

> 剧本和角色造型已定。请只拆车站告别这场戏：先确认两个人的站位和视线，再按镜头写出动作、停顿和环境声。保留原台词，先不生成画面。

如果问题已经很明确，我会直接看[分镜格式](skills/manju-storyboard/SKILL.md)、[表演提示词](skills/performance-prompt-director/SKILL.md)或[相邻镜头的转场](skills/ai-storyboard-transitions/SKILL.md)。学习参考片怎样铺垫情绪、用道具前后呼应，或整理可灵提示词时，看[可灵画面设计与提示词](skills/kling-visual-design/SKILL.md)，其中有[三条参考片的详细拆解](skills/kling-visual-design/references/reference-studies.md)、[《追年》对照](skills/kling-visual-design/references/case-zhuinian.md)与[《龙宫闹人》八图板及输出对照](skills/kling-visual-design/references/case-yegong.md)；持续收集样本见[提示词反应对照方法](skills/kling-visual-design/references/prompt-response-study.md)；场景关系与镜头烘托见[场景与情绪调度](skills/kling-visual-design/references/scene-emotion-staging.md)，多图合一及不同参考入口的写法见[编号参考板与提示词适配](skills/kling-visual-design/references/numbered-reference-board.md)。给工具读取时保留整个目录，方便按需查找配套资料。

新增[完整原始提示词与逐段解读库](skills/kling-visual-design/references/original-prompts-index.md)：保留《追年》《龙宫闹人》《不约而同》及羊年贺岁方案四份用户提供原稿，逐段解释场景、拼板分工、动作因果、情绪变化与镜头接口；[长提示词专题](skills/kling-visual-design/references/long-prompt-design.md)说明详写的收益、必要重复和容量成本。原文、设计解释、可见输出和待验证方案分别记录；未试听的声音与未配对视频的文字稿不作执行结论。

新增[S06《不约而同》六图板与输出对照](skills/kling-visual-design/references/case-buyueertong.md)，细查情绪动作链、两处硬切接口和身份／时间状态。案例将原稿设计、可见事实与待验证改写分开记录；声音只有实际听取后才形成结论。

## 当前状态

目前收录 13 项技能。这里提供方法、规则与参考资料；具体素材生成和剪辑需要相应工具，重要创作决定逐阶段确认。

## 参考与许可

- **提示词库**：55 篇原文来自抖音作者「秋秋AI」，我按主题整理了[原文目录和出处](skills/manju-prompt-library/references/00_总目录索引.md)，用于学习与检索，原文权利归原作者。
- **技能导航与外部资料**：我把具体参考分别列在[导航来源](skills/manju-skill-navigator/references/sources.md)和[外部资料索引](skills/manju-skill-navigator/references/remote-library.md)里。

### 可灵参考研究与模型分流补充

可灵任务先读[专用入口](skills/kling-visual-design/SKILL.md)及其[提示词组织](skills/kling-visual-design/references/prompt-workflow.md)。[模型与技能作用域](skills/manju-skill-navigator/references/model-skill-routing.md)区分共享影视方法与模型专用语法、时长、槽位、材质和声音能力。动态动作可以跨段接续，换镜按信息与动作依据设计。

新增[S07《三点十六分》十五段细读](skills/kling-visual-design/references/prompt-reading-sandianshiliufen.md)、[17份来源原件及独立正文](skills/kling-visual-design/references/original-prompts/S07-sandianshiliufen/README.md)、[成片保留与偏差](skills/kling-visual-design/references/case-sandianshiliufen.md)，以及[跨案例情绪、转场与拼板职责](skills/kling-visual-design/references/cross-case-visual-methods.md)。原稿、设计解释与实际输出分开记录；《追年》关键转场已按加密检查结果修正，未逐项实现的设计不记作成功。

可复制提示词默认详细、完整、可独立使用，以信息、表演、动作因果、空间与声画接口判断是否充分，不设字数配额。每份正文之外附实际统计：`正文共 N 字（不含空白，含标点）`。
