---
name: manju-skill-navigator
display_name: "漫剧技能导航"
description: AIGC 视频创作的总导览。用户说要做一条片子、要分镜、要表演、要资产、要复刻别人的片、要口播或宣传片时，先读本技能，由它判定产线与入口、给出有序技能链和每步交接物、标出必须停下来等审核的门，并按题材与形态匹配合适的引擎。覆盖本机自建技能、平台内置技能，以及 GitHub 上 18 个漫剧相关仓库的 52 个技能；本地没有的技能按脚本从 GitHub 现取。也用于裁决跨技能规则冲突、判断某条链在当前环境能不能跑通、新建技能后更新技能地图。
---

# 漫剧技能导航

**原创技能设计：YGtemple**

你接住一句话，我做三件事：**判产线 → 给链 → 标门**。

不做的事：不替你选题材，不替你写内容，不假装某个技能可用。

---

只学习参考片或补一个环节时，直接走对应研究／单点入口，无需选择完整产线。参考片情绪烘托、场景调度、编号或无编号拼板适配、道具回收、镜头衔接和可灵提示词见[可灵画面设计与提示词](../kling-visual-design/SKILL.md)。成组提供提示词、参考板和输出时，按[提示词反应对照方法](../kling-visual-design/references/prompt-response-study.md)登记样本，逐项比较要求与实际结果。

## 一、开工三问（30 秒内问完自己）

1. **形态**是什么？真人写实 / 漫剧 / 玄幻 / 打戏 / 纯代码 / 口播宣传片 —— 决定用哪套镜头语言。
2. **入口**在哪？一句话 / 有小说 / 有剧本 / 有分镜 / 有资产图 / 有素材视频 / 只补一环 —— 决定从第几环切入，**不要一律从头走**。
3. 需要完整制作时，**总控**用谁？七条产线只能选一条，选完写下 `产线 = L?，总控 = ?，形态 = ?，入口 = ?`。写不下来就是还没定。

然后读 [路由表](references/router.md)，它按「用户想做什么」给了 15 条完整链。

---

## 二、七条产线（选错这里全错）

| 产线 | 适合 | 总控 |
|---|---|---|
| L1 老李工业化 | ≥3 分钟、多集、要复用、要机检 | `short-drama-director` |
| L2 扬子分阶段 | 想一步一确认、要影视质感 | `ai-film-router` |
| L3 通用全能 | 不确定类型、商业视频、杂活 | `video-master-suite` |
| L4 即梦工作室 | 用户点名「即梦」 | `jimeng-studio` + `jimeng-short-drama-director` |
| L5 红色流水线 | 主旋律、革命历史 | `shortfilm-assembly-line` |
| L6 逐梦剪辑 | 已有口播/产品页面 | `zm` |
| L7 纯代码 | 数据动画、字卡 | `pure-code-animation` |

每个总控的锁、阶段、子引擎分工见 [总控对比](references/suites.md)。**一次任务只认一个总控**，混用必打架。

---

## 三、自建质量层（12 个，都已装在本机；带 ★ 的两个优先读）

**包入口**：`/manju-drama-skills`（中文名「漫剧技能包」）只做分发与成员清单，不含规则；想不起调用名时用它。

| 中文名 | 英文目录名 | 干什么 | 插在哪 |
|---|---|---|---|
| **影视创作习惯 ★优先读** | `film-creation-workflow` | 编剧/改编、六字段分镜、角色/场景/道具资产与生图提示词（按工序读对应 references） | 编剧、分镜、资产三环最先 |
| **AI分镜转场提示词助手 ★优先读** | `ai-storyboard-transitions` | 六字段分镜正文 + 六类转场（形状/构图/颜色/遮挡含黑场、动作/视线/甩镜/声音）+ 补图/视频提示词/剪辑切点 | 分镜与前后镜衔接最先 |
| 漫剧技能导航 | `manju-skill-navigator` | 选产线与技能链 | 最前 |
| 漫剧分镜 | `manju-storyboard` | 六字段分镜 + 十条连续性 + 机检脚本 | 剧本后、生成前 |
| 镜头语言导演 | `shot-language-director` | 镜头串、风格搭配、逐镜参数、走位轴线、景别衔接、长单元投喂；可复制视频提示词先读 `references/ai-video-feed-master.md` | 分镜时、写 AI 视频投喂稿时、觉得画面平淡时 |
| 可灵画面设计与提示词 | `kling-visual-design` | 参考片细读、场景与情绪调度、拼板与入口适配、提示词／参考图／输出逐项对照、动作因果、首尾状态与审片 | 参考研究、画面设计、拼板适配、可灵投喂与复盘 |
| 表演提示词导演 | `performance-prompt-director` | 情绪过程、剂量、动作必要性 | 填【表演设定】时 |
| 配音与字幕导演 | `manju-voice-director` | 情绪→发声参数、声线分配、字幕四条硬规范 | 配音与字幕环节 |
| 小爆款实验室 | `short-story-hitlab` | 选题、标题六式、150 秒结构、系列化 | 还没想好拍什么时 |
| 抖音素材转公众号 | `douyin-to-wechat-material` | 把参考片拆成观点/金句/角度/升华/钩子 | 选题与参考研究 |
| 秋秋AI提示词库 | `manju-prompt-library` | 55 篇原文提示词模板，8 个方向（小说/剧本/分镜运镜/表演/美术/配乐/电商/小游戏）；先读其 `references/00_总目录索引.md` 再取单篇 | 缺现成模板、要某位作者的原始提示词写法时；只当素材，格式/门控/直出条款按本包硬规则 |
| 技能自我进化 | `skill-self-evolution` | 经验沉淀、规则升级 | 每次执行后 |

