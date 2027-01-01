---
name: manju-drama-skills
display_name: "漫剧技能包"
description: 漫剧技能包的统一入口。输入 /manju-drama-skills 即可调起这套技能，或不知道本机装了哪几个漫剧技能、想确认安装位置、想用一句话直接开工时使用。它本身不做创作，只负责介绍成员、把任务转给漫剧技能导航（manju-skill-navigator）开始流程。真正的规则、产线与门控都在导航和各专项技能里。给了主题或素材时按 12 个环节指出该读哪个技能，剧本、美术资产、分镜、表演、生图、生视频、配音与字幕各归其位，每进入一环先读该环节的 SKILL.md 再产出。链上要用到的技能如果本机没装，先探再当场从 GitHub 仓库取回，取不到才说缺什么，不跳过、不凭记忆代替。
---

# 漫剧技能包

**原创技能设计：YGtemple**

这是**包入口**，不是第 N 个能力。它只做四件事：告诉你包里有什么、按环节指出该读哪个技能、确认装在哪、缺了怎么取。

## 优先读：个人创作习惯 + 分镜转场

**写剧本/改编、拆分镜、提取资产或写生图提示词、写任何转场之前，先读这两个，再读别的技能：**

1. `film-creation-workflow` — 按当前工序读 `references/screenwriting.md`（编剧）、`references/storyboard.md`（六字段分镜）、`references/assets.md`（资产档案与生图提示词）。
2. `ai-storyboard-transitions` — 六字段分镜正文格式 + 六类转场（相似形状/构图/颜色/遮挡含黑场、动作/视线/甩镜/声音）+ 补图/视频提示词/剪辑切点。

**冲突裁决**：这两个与本包其他成员或远程技能冲突时，默认以这两个为准；只有用户明确点名别的流程（即梦、老李、扬子、山音等）或本轮明确说不用时才让位。

## 包里有什么

| 中文名 | 调用名 | 干什么 |
|---|---|---|
| **影视创作习惯（★优先读）** | `film-creation-workflow` | **个人影视创作流程**：编剧/改编（screenwriting.md）、六字段分镜（storyboard.md）、角色/场景/道具资产与生图提示词（assets.md），支持三项串联 |
| **AI分镜转场提示词助手（★优先读）** | `ai-storyboard-transitions` | **六字段分镜正文 + 六类转场**（相似形状/构图/颜色/遮挡含黑场、动作/视线/甩镜/声音）+ 补图与视频提示词 + 剪辑切点 + 平台适配与失败修正 |
| 漫剧技能导航 | `manju-skill-navigator` | 总导览：判产线 → 给技能链 → 标停点。**绝大多数任务从这里进** |
| 漫剧分镜 | `manju-storyboard` | 六字段分镜 + 十条连续性 + `check_storyboard.py` 机检 |
| 镜头语言导演 | `shot-language-director` | **导演模式 + AI 视频投喂入口**：镜头串、逐镜参数、走位轴线、情绪反应、景别衔接、长单元时长、参考图绑定与尾帧承接；剧情类可复制提示词先读 `references/ai-video-feed-master.md`；角色外形/身材有实测写法 |
| [可灵画面设计与提示词](../kling-visual-design/SKILL.md) | `kling-visual-design` | 参考片细读、场景与情绪调度、拼板与入口适配、完整原稿归档与逐段解读、长稿收益及成本、提示词＋参考图＋输出对照、动作因果与审片；只学习时止于研究 |
| 表演提示词导演 | `performance-prompt-director` | 情绪过程、剂量滑杆、动作必要性 |
| 配音与字幕导演 | `manju-voice-director` | 情绪→发声参数、声线三参数、角色出场名字条、字幕四条硬规范 |
| 小爆款实验室 | `short-story-hitlab` | **2 分钟走心故事**：八大赛道选题、标题六式、150 秒五段式、系列化；6 份文件 + 78 条真实样本库 + `hit_check.py` 自检 |
| 抖音素材转公众号 | `douyin-to-wechat-material` | 参考片拆成观点/金句/角度/升华/钩子 |
| 秋秋AI提示词库 | `manju-prompt-library` | **55 篇现成提示词模板**，分 8 个方向（小说/剧本/分镜/表演/美术/配乐/电商/小游戏）；先读其总目录，再只开命中的那篇；原文自带直出条款作废 |
| 技能自我进化 | `skill-self-evolution` | 每次执行后沉淀规则，越用越准 |

安装位置（两处都装，内容一致）：

