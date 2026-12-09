# manju-skill-navigator · 经验库

共 4 条记录，2 条已固化。

> 本文件由 skill-self-evolution/scripts/evolve.py 从 evolution/log.jsonl 渲染，请勿手改。

## 跨技能约束冲突

2 条，已固化 2 条。

### e001 · 2026-12-09 · 已固化

- 观察：精读 GitHub 52 份技能入口后发现硬约束互相矛盾：video-generation-preferences 要求生成前等确认且资产全部由用户自出，而 ai-drama-master-suite 明确不停下等待确认、资产 AI 可直接生成；drama-master 后期含字幕转场，master-suite 要求零字幕只硬切
- 根因：技能来自不同时期与不同作者方法论，未做统一规范收敛
- 修正：一次任务只认一个总控；按 用户本轮指令>用户专属硬约束>环境限制>选定总控铁律>子技能>默认值 六级裁决；默认取保守侧（等确认、只出提示词、零字幕无BGM禁TTS、不去水印）
- 目标：references/conflicts.md
- 证据：video-generation-preferences 第28-32行 vs video-skills-collection ai-drama-master-suite description

### e003 · 2026-12-09 · 已固化

- 观察：我把生成前是否等确认写成默认口径并留了两个直出例外（本轮说直接出、红色题材流水线），用户当场否决
- 根因：把用户裁定降级成了可被技能条款绕过的默认值
- 修正：生成前一律停下等审核，无默认例外；被路由技能自带的直出条款全部作废，只保留其余方法论；唯一豁免是用户该轮明确书面豁免且不延续
- 目标：references/conflicts.md
- 证据：用户原话：要停下的，生成这些要停下等待我的审核

## 同名技能版本歧义

1 条，已固化 0 条。

### e002 · 2026-12-09 · 待固化

- 观察：同一技能名在不同仓库内容不同且铁律相反：drama-storyboard-director 独立版138行是15秒一段每镜≤6秒，合集版260行是横屏16:9每1-3秒一个信息点；script-asset-master 外层194行B卡为三视图且禁AI出图，嵌套97行B卡为四宫格无此限制
- 修正：推荐与拉取远程技能时必须指明仓库，不能只按技能名取；导航表里对同名技能标注（独立版）/（合集版）并写出颗粒度差异
- 目标：references/remote-library.md
- 证据：hack-scan/src 下 drama-storyboard-director--SKILL.md 与 video-skills-collection--skills_drama-storyboard-director_SKILL.md 行数与正文对比

## 路由判据

1 条，已固化 0 条。

### e004 · 2026-12-09 · 待固化

- 观察：第一版导航只按 name+description 建表，漏掉 baotou-dialect-film、code-animation-playbook、kaishan-pitch 等 20 个仓库；全量读 52 份正文后才发现老李七项锁、扬子单阶段硬边界、六组同名技能版本差异这些结构性信息
- 根因：用技能自述的一句话当事实，没有读正文结构与硬规则，判断层级太浅
- 修正：建导航前必须逐份读 SKILL.md 正文并提取：开工动作、锁/门控、子引擎分工、硬边界、同名版本差异；只读 description 不足以路由
- 目标：SKILL.md + references/catalog.md
- 证据：hack-scan/全量技能图谱.md 48 条 vs 旧 remote-library.md 15 仓
