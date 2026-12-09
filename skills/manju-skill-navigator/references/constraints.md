# 硬约束

不可绕过的路由规则。优先级高于题材路由与环节路由。

## 一、运行环境约束

| 技能 | 约束 | 当前环境（云主机 Linux）下的处理 |
|---|---|---|
| `jianying-create`（剪映 MCP） | 只能在**本地电脑**运行 | 直接回复「当前任务在云电脑上运行。请在对话底部手动切换到『本地电脑』，切换后我会继续刚才的任务。」**不搜索剪映连接器、不自动切换环境、不尝试其他设备** |
| `mac_computer_use_tool` / Windows computer use | 绑定对应设备 | 云主机上不可用，改用 `computer_use_tool` 的云主机分支 |
| 依赖本机文件/登录态的技能 | 文件系统不跨环境共享 | 切换环境前先确认剩余工作是否依赖当前机器的文件；已生成的文件不会自动跟过去 |

判断依据是**当前任务的执行环境**，不是发消息的设备，也不是搜索结果。

## 二、品牌触发词约束

| 技能 | 触发条件 |
|---|---|
| `jimeng-drama`（即梦短剧） | **仅当用户明确提到「即梦」「Dreamina」「即梦画布」「即梦短剧」** |
| `dreamina-canvas-cli`（即梦创作） | 同上，品牌门槛 |
| `seedance-25` | 用户指定 Seedance 2.5 或显式调用；实际生成仍须路由 `doubao-creative-video` |
| `seedream-55` | 用户指定 Seedream 5.5 / seedream_5.5 / 图片模型 5.5 |
| `doubao-creative-video` | 通用视频需求默认入口（广告、品牌、UGC、宣传、创意） |
| `doubao-creative-design` | 静态视觉与图片生成编辑 |

用户没点名品牌时，不要主动路由到即梦系技能。

## 三、连接器授权约束

授权未就绪的连接器，先完成授权再检索其工具。与漫剧创作相关的主要是内容检索与素材类连接器；GitHub 用于技能发布与远端技能读取。

授权失败或工具不可用时：说明缺什么条件，保留原目标与素材，不给跑不通的技能链，也不静默换成别的提供方。

**GitHub 实测结论**：MCP 连接器（`mcp__github_oauth__*`）在本环境不可用，三个不同工具名均返回 not found。**可用路径是 gh CLI**，用户已授权登录账号 YGtemple。

## 四、技能安装状态

**已确认可用（本环境实测存在）**
`jimeng-drama`、`dreamina-canvas-cli`、`doubao-creative-video`、`doubao-creative-design`、`seedance-25`、`seedream-55`、`byted-mediakit-video`、`byted-mediakit-image`、`byted-mediakit-shared`、`jianying-create`（受环境限制）、`doubao-music-skill-moa`、`douyin-content-skill`、`html`、`word`、`pdf`、`sheet`、`ppt`、`lark-doc`、`skill-creator-for-work`

**自建（user_skills）**
`manju-skill-navigator`、`manju-storyboard`、`performance-prompt-director`、`douyin-to-wechat-material`、`skill-self-evolution`

**被引用但未安装**
`doubao-creative-drama` —— 在 `doubao-creative-video` 的说明里被指为剧情类入口，但本环境 `.skills` 下无该目录。**不要作为可用技能推荐**；剧情类需求走 `jimeng-drama`（点名即梦时）或自建分镜/表演技能 + `doubao-creative-video`。

**远程技能库（GitHub YGtemple，47 个漫剧相关技能）**
不在本机技能目录，**导航给出路由不代表已安装**。完整索引见 [远程技能库索引](remote-library.md)。

- 单技能可只取 SKILL.md；**套装类（`manju-laoli-skill`、`ai-studio-yangzi`）必须整仓库 clone**，子技能大量引用同仓库 references 与 scripts，只取入口会缺规则与机检脚本。
- 多数远程技能标 `disable-model-invocation: true` + `user-invocable: true`，即**需用户点名调用，不会自动触发**。推荐时要说明这一点。
- **同名技能在不同仓库版本不同、铁律甚至相反**，拉取必须指明仓库。

技能清单会变动。推荐前若不确定，先确认目录存在，不要凭说明文档里的引用就断定可用。

## 四之二、跨技能约束冲突

这些技能来自不同时期与不同作者方法论，硬约束存在实质矛盾：生成前是否停下等确认、美术资产由谁出图、字幕与转场、BGM 与 TTS、分镜颗粒度。**逐条裁决见 [约束冲突](conflicts.md)。**

裁决顺序（高到低）：

1. 用户本轮明确指令
2. 用户长期偏好与专属硬约束（`[远] video-generation-preferences` 及已记录偏好）
3. 平台与环境客观限制
4. **被选中的那一个总控**的内部铁律
5. 子技能与专项技能规则
6. 技能内默认值

**一次任务只认一个总控**，不混用。遇未覆盖的新冲突，停下问用户，并用 `skill-self-evolution` 记录。

## 五、生成执行约束

**用户裁定（2026-12-09，最高优先级）：生成图片或视频前一律停下，完整展示提示词与参数，等用户明确审核通过才执行；生成后逐条交付、等认可再生成下一个。被路由技能自带的「直出／不停下等待确认／只看成片」条款一律作废，仅保留其余方法论。唯一豁免是用户在该轮明确书面豁免，且只对该轮该批次生效。**

来自 `doubao-creative-video` 的强规则，任何路由都不能绕过：

1. 调用视频生成工具前，必须先展示生成参数（模型、时长、比例、条数）并确认额度，用户明确同意才执行。
2. 每个成功生成的结果必须立即逐条交付，**不自行审片、不反思后反复重生成、不扣留或筛掉结果**。效果由用户判断。
3. 用户传入的图片作为视觉锚点时，必须原样传入，不得裁剪、重绘、拼贴或用文字描述替代。
4. `video_edit` 同一最终成片任务最多成功调用一次。
5. 整体调色、风格、转场、运镜、表演节奏变化走重新生成，不用后期混音规避生成确认。

## 六、交付通道约束

- 图片与视频 → `<RichMediaCard>`，不用 Markdown 图片语法、不走文件交付。
- 文档、表格、PPT、PDF、音频、代码 → 文件交付通道。
- 电商与本地生活卡片 → 卡片展示通道，紧跟对应正文。
- 同一产物只交付一次，不重复呈现。

## 经验沉淀区

实战中新增的硬约束追加到这里，注明日期与来源。

（暂无）