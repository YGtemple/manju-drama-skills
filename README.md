# 漫剧创作技能包 manju-drama-skills

**原创技能设计：YGtemple**

面向 AI 漫剧与短剧创作的 12 个独立技能，涵盖影视创作流程、分镜转场、选题、分镜、镜头语言、表演提示词、配音与字幕、现成提示词模板库，也支持技能导航、经验复盘和公众号选题。

全部技能已通过结构校验，可直接放进支持 Agent Skills 的运行时使用。

## 技能清单

| 技能 | 中文名 | 解决什么 |
|---|---|---|
| [`manju-drama-skills`](skills/manju-drama-skills/) | 漫剧技能包 | 统一入口，查看已安装的技能，按创作环节转交任务 |
| [`film-creation-workflow`](skills/film-creation-workflow/) | 影视创作习惯 | 编剧/改编、六字段分镜、角色/场景/道具资产与生图提示词（按工序读 references） |
| [`ai-storyboard-transitions`](skills/ai-storyboard-transitions/) | AI分镜转场提示词助手 | 分镜正文格式 + 六类转场 + 补图/视频提示词/剪辑切点 |
| [`manju-prompt-library`](skills/manju-prompt-library/) | 秋秋AI提示词库 | 抖音「秋秋AI」55 篇提示词原文，8 个方向（小说/剧本/分镜/表演/美术/配乐/电商/小游戏），先看总目录再取单篇 |
| [`short-story-hitlab`](skills/short-story-hitlab/) | 小爆款实验室 | 为两分钟故事短片设计选题、标题和分段节奏 |
| [`manju-storyboard`](skills/manju-storyboard/) | 漫剧分镜撰写 | 分镜组 + 六字段工业格式，组内时长精确加总，十条连续性工艺，附校验脚本 |
| [`shot-language-director`](skills/shot-language-director/) | 镜头语言导演 | 按场景设计镜头组合、逐镜参数和备选方案 |
| [`performance-prompt-director`](skills/performance-prompt-director/) | 表演提示词导演 | 用真人导演讲戏的方法写表演提示词，解决零帧起手、情绪没过程、AI 感重 |
| [`manju-voice-director`](skills/manju-voice-director/) | 配音与字幕导演 | 把情绪转成发声参数，规范角色名字条与对白字幕 |
| [`manju-skill-navigator`](skills/manju-skill-navigator/) | 漫剧技能导航 | 100+ 技能的路由中枢，按题材/风格/环节匹配，并裁决跨技能硬约束冲突 |
| [`skill-self-evolution`](skills/skill-self-evolution/) | 技能自我进化 | 每次执行后沉淀经验，同类问题满 3 条自动固化为规则 |
| [`douyin-to-wechat-material`](skills/douyin-to-wechat-material/) | 抖音素材转公众号 | 把参考视频拆成观点/金句/展开角度/升华/钩子五件套 |

## 动作短片复盘