- `%USERPROFILE%\Doubao\skills\`（常用，直接打开就能看到）
- `%LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\`

GitHub 同名仓库：`YGtemple/manju-drama-skills`（`skills/<名字>/` 下逐目录对应）

## 怎么用：先看手上有什么，再进对应环节

| 你手上有什么 | 从哪一环进 |
|---|---|
| 只有一句话、一个主题 | 1 故事与剧本 |
| 有小说、长文、别人的故事 | 1 故事与剧本（改编、分集） |
| 不知道拍什么、标题没人点、2 分钟讲不完 | 0 选题与标题（`short-story-hitlab`） |
| 有剧本、有台词 | 3 分镜 |
| 有分镜稿 | 4 表演 → 5 生图 → 6 生视频 |
| 配音太假、角色声音分不出、字幕怎么放、角色出场要不要加名字条 | 7 声音与字幕 |
| 有参考视频，想学情绪烘托、道具设计、镜头衔接 | 0 参考研究 → `kling-visual-design`；只交学习拆解 |
| 成组提供原提示词、拼板和生成视频，想学习具体写法的反应 | `kling-visual-design/references/prompt-response-study.md`；登记样本并逐项比较计划与输出 |
| 要收录原始提示词、详细解读为什么这样写或为什么写长 | [完整原稿与解读索引](../kling-visual-design/references/original-prompts-index.md) + [长提示词设计](../kling-visual-design/references/long-prompt-design.md)；交原稿、解读和成片证据入口 |
| 要写可灵提示词、首尾帧或审看可灵成片 | `kling-visual-design` 按需联用镜头与表演模块 |
| 要写转场、前后镜怎么接 | 3 分镜里的转场方案（`ai-storyboard-transitions`） |
| 要按我自己的影视创作习惯做编剧、分镜、资产 | 1→2→3 环，ilm-creation-workflow（点哪个工序读哪份 references） |
| 有一堆素材要剪成片 | 8 剪辑合成 |

## 0–11 共 12 个环节，每环对应哪个技能

**硬规则：每进入一环，先 Read 那一环技能的 SKILL.md，读完再产出。远程技能先 `--probe` 探、本地没有再 `--name … --all` 取回（做法见后面「用到的技能本地没有」一节）。没读就写，等于编。**

| 环 | 主技能 | 交付什么 | 备选 / 远程 |
|---|---|---|---|
| 0 参考研究与选题 | 学参考片用 `kling-visual-design`；做选题用 `short-story-hitlab` | 参考研究交带时段的证据、设计机制与迁移条件；选题交赛道 + 标题 + 150 秒五段分配 | `douyin-to-wechat-material`（五件套）、`[远] sd-recon-engine`（对标情报卡）、`[远] rea-video`（逐镜工艺判定） |
| 1 故事与剧本 | **先读 `film-creation-workflow/references/screenwriting.md`**；点名即梦 `jimeng-drama`；纯文本直接写 | 分集大纲 + 逐集剧本（`△` 动作 + 中英双行台词） | `[远] sd-script-engine`（改编分集）、`[远] chinese-script-studio`（单阶段精修）、`[远] blockbuster-script-director`（爽点诊断） |
| 2 角色与场景资产（美术） | **先读 `film-creation-workflow/references/assets.md`**；出人物设定读 `shot-language-director/references/character-sheet.md`；出图 `doubao-creative-design` + `seedream-55` | 带造型后缀的资产名清单 + 角色综合设定板（一张图：肩部特写 + 正/侧/背全身）/场景卡/道具图 | `[远] sd-asset-engine`（资产三清单）、`[远] script-asset-master`（三位一体提示词）、`[远] film-lira-assets` |
| 3 分镜 | **先读 `film-creation-workflow/references/storyboard.md` + `ai-storyboard-transitions`**；再用 `manju-storyboard`（格式/机检） | 分镜组 + 组头三块 + 每镜六字段，时长精确加总；转场给图片用途、视频提示词与剪辑切点 | `shot-language-director/references/ai-video-feed-master.md`（要转成可投喂视频段时必读）、`shot-language-director`（镜头/走位/景别）、`kling-visual-design`（情绪铺垫、动作因果与首尾状态）、`[远] drama-storyboard-director`、`[远] sd-storyboard-engine` |
| 4 表演提示词 | `performance-prompt-director` | 【表演设定】【画面动作】+ 情绪曲线 + 剂量滑杆 | `[远] film-acting`、`[远] ai-drama-prompt-library`（微表情词条） |
| 5 生图 | `doubao-creative-design` | 主体+造型+动作+景别机位+光影+风格+负面 | `seedream-55`、点名即梦 `dreamina-canvas-cli` |
| 6 生视频 | `doubao-creative-video`；可灵设计与提示词读 `kling-visual-design`；剧情短剧投喂稿加读 `shot-language-director/references/ai-video-feed-master.md` | 按生成模型容量组织的连续提示词包（素材槽位+情绪弧线+空间调度+动作台词+同期声+尾态+约束） | `seedance-25`、`image_to_video`、HappyWan/Wan 长单元、`[远] sd-feed-engine`（分镜转投喂包） |
| 7 声音与字幕 | `manju-voice-director` | 情绪→发声参数的台词稿 + 声线分配 + 字幕规范清单 | `text_to_audio_plus` / `dreamina-canvas-cli`（出音）、`doubao-music-skill-moa`（BGM）、`byted-mediakit-shared`（人声分离）、`[远] sd-qc-engine` 声音设计层 |
| 8 剪辑合成 | `jianying-create`（**必须本地电脑**） | 多轨工程 + 字幕 + 成片 | 点名即梦走 `jimeng-drama` 的 post、`[远] jianying-editor` |
| 9 素材后处理 | `byted-mediakit-video` | 去字幕/抠像/超清后的干净素材 | `byted-mediakit-image`（去背景、瘦身、打码） |
| 10 物料与发布 | `doubao-creative-design`、`douyin-to-wechat-material` | 封面海报、公众号素材包 | `lark-doc`、`word`、`pdf`、`sheet`、`ppt`、`html` |
| 11 复盘沉淀 | `skill-self-evolution` | 问题记录 → 同类满 3 条固化成规则 | `[远] ai-story-vault`（外部爆款情报） |

`[远]` = 本机没装、在 GitHub `YGtemple` 下，按后面「用到的技能本地没有」三步取回再读。12 个环节不是必须全走，从用户当前所在环节切入。

**要现成提示词模板**（写剧本、打戏分镜、活人感表演、微表情、配乐 BGM、短剧封面、带货视频等缺一份可套用的长提示词）→ `manju-prompt-library`：先读它的 `references/00_总目录索引.md`，再只开命中的那一篇。它只出模板，格式与门控仍按本表优先读的技能和三条规矩走。

**想看每环「什么时候该进、交付的结构长什么样、用它省了什么、不用会怎样」**：读 [环节详解](references/stage-map.md)。12 环逐条写，每环都给了可对照验收的结构——分镜六字段、表演情绪曲线、生图七要素、生视频逐镜包都在里面，也包括提示词该怎么组织。

**要看每环的细分条件**（这场戏该用什么机位、打戏归哪个引擎、竖屏还是横屏的颗粒度）：读 `manju-skill-navigator` 的 `references/pipeline.md`，那里是完整判定表。**本文件只做索引，不复制判定逻辑。**

**要看全量地图**：`manju-skill-navigator` 里有 52 份技能入口的档案，含 GitHub 上 18 个仓库的技能。

## 三条不变的规矩

1. **生成前停下**：出图或出视频前完整展示提示词与参数，等你明确通过再执行；生成后逐条交付。
2. **本地没有就自己去取**：见下一节，探 → 取 → 读，不许跳过、不许凭记忆代替。
3. **一次只用一个总控**：老李、扬子、video-master-suite、即梦、红色流水线、逐梦剪辑，选一条走到底。

## 用到的技能本地没有，就自己去取

**硬规则：这条链要用哪个技能，先确认它在本机装好了；没有就当场从 GitHub 取回，取不到才告诉用户缺什么。绝不跳过，也绝不把凭记忆里的规则当成读过的规则。**

三步，顺序不能换：

```powershell
# $NB = 本地B 技能根（agent 真正加载的那处）
$NB = "$env:LOCALAPPDATA\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills"