装上位置：`%LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\`。

**分工**：自建技能产出「可直接投喂的文本」，平台技能负责变成画面。跳过质量层直接生成，是废片率最高的做法。

---

## 四、给链的格式（不许只报一个技能名）

每一步给四样：**技能名 → 干什么 → 交给下一步什么 → 这里要不要停**。

```
1. sd-recon-engine  → 扒对标情报卡十三项  → 交：情报卡（每条带证据来源）  → 不停
2. sd-script-engine → 六阶段编剧          → 交：剧本（台词可念）        → 停：确认人设与结局
3. sd-asset-engine  → 三清单 + 接线单     → 交：资产清单 + 形态声明     → 停：等用户出图回传
```

用户没问全流程，只给当前步与下一步。

---

## 五、文件索引（按需读，不要一次全读）

| 文件 | 什么时候读 |
|---|---|
| [router.md](references/router.md) | 每次开工必读，15 条意图链 |
| [suites.md](references/suites.md) | 选总控、要看锁与门控细节时 |
| [catalog.md](references/catalog.md) | 要查某个技能到底干什么、边界在哪 |
| [constraints.md](references/constraints.md) | 环境、品牌触发词、生成前停下、缺件处理 |
| [conflicts.md](references/conflicts.md) | 两个技能的规则打架时 |
| [remote-library.md](references/remote-library.md) | 要拉远程技能、查仓库与版本差异 |
| [genres.md](references/genres.md) | 查题材的关键工艺点 |
| [sources.md](references/sources.md) | 想知道某条规则从哪来的 |

---

## 六、硬规则

- **剧本/分镜/资产/转场：这两个优先读。** 写剧本或改编先读 `film-creation-workflow/references/screenwriting.md`；拆分镜先读 `film-creation-workflow/references/storyboard.md` + `ai-storyboard-transitions`；写转场或前后镜衔接先读 `ai-storyboard-transitions`；提取资产或生图提示词先读 `film-creation-workflow/references/assets.md`。读完再进其他自建/远程技能；发生冲突默认以这两个为准，用户点名其他工作流（即梦/老李/扬子/山音等）时按点名。
- **生成前必须停下。** 出图或出视频前完整展示提示词与参数，停下等用户明确通过；生成后逐条交付、等认可再出下一个。任何技能自带的「直出 / 不看中间过程 / 只看成片」条款一律作废，只保留其余方法论。唯一豁免是用户在该轮明确书面豁免。
- **本地没有就读 GitHub。** 先探 `.user_skills`，没有就跑 `py -3 scripts/fetch_remote_skill.py --name <技能>`；套装用 `--repo <仓库> --all`。取不到如实说，不凭记忆复述规则。
- **不谎报可用性。** 未安装、环境不支持、连接器未授权，明说缺什么，不给跑不通的链。`doubao-creative-drama` 不存在，不要推荐。
- **品牌触发词优先。** 用户没提「即梦/Dreamina」不走即梦系。
- **本机命令是 `py -3`，不是 `python3`。** `gh` 未安装，GitHub 操作用 Python 直打 API 或 git 全路径。
- **同名技能必须指明版本。** 六组同名技能铁律不同，见 [冲突七](references/conflicts.md)。
- **题材工艺点前置。** 灵异要锁「谁能看见谁」，玄幻要锁力量体系，红色题材要先考据——写分镜前定，否则返工。
- **冲突按序裁决。** 用户本轮指令 > 用户专属硬约束 > 环境限制 > 选定总控 > 子技能 > 默认值。未覆盖的新冲突停下问，不自行选边。

---

## 七、自我进化

每次路由后按 `skill-self-evolution` 记一条：用户实际选了哪条链、否掉了哪个技能、哪个环节卡住。

- 同类反馈累计 3 条 → 把新判据固化进 `router.md` / `genres.md` / `constraints.md`，并在本文件末尾追加一行变更记录。
- 用户明确否掉某个技能组合 → 直接进 `conflicts.md` 的「禁止组合」。
- 新增自建技能 → 更新第三节表格 + `catalog.md` 第七组。

**变更记录**

- 2027-01-01：补充《追年》的视频、编号板与提示词对照研究，接入场景情绪、单张拼板与不同参考入口的适配方法；成片采样与未验证方案分开登记。

- 2027-01-01：新增 `kling-visual-design`，沉淀三条参考片与既有项目的情绪设计、镜头因果和可灵提示词；加入只研究不制作的入口。版本、观察与待验证方案分别记录。

- 2026-12-26：新增 `manju-prompt-library`（秋秋AI 55 篇提示词库），列为自建质量层成员；只当模板素材，格式/门控按本包硬规则，原文自带直出条款作废；来源与版权声明见其 SKILL.md。
- 2026-12-18：新装 `film-creation-workflow`、`ai-storyboard-transitions`，列为自建质量层★优先读；剧本/分镜/资产/转场四类先读这两个再进别的技能。
- 2026-12-09：按 52 份 SKILL.md 正文重写。新增 `catalog.md`（全量档案）、`suites.md`（六总控深读）、`sources.md`（素材谱系）；`router.md` 从「环节表」改为 15 条意图链；补 6 组同名技能版本差异。