- [快节奏动作短片怎么改，怎么验](skills/shot-language-director/references/fast-action-case.md)讲解如何用远景交代局势、让提线有重量、对照已配音的原版与试剪。文末附可直接填写的审片单。
- [分镜连续性案例](skills/manju-storyboard/references/continuity.md#补镜与试剪案例)演示如何查时间回跳、同一对象的去向和补镜中的左右手冲突。

## 快速开始

```bash
git clone https://github.com/YGtemple/manju-drama-skills.git
cp -r manju-drama-skills/skills/* <你的 workspace>/.user_skills/
```

装好后直接说需求即可触发，例如：

- 「把这段剧本拆成分镜」→ `manju-storyboard`
- 「这段表演提示词太假了，一上来就哭」→ `performance-prompt-director`
- 「我要做非遗题材的漫剧，该用哪些技能」→ `manju-skill-navigator`
- 「复盘一下这次的问题，记下来下次别再犯」→ `skill-self-evolution`

## 三个设计要点

### 一、分镜格式是可校验的，不是排版建议

`manju-storyboard` 的每个镜头按固定顺序填写六个字段：

```
【景别】【摄法】【元信息】【画面动作】【台词】【表演设定】
```

组内各镜时长必须精确加总到组头预算——这是硬指标，能用脚本查：

```bash
python3 skills/manju-storyboard/scripts/check_storyboard.py <分镜稿.txt>
```

校验覆盖字段完整性、时长加总、口型守卫、锚点镜头、资产命名一致性。

### 二、表演提示词的关键是剂量，不是堆细节

`performance-prompt-director` 的核心命题：**愤怒是有过程的，零帧起手等于短剧**。

用导演讲戏五要素替代形容词堆砌——发生了什么 / 她是谁 / 什么样的人 / 想要什么 / 前后两场戏。并给出剂量三档判据：太少（模型不给额外肢体动作）→ 刚好 → 太多（更像 AI、丢表情细节、本质更像动画）。

加动作的唯一判据：**能说出这个动作的必要性**。

### 三、技能会自己变准

`skill-self-evolution` 给每个技能挂一个经验库，闭环是 **执行 → 记录 → 复盘 → 固化 → 下次生效**：

```bash
# 记录一次真实观察
python3 skills/skill-self-evolution/scripts/evolve.py log \
  --skill <目标技能目录> --category "<问题类别>" \
  --observed "<实际现象>" --fix "<修正写法>" --target "references/<文件>.md"

# 复盘：同一类别累计 3 条未固化 → READY
python3 skills/skill-self-evolution/scripts/evolve.py review --skill <目标技能目录>

# 固化成规则，追加进 reference 的经验沉淀区
python3 skills/skill-self-evolution/scripts/evolve.py promote \
  --skill <目标技能目录> --category "<类别>" --rule "<可执行的一句规则>"

# 跨技能全局统计
python3 skills/skill-self-evolution/scripts/evolve.py status --root <.user_skills 目录>
```

硬规则：禁止臆造经验，每条必须对应真实执行与真实观察；新增规则可自动固化，**改动既有硬规则必须先问用户**。

## 技能导航覆盖范围

`manju-skill-navigator` 的五张表：

| 文件 | 内容 |
|---|---|
| [pipeline.md](skills/manju-skill-navigator/references/pipeline.md) | 11 个制作环节的路由，含四个总控的选择 |
| [genres.md](skills/manju-skill-navigator/references/genres.md) | 10 类题材 + 打戏三档分流 + 风格速查 |
| [constraints.md](skills/manju-skill-navigator/references/constraints.md) | 环境/品牌/授权/安装状态/生成执行/交付通道六类硬约束 |
| [remote-library.md](skills/manju-skill-navigator/references/remote-library.md) | 15 个仓库 52 份技能入口的完整索引 |
| [conflicts.md](skills/manju-skill-navigator/references/conflicts.md) | 六类跨技能约束冲突与裁决顺序 |

**冲突裁决是本包最实用的部分。** 不同来源的技能硬约束互相矛盾（生成前是否停下等确认、美术资产由谁出图、字幕转场、BGM 与 TTS），同时用两个必然打架。裁决顺序：

1. 用户本轮明确指令
2. 用户长期偏好与专属硬约束
3. 平台与环境客观限制
4. **被选中的那一个总控**的内部铁律
5. 子技能与专项技能规则
6. 技能内默认值

核心原则：**一次任务只认一个总控。**

### 已裁定的硬规则：生成前一律停下等审核

冲突一（生成前是否停下等确认）已由仓库所有者裁定，**无默认例外**：

- 调用任何图片或视频生成工具**之前**，完整展示提示词与生成参数，然后**停下**，等明确审核通过才执行。
- 生成后逐条交付，**等认可再生成下一个**，不连续批量自动出片。
- 被路由技能自带的「直出」条款**一律作废**——`ai-drama-master-suite`（两个版本）、`video-master-suite`、`shortfilm-assembly-line`、`short-drama-director` 极速直出模式，其余方法论照用，直出条款剥离。
- 唯一豁免：用户在**该轮对话中明确书面豁免**，只对该轮该批次生效，不延续。

其余冲突（资产由谁出图、字幕转场、BGM 与 TTS）暂按保守默认执行，详见 [conflicts.md](skills/manju-skill-navigator/references/conflicts.md)。

## 目录结构

```
skills/<skill-name>/
├── SKILL.md              入口：frontmatter + 工作流 + 硬规则
├── agents/
│   ├── doubao.yaml       中文显示名与面板元数据
│   └── openai.yaml
├── references/           按需加载的详细规则
├── scripts/              确定性校验与工具脚本
├── evolution/log.jsonl   经验库唯一事实源（追加写）
└── EVOLUTION.md          由脚本渲染的人读视图，不手改
```

## 说明

- 参考资料：[分镜格式](skills/manju-storyboard/references/format-spec.md) · [表演实验](skills/performance-prompt-director/references/ab-test.md) · [节奏案例](skills/manju-skill-navigator/references/sources.md)
- [远程技能索引](skills/manju-skill-navigator/references/remote-library.md) 仅用于路由与边界说明，所列技能版权归原作者所有。
- `manju-prompt-library` 收录的 55 篇提示词原文来自抖音作者「秋秋AI」，版权归原作者所有，仅作个人学习与检索使用；出处链接见其 [总目录索引](skills/manju-prompt-library/references/00_总目录索引.md)。原文自带的「直出/自动执行」条款一律作废，仍按本包「生成前停下等审核」执行。
- 经验库中的记录均来自真实执行观察，不含推测。