# 1 探：返回「本地已有：…」就直接读；返回「本地没有」进第 2 步
py -3 "$NB\manju-skill-navigator\scripts\fetch_remote_skill.py" --probe shot-language-director

# 2 取：--all 连 references 一起拿，缺了 references 的导演技能等于废的
py -3 "$NB\manju-skill-navigator\scripts\fetch_remote_skill.py" --name shot-language-director --dest "$NB\shot-language-director" --all

# 3 读：取回后重新 Read 那个 SKILL.md 再动手
```

- 本包 13 个成员在索引里已登记，第一顺位仓库就是 `YGtemple/manju-drama-skills`，不用手写 `--repo`。
- 索引外的技能（老李套装、扬子影视、video-skills-collection 等）用 `--list` 查名字，套装建议整仓库 clone。
- `Doubao\skills` 里有、`.user_skills` 里没有，对 agent 依然等于没有——照样走上面三步。
- 网络不通或索引里确实没有，就直说「X 本机没有，也没取到」，然后停下来问，不要用别的东西凑。

## 改完技能，三处都要落

**规则：每次改动任何一个成员技能，两个本地目录和 GitHub 仓库必须同时是最新的，只落一边不算完成。**

三处分别是：

- **本地A（常用，可直接打开看）**：`%USERPROFILE%\Doubao\skills\<技能名>\`
- **本地B（agent 工作目录）**：`%LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\<技能名>\`
- **仓库**：`YGtemple/manju-drama-skills` → `skills/<技能名>/`

脚本默认一次写满 A、B 两处，不需要手动抄。

仓库根目录带同步脚本，不要手抄：

```powershell
# 改完技能之后：本地A -> 仓库，提交推送，再自动回灌本地B
.\scripts\sync-skills.ps1 -Skill shot-language-director -FromLocal -Push

# 一次同步全部
.\scripts\sync-skills.ps1 -FromLocal -Push

# 换机 / 本地被清空：仓库 -> 两个本地
.\scripts\sync-skills.ps1

# 只体检，不写入
.\scripts\sync-skills.ps1 -Check
```

脚本按**去掉行尾 \r 之后的 MD5** 比对，所以 CRLF/LF 差异不会被误报成改动。`-Check` 输出「三端一致」才算完成。

## 边界

- 本文件**不含任何创作规则**，不要在这里找分镜格式或表演方法——去对应技能。
- 不复制导航的判断逻辑，避免两处规则打架。导航改了，这里只维护成员表。
