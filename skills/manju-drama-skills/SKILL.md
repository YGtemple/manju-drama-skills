---
name: manju-drama-skills
display_name: "漫剧技能包"
description: 漫剧技能包的统一入口。输入 /manju-drama-skills 即可调起这套技能，或不知道本机装了哪几个漫剧技能、想确认安装位置、想用一句话直接开工时使用。它本身不做创作，只负责介绍成员、把任务转给漫剧技能导航（manju-skill-navigator）开始流程。真正的规则、产线与门控都在导航和各专项技能里。链上要用到的成员技能如果本机没装，先探再当场从 GitHub 仓库取回，取不到才说缺什么，不跳过、不凭记忆代替。
---

# 漫剧技能包

这是**包入口**，不是第 N 个能力。它只做三件事：告诉你包里有什么、确认装在哪、把活转给对的人。

## 包里有什么

| 中文名 | 调用名 | 干什么 |
|---|---|---|
| 漫剧技能导航 | `manju-skill-navigator` | 总导览：判产线 → 给技能链 → 标停点。**绝大多数任务从这里进** |
| 漫剧分镜 | `manju-storyboard` | 六字段分镜 + 十条连续性 + `check_storyboard.py` 机检 |
| 镜头语言导演 | `shot-language-director` | **默认导演模式**：说"要拍什么"，按场景给镜头串 + 风格搭配 + 逐镜参数 + 备选 + 风险；22 份文件，含电影语法、不拍脸、创作流程、AIGC 切点与白描 |
| 表演提示词导演 | `performance-prompt-director` | 情绪过程、剂量滑杆、动作必要性 |
| 小爆款实验室 | `short-story-hitlab` | **2 分钟走心故事**：八大赛道选题、标题六式、150 秒五段式、系列化；6 份文件 + 78 条真实样本库 + `hit_check.py` 自检 |
| 抖音素材转公众号 | `douyin-to-wechat-material` | 参考片拆成观点/金句/角度/升华/钩子 |
| 技能自我进化 | `skill-self-evolution` | 每次执行后沉淀规则，越用越准 |

安装位置（两处都装，内容一致）：

- `%USERPROFILE%\Doubao\skills\`（常用，直接打开就能看到）
- `%LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\`

GitHub 同名仓库：`YGtemple/manju-drama-skills`（`skills/<名字>/` 下逐目录对应）

## 怎么用

**一句话开工**：直接说你要做什么，我在下面挑一条路。

| 你说 | 走哪 |
|---|---|
| 想做一条片子 / 不知道从哪开始 | `manju-skill-navigator` → 判产线给链 |
| 已有剧本，要拆分镜 | `manju-storyboard` |
| 画面平淡、不知道镜头怎么摆 | `shot-language-director` |
| 人物表情假、一上来就哭 | `performance-prompt-director` |
| 不知道拍什么 / 标题没人点 / 2 分钟讲不完 | `short-story-hitlab` |
| 发我一条抖音，想写成公众号 | `douyin-to-wechat-material` |
| 这条做得不错，记下来 | `skill-self-evolution` |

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

- 本包 8 个成员在索引里已登记，第一顺位仓库就是 `YGtemple/manju-drama-skills`，不用手写 `--repo`。
- 索引外的技能（老李套装、扬子影视、video-skills-collection 等）用 `--list` 查名字，套装建议整仓库 clone。
- `Doubao\skills` 里有、`.user_skills` 里没有，对 agent 依然等于没有——照样走上面三步。
- 网络不通或索引里确实没有，就直说「X 本机没有，也没取到」，然后停下来问，不要用别的东西凑。

## 改完技能，两端都要落

**规则：每次改动任何一个成员技能，本地目录和 GitHub 仓库必须同时是最新的，只落一边不算完成。**

两边分别是：

- **本地A（常用，可直接打开看）**：`%USERPROFILE%\Doubao\skills\<技能名>\`
- **本地B（agent 工作目录）**：`%LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\<技能名>\`
- **仓库**：`YGtemple/manju-drama-skills` → `skills/<技能名>/`

脚本默认一次写满 A、B 两处，不需要手动抄。

仓库根目录带同步脚本，不要手抄：

```powershell
# 改完技能之后：本地 -> 仓库，并提交推送
.\scripts\sync-skills.ps1 -Skill shot-language-director -FromLocal -Push

# 一次同步全部
.\scripts\sync-skills.ps1 -FromLocal -Push

# 换机 / 本地被清空：仓库 -> 本地
.\scripts\sync-skills.ps1

# 只体检，不写入
.\scripts\sync-skills.ps1 -Check
```

脚本按**去掉行尾 \r 之后的 MD5** 比对，所以 CRLF/LF 差异不会被误报成改动。`-Check` 输出全 OK 才算两端一致。

## 边界

- 本文件**不含任何创作规则**，不要在这里找分镜格式或表演方法——去对应技能。
- 不复制导航的判断逻辑，避免两处规则打架。导航改了，这里只维护成员表。
