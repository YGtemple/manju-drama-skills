# 硬约束

不可绕过的路由规则。优先级高于题材路由与环节路由。

---

## 一、运行环境（当前：本地 Windows）

| 项目 | 事实 |
|---|---|
| 环境 | 本地电脑 TEMPLE，Windows，PowerShell 7.6.4（Bash 在本机不可用） |
| 剪映 | `jianying-create` **只能本地跑**，现已满足；不在云电脑时不要再让用户切环境 |
| git | `D:\应用\Git\cmd\git.exe` |
| gh | **本地未安装**。需要 GitHub API 操作时用 Python 标准库直接打 API，不要依赖 gh |
| Python | 只有 `py`（3.12.10），**没有 `python` / `python3` 命令**；脚本里的 `python3 xxx.py` 在本机要换成 `py -3 xxx.py` |
| 技能目录 | `.user_skills`（运行时加载）、`.skills`（内置）、`C:\Users\temple\Doubao\skills` |

**判定依据是当前任务的执行环境，不是发消息的设备。** 文件系统不跨环境共享——切换前先确认剩余工作是否依赖当前机器的文件。

---

## 二、品牌触发词

| 技能 | 触发条件 |
|---|---|
| `jimeng-drama` / `dreamina-canvas-cli` | **仅当用户明确提到「即梦」「Dreamina」「即梦画布」「即梦短剧」** |
| `seedance-25` | 用户指定 Seedance 2.5 或显式调用；实际生成仍路由 `doubao-creative-video` |
| `seedream-55` | 用户指定 Seedream 5.5 / seedream_5.5 / 图片模型 5.5 |
| `doubao-creative-video` | 通用视频默认入口 |
| `doubao-creative-design` | 静态视觉与图片生成编辑 |

用户没点名品牌，不要主动路由到即梦系。

---

## 三、生成执行约束（用户裁定，最高优先级）

**生成图片或视频前一律停下，完整展示提示词与参数，等用户明确审核通过才执行；生成后逐条交付、等认可再生成下一个。**

被路由技能自带的「直出 / 不停下等待确认 / 只看成片 / 不设生成前阻断」条款**一律作废**，只保留其余方法论。涉及：

- `ai-drama-master-suite`（两个版本）
- `video-master-suite`
- `shortfilm-assembly-line`（「不达标自行重跑，无需询问」）
- `short-drama-director` 的极速直出模式

唯一豁免：用户在该轮**明确书面豁免**，且只对该轮该批次生效，不延续到下一轮。

配套来自 `doubao-creative-video` 的规则，任何路由都不能绕过：

1. 调用前展示参数（模型、时长、比例、条数）并确认额度。
2. 每个成功结果立即逐条交付，**不自行审片、不反复重生成、不筛掉结果**。
3. 用户图片作视觉锚点时必须原样传入，不裁剪、不重绘、不拼贴、不用文字替代。
4. `video_edit` 同一最终成片最多成功调用一次。
5. 调色/风格/转场/运镜/表演节奏的变化走重新生成，不用后期规避确认。

---

## 四、本地缺失 → 读 GitHub（硬规则）

远程技能不在本机 `.user_skills`。**顺序固定，不许跳步**：

1. **先探本地**：命中即用，不联网。
2. **本地没有**：`py -3 scripts/fetch_remote_skill.py --name <技能名>`。脚本按索引找候选仓库，用 GitHub API 定位 `SKILL.md`；目录名对不上时按 frontmatter `name` 兜底。
3. **套装整仓取**：`--repo <仓库名> --all`。老李、扬子、video-skills-collection 必须整仓，单取入口会缺 references 与机检脚本。
4. **取不到如实说**：不假装可用，不凭记忆复述规则。

配套纪律：

- 单技能可只取 `SKILL.md`；**套装必须整仓**。
- 多数远程技能标 `disable-model-invocation: true`，**需用户点名**，不会自动触发。
- **同名技能在不同仓库版本不同、铁律甚至相反**，引用必须指明仓库与版本。
- 推荐远程技能时说明需先拉取，**不谎报可直接调用**。

---

## 五、连接器与工具实测

| 路径 | 状态 |
|---|---|
| GitHub MCP（`mcp__github_oauth__*`） | **不可用**，三种工具名均 not found。不要重试，改用 Python 直打 API 或 git |
| git push | 本地 gh 未装；凭证需自行配置。历史失败原因是凭证助手失效，不是权限问题 |
| 剪映 MCP | 本环境已启用（`jianying-mcp`），只在本地可用 |

授权失败或工具不可用：说明缺什么条件，保留原目标与素材，不给跑不通的链，不静默换成别的提供方。

---

## 六、技能安装状态

**内置可用**：`jimeng-drama`、`dreamina-canvas-cli`、`doubao-creative-video`、`doubao-creative-design`、`seedance-25`、`seedream-55`、`byted-mediakit-video/image/shared`、`jianying-create`、`doubao-music-skill-moa`、`douyin-content-skill`、`html`、`word`、`pdf`、`sheet`、`ppt`、`lark-doc`、`skill-creator-for-work`。

**自建已装（11）**：`film-creation-workflow`、`ai-storyboard-transitions`、`manju-skill-navigator`、`manju-storyboard`、`shot-language-director`、`performance-prompt-director`、`manju-voice-director`、`short-story-hitlab`、`douyin-to-wechat-material`、`manju-prompt-library`、`skill-self-evolution`（外加包入口 `manju-drama-skills`，共 12 个目录）。

**被引用但未安装**：`doubao-creative-drama`——说明文档里被指为剧情入口，实际目录不存在，**不要推荐**。

**远程 52 个技能**：见 [全量技能档案](catalog.md) 与 [远程技能库](remote-library.md)。

技能清单会变动。推荐前不确定就先确认目录存在，不要凭文档引用断定可用。

---

## 七、交付通道

- 图片与视频 → `<RichMediaCard>`，不用 Markdown 图片语法、不走文件交付。
- 文档 / 表格 / PPT / PDF / 音频 / 代码 → 文件交付通道。
- 同一产物只交付一次。

---

## 八、质量红线（来自具体技能的硬规则）

| 红线 | 来源 |
|---|---|
| 复刻他人视频必须重做全部美术资产，不得搬运原片素材 | 用户规范第 5 条 / `script-asset-master` |
| 真人写实题材参考图必须是动漫 / CG / 绘画风 | `sd-real-engine` |
| 生成期零字幕、无 BGM、禁 TTS | `video-generation-preferences` |
| 人物出镜必须 `@imageN` 引用，不纯文字生成人物 | `video-generation-preferences` |
| 不做去水印 | `ai-drama-video-production` 的去水印环节，本用户默认关闭 |
| 中文剧本不许出现英文标签（技术术语除外） | `script-asset-master` |
| 纯代码动画禁用任何生成模型 | `pure-code-animation` |
| 视频逆向不许逐帧抽帧 | `video-script-reverse`（用户说过太慢太贵） |

---

## 经验沉淀区

实战中新增的硬约束追加到这里，注明日期与来源。

- 2026-12-09 · 用户裁定：生成前必须停下等审核，无默认例外。已固化，不再需要每次确认。
- 2026-12-09 · 环境迁移：从云主机切到本地 Windows，`python3` 一律改 `py -3`，`gh` 改为 Python API。
