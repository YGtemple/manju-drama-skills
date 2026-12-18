# 环节路由

漫剧/短剧完整生产链共 11 环。按用户当前所处环节切入，不必从头走。每环给出：主技能、备选、交接物。

**两类技能来源**：本机（`.skills` / `.user_skills`，可直接调用）与远程（GitHub YGtemple，需先拉取）。表中远程技能标 `[远]`，完整说明见 [远程技能库索引](remote-library.md)。

**先定一个总控**，再按环节挑专项。四个总控互斥，混用会打架：

| 总控 | 适合 | 门控节奏 |
|---|---|---|
| `[远] short-drama-director` | 漫剧工业化全链路、打戏、投喂稿 | 五道前置锁 + I 画风锁，必须让用户勾 |
| `[远] ai-film-router` | 单阶段精修、从已有素材续接 | 严格单阶段，不越界 |
| `[远] video-master-suite` | 通用视频、跨类型路由 | 九步阶段门控，每步等确认 |
| 本机 `manju-skill-navigator` | 只要判断用哪个技能，不要总控接管 | 给方案后由用户选 |

生成前另读 `[远] video-generation-preferences`（规范底座）。冲突裁决见 [约束冲突](conflicts.md)。

## 目录

- [0 参考研究与选题](#0-参考研究与选题)
- [1 故事与剧本](#1-故事与剧本)
- [2 角色与场景资产](#2-角色与场景资产)
- [3 分镜](#3-分镜)
- [4 表演提示词](#4-表演提示词)
- [5 生图](#5-生图)
- [6 生视频](#6-生视频)
- [7 声音](#7-声音)
- [8 剪辑合成](#8-剪辑合成)
- [9 素材后处理](#9-素材后处理)
- [10 物料与发布](#10-物料与发布)
- [11 复盘沉淀](#11-复盘沉淀)

## 0 参考研究与选题

| 输入 | 技能 | 交接物 |
|---|---|---|
| 抖音参考链接/口令 | `douyin-to-wechat-material` | 五件套素材包（观点/金句/角度/升华/钩子） |
| 找同类爆款、看账号内容 | `douyin-content-skill`、`video_search` | 候选参考清单 |
| 查作品成绩、行业数据 | `general_search` | 带来源的事实清单 |
| 对标某部爆款、题材市场调研 | `[远] sd-recon-engine` | 《对标情报卡》十三项，含可迁移/不可迁移点 |
| 爆款故事研究、创作者数据库 | `[远] ai-story-vault` | 联网数据驱动的爆款拆解与案例库 |
| 参考视频怎么做的、是不是 AI、怎么复刻 | `[远] rea-video` | 逐镜头工艺判定 + 后期叠加层 + 复刻方案 |
| 只要把视频还原成剧本 | `[远] video-script-reverse` | 音频优先的剧本骨架（省算力） |

要点：教学类参考视频必须抽帧读画面表格，ASR 往往只有标题。
`rea-video` 与 `video-script-reverse` 分工：前者要完整工艺判定与复刻方案，后者只要剧本骨架。

## 1 故事与剧本

| 条件 | 技能 |
|---|---|
| **★个人编剧习惯（优先读）** | `film-creation-workflow` → `references/screenwriting.md` | 先讨论风格/走向，确认后写正文；沿用项目命名与交付模板 |
| 用户点名即梦 | `jimeng-drama`（story/setting、outline、逐集剧本，含项目目录规范） |
| 未点名品牌，只要文本 | 直接写，无需专用技能；交付走 `lark-doc` 或 `word` |
| 已有小说要改编 | 先读全文（`web_fetch` 分页读完 / 附件解析），再拆分集 |
| 小说改编、分集、开发圣经、圆桌审核 | `[远] sd-script-engine`（六阶段编剧链 + 五席圆桌） |
| 已有剧本要诊断升级、强化爽点悬念 | `[远] blockbuster-script-director`（诊断→方案→确认→改写→自检） |
| 外部剧本只有台词、缺神态动作 | `[远] sd-script-engine` 外来剧本润色层（只补不动，回签确认） |
| 台词太机械、称呼不自然 | `[远] sd-script-engine` 台词拟人化引擎（称呼系统 + 撒碎屑四法） |
| 中文剧本单阶段精修 | `[远] chinese-script-studio` |
| 90 秒强冲突短剧剧本 | `[远] jimeng-studio`（强冲突/反转/爽点/悬念） |
| 红色题材、解放历史短片 | `[远] shortfilm-assembly-line`（考据→剧本→资产→视频→剪辑全自动） |
| 逐阶段做梗概/人物/世界观/分场/剧本 | `[远] ai-film-router` → `film-synopsis`(01) / `film-characters`(02) / `film-worldbuilding`(03) / `film-treatment`(04) / `film-screenplay`(05) |

交接物：分集大纲 + 逐集剧本（含 `△` 动作提示与双行台词）。

注意：`doubao-creative-drama` 在 `doubao-creative-video` 的说明中被引用为剧情类入口，但**当前环境未安装该目录**，不要作为可用技能推荐。剧情类需求走 `jimeng-drama`（点名即梦时）、远程剧本技能，或自建技能 + `doubao-creative-video`。

## 2 角色与场景资产

| 条件 | 技能 | 要点 |
|---|---|---|
| **★个人资产档案与生图提示词（优先读）** | `film-creation-workflow` → `references/assets.md` | 外观档案、逐条可复制提示词；出图前停下等确认 |
| **★角色综合设定板（出人物时）** | `shot-language-director/references/character-sheet.md` | 一张图：左特写 + 右正/侧/背三视图，3:2 |
| 点名即梦 | `jimeng-drama` | 一个造型一张角色卡，卡上直接生成图；节点 key `cast/<名>.<造型>` |
| 通用图片生成 | `doubao-creative-design` | 角色卡、场景卡、道具图；透明底走专用去背景工具 |
| 指定图片模型 5.5 | `seedream-55` | 固定 `seedream_5.5` |
| 已有图要去背景/瘦身/打码 | `byted-mediakit-image` | 抠图必须用专用工具，`image_edit` 不能抠图 |
| 场景+角色+道具三位一体提示词包 | `[远] script-asset-master`（外层版） | A 空镜七层 400-600 字 / B 三视图+正脸特写 / C 道具静物卡 |
| 漫剧资产三清单 + 素材接线单 | `[远] sd-asset-engine` | M0 档案复述 / M1 提示词+图号（默认）/ M2 出图锁定；本包不持有图 |
| 只要阶段资产简报与生图提示词 | `[远] film-lira-assets`(06) | 从定稿剧本或用户素材产出 |
| 角色四宫格锚定、跨龄一致性、废片归档 | `[远] ai-drama-asset-prompts`（案例库，非技能） | 一手工程实录，作方法论参考 |

交接物：带造型后缀的资产名清单（如 `ADRIAN-西服1`、`LILY-白色旧裙`）+ 对应参考图。

**资产命名是分镜一致性的前提**，命名规则见 `manju-storyboard`。

**默认只出提示词，不替用户出定稿资产**（见冲突二）。角色板式四格/八格、场景站位 C+/C++ 须与前置锁同批二选一，严禁同一角色出两份。

## 3 分镜

**★先读**：`film-creation-workflow/references/storyboard.md`（个人六字段写法）、`ai-storyboard-transitions`（转场与前后镜衔接）。主技能：`manju-storyboard`（自建，格式与机检）。

流程：切情绪段落 → 定每组时长预算 → 写组头三块 → 逐镜六字段 → 连续性处理 → 跑 `check_storyboard.py` 校验。

交接物：纯文本分镜稿，每镜含【景别】【摄法】【元信息】【画面动作】【台词】【表演设定】。

点名即梦时，`jimeng-drama` 的 `shots/E01.md` 分段表与本格式可并存：用自建格式写内容，按即梦的项目目录落盘。

**按产品形态选颗粒度，同一部片只用一套**：

| 形态 | 技能 | 颗粒度 |
|---|---|---|
| 剧情连续剧、跨组连续性优先 | 本机 `manju-storyboard` | 分镜组 + 六字段，组内时长精确加总 |
| 竖屏短剧、爽点加密 | `[远] drama-storyboard-director`（独立仓库版） | 15 秒一段，每镜 ≤6 秒 |
| 横屏高密度叙事 | `[远] drama-storyboard-director`（合集版） | 16:9，每 1-3 秒一个信息点 |
| 小说转长视频、多单元拼接 | `[远] seedance-novel-storyboard` | 15 秒叙事单元，单镜 ≥2 秒 |
| 漫剧文戏 + 故事板图 | `[远] sd-storyboard-engine` | 动作相位七态拆格，出口帧=下段入口帧 |
| 单集完整短剧 | `[远] ai-drama-master-suite` | 90 秒 / 5 分钟双时长，四幕卡点 |

**分镜辅助与专项**：

| 需求 | 技能 |
|---|---|
| 这场戏该用什么机位、构图雷区 | `[远] sd-decision-engine`（情境映射 E01~E15 + 情绪锚点表） |
| 通用打戏、群战军阵 | `[远] sd-combat-engine`（八步写作脑 + 八类句母版） |
| 玄幻仙侠斗法、法相大招 | `[远] sd-xuanhuan-engine`（2~3 秒细切，一镜一动一反馈） |
| 真人写实格斗、警匪追逐、1v2 | `[远] sd-real-engine`（11 环动力链 + 真实招式库） |
| 已有资产要设计动作/对峙因果链 | `[远] script-to-shot-engine`（含谈判审问摊牌等文戏对峙） |
| 场景拆成确认过的生成镜头 | `[远] film-cinedance`(08)（Seedance 2.5/2.0、MiniMax H3） |

## 4 表演提示词

主技能：`performance-prompt-director`（自建）。

触发信号：用户说「表情假」「一上来就哭」「像动画」「眼神没戏」「提示词写多了反而更差」。

交接物：填好的【表演设定】【画面动作】+ 情绪曲线说明。

这一步**必须在生成之前**做完。生成后再改表演，等于重跑整组镜头。

| 补充需求 | 技能 |
|---|---|
| 只写表演块、不碰其他字段 | `[远] film-acting`(07) |
| 微表情、身体语言、多人站位词条 | `[远] ai-drama-prompt-library` |
| 导演镜头设计、武打编排等专项增强 | `[远] film-expert-bridge`（用户选定后才加载） |

## 5 生图

| 需求 | 技能 |
|---|---|
| 分镜图、关键帧、海报、封面 | `doubao-creative-design` |
| 点名即梦画布 | `dreamina-canvas-cli` |
| 指定 Seedream 5.5 | `seedream-55` |
| 10 个以上可数对象 | `doubao-creative-design` 的 grounding 逐对象定位规则 |
| 全流程影视提示词库（三视图/服装/场景九宫格/道具/法相） | `[远] ai-drama-prompt-library` |
| 宋式田园、中式诗意巨物（MJ V8 图片向） | `[远] video-prompt-master` 模块 B / C |

**出图前必须停下等审核**（用户裁定）：完整展示提示词与参数 → 停下 → 用户通过才生成 → 逐张交付等认可再出下一张。渠道另问：用 Seedream 5.5 还是用户中转站，不自行决定。

## 6 生视频

| 需求 | 技能 | 默认/限制 |
|---|---|---|
| 通用视频、广告、口播、宣传片 | `doubao-creative-video` | 默认 `seedance_2.0_fast`，4–15 秒 |
| 指定 Seedance 2.5 | `seedance-25` → 再路由 `doubao-creative-video` | 5–30 秒 |
| 点名即梦 | `dreamina-canvas-cli` / `jimeng-drama` | 会员默认 Seedance 2.5 / 720P |
| 图生视频 | `image_to_video` | 用户给的原图必须原样传入，不得裁剪重绘 |
| 参考已有视频/音频 | `media_to_video` | 逐模态说明取用范围 |
| 改一条已有视频的画面内容 | `video_edit` | 同一成片任务最多成功调用一次 |
| 剧情短剧/对话戏/长情绪单元投喂稿 | `shot-language-director/references/ai-video-feed-master.md`，并按问题加读 `ai-dialogue-editing.md`、`shot-information-cut.md` | 素材槽位、情绪弧线、三层空间、15–30 秒情绪单元、景别信息增量、尾帧承接与同期声；不机械拆成 7–8 秒 |
| 分镜稿转可投喂提示词包 | `[远] sd-feed-engine` | A/B/C 三模式，默认 C 导演轨纯净版 + 接线单；若与本地长单元/连续性规则冲突，以用户当前模型时长和已验证反馈为准 |
| 参考图变脸、场景漂移排查 | `[远] video-ref-image-master` | 一致性诊断与提示词修正 |
| 动态漫逐片段生成 | `[远] ai-drama-video-production` | 强制图生视频 + 面部发型服装一致性 |
| 电商 TVC / 高燃打斗专项 | `[远] video-prompt-master` 模块 A / D | 30 秒 Seedance 2.5 |
| 即梦批量调度与逐镜审核 | `[远] jimeng-short-drama-director` | 须与 `jimeng-studio` 配合 |

**硬流程（用户裁定，无默认例外）**：调用前完整展示提示词与生成参数并确认额度，**停下等用户明确审核通过**才执行；每个成功结果立即逐条交付，不自行审片筛掉；**等用户认可再生成下一个**，不连续批量自动出片。

路由到的技能若自带「直出／不停下等待确认／只看成片」条款，**该条款作废**，其余方法论照用。

## 7 声音与字幕

| 需求 | 技能 |
|---|---|
| 配音太假、只会念稿、情绪不对、角色声音分不出、角色出场要不要加名字条、字幕怎么放 | `manju-voice-director`（自建：情绪→发声参数、声线三参数、字幕四条硬规范） |
| 找现成歌曲/纯音乐/环境声 | `doubao-music-skill-moa`（汽水音乐） |
| 生成配音/音乐 | `dreamina-canvas-cli`（点名即梦）或 `text_to_audio_plus` |
| 人声分离、音频转码 | `byted-mediakit-shared` |
| 录音转写、会议纪要 | `doubao-record` |
| BGM Cue Sheet、音乐搜索词、Suno 提示词、版权检查 | `[远] sd-qc-engine` 声音设计层 |

注意：分镜【全局固定参数】若声明「无 BGM，仅对白与现场环境声」，则本环只做拟音与对白，不加配乐。

**生成期默认无 BGM、禁 TTS**，台词写进提示词由视频模型直出；没声音就改提示词重生成。配乐属后期，用户明确要求才做，见冲突四。

## 8 剪辑合成

| 条件 | 技能 |
|---|---|
| 当前在**本地电脑** | `jianying-create`（多轨/画布、口播去水词、智能包装、按稿粗剪、批量切片、字幕改误、导出） |
| 当前在**云电脑/云主机** | 不可用。请用户手动切换到「本地电脑」，不自行切换环境、不搜索剪映工具 |
| 点名即梦 | `jimeng-drama` 的 `post/compose.md` 合成流程 |
| 纯技术性拼接/裁剪/转码 | `byted-mediakit-video` |
| 剪映草稿 JSON、批量无头导出、说话人智能剪辑 | `[远] jianying-editor`（同样依赖本地剪映环境） |
| 真人口播逐句配画面动效字幕 | `[远] zm-talk-visual`（Remotion 渲染，横竖屏均可） |
| 产品宣传片卡点丝滑 | `[远] zm-promo-freedom`（238 零件镜头库 + 277 音效库） |
| 不知道用哪个剪辑技能、要环境体检 | `[远] zm` 总调度 |
| 纯代码动画、不用任何生成模型 | `[远] pure-code-animation`（HTML+SVG+JS 逐帧 + Python 合成音） |
| 成片质检、连续性台账、分段门 | `[远] sd-qc-engine` |

## 9 素材后处理

`byted-mediakit-video` 覆盖：语音转字幕、画面文字识别、已有字幕精细擦除与压制、内容理解、画质增强与检测、视频转码和极智超清转码、语义分段、人脸打码、人像或绿幕抠像、暗水印添加和提取、视频元信息查询。

`byted-mediakit-image` 覆盖：去背景、质量优先瘦身、文字识别、画质评估、人脸打码、元信息。

典型用法：参考视频要去掉原字幕再复用 → 字幕擦除；绿幕试镜素材 → 抠像；老素材画质差 → 画质增强。

**不做去水印**：远程 `ai-drama-video-production` 含该环节，但多数技能明确排除，默认不做也不主动建议。

## 10 物料与发布

| 交付物 | 技能 |
|---|---|
| 封面、海报、竖版长图 | `doubao-creative-design` |
| 公众号文章素材 | `douyin-to-wechat-material` |
| 在线文档 | `lark-doc` |
| Word / PDF | `word` / `pdf` |
| 分镜表格化台账 | `sheet` |
| 提案 PPT | `ppt` |
| 网页/H5 | `html` |
| 口播脚本与竖屏成片工程 | `[远] oral-script-gen`（Node 工程，非技能） |

## 11 复盘沉淀

主技能：`skill-self-evolution`（自建）。

每次执行后记录 → 同类问题满 3 条固化成规则 → 下次生效。跨技能统计用 `evolve.py status --root <user_skills>`。

| 需求 | 技能 |
|---|---|
| 爆款数据要持续更新、拒绝静态模板 | `[远] ai-story-vault`（必须联网） |
| 新冲突裁决要固化 | `skill-self-evolution` → 写入 `conflicts.md` 经验沉淀区 |

内外分工：`ai-story-vault` 管外部爆款情报，`skill-self-evolution` 管内部执行经验。

## 常见组合链

**一句话创意 → 成片（点名即梦）**
`manju-skill-navigator` → `jimeng-drama`（剧本/资产/分镜/生成/合成，其中分镜内容用 `manju-storyboard`、表演用 `performance-prompt-director`）→ `skill-self-evolution`

**已有剧本 → 成片（未点名品牌，云电脑）**
`manju-storyboard` → `performance-prompt-director` → `doubao-creative-design`（关键帧）→ `doubao-creative-video`（逐镜生成）→ 剪辑需切本地电脑 → `skill-self-evolution`

**漫剧工业化全链路（远程套装）**
`[远] short-drama-director` 五道锁 + I 画风锁 → `sd-decision-engine` → `sd-script-engine` → `sd-asset-engine` → `sd-storyboard-engine`（打戏自动判档到 combat/xuanhuan/real）→ `sd-feed-engine` → `sd-qc-engine`

**单阶段精修（远程扬子）**
`[远] ai-film-router` 定阶段 → 对应 01~08 单技能 → 需要时挂 `film-expert-bridge` 或 `film-knowledge-bridge`

**参考爆款 → 自己的方法论**
`[远] sd-recon-engine` 或 `rea-video` → `douyin-to-wechat-material` → 沉淀进 `manju-storyboard` / `performance-prompt-director` → `skill-self-evolution`

**已有素材 → 二次创作**
`byted-mediakit-video`（理解/字幕擦除/抠像）→ `doubao-creative-video` 的 `media_to_video` → `jianying-create`（本地）
