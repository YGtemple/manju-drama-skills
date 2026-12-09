# manju-storyboard · 经验库

共 2 条记录，0 条已固化。

> 本文件由 skill-self-evolution/scripts/evolve.py 从 evolution/log.jsonl 渲染，请勿手改。

## 口型守卫

1 条，已固化 0 条。

### e001 · 2026-12-09 · 待固化

- 观察：校验脚本把原稿 c10 误报为 ERROR：原稿把「不代做口型」写在【元信息】约束里，脚本只查了【表演设定】
- 根因：守卫声明的位置被假定为唯一
- 修正：闭口/不代做口型 出现在【元信息】或【表演设定】任一处即合规，校验须同时检查两处
- 目标：references/continuity.md
- 证据：check_storyboard.py 首跑 1 ERROR，修正后 0 ERROR

## 锚点镜头

1 条，已固化 0 条。

### e002 · 2026-12-09 · 待固化

- 观察：原稿组一、组二首尾均有0.3s关系全景，组三首镜1.2s、组四首镜4.0s并无锚点
- 根因：把锚点当成了无条件硬规则
- 修正：锚点按承接复杂度选用：人物落点变化大的组必放，承接简单的组可省；校验按 WARN 提示而非 ERROR
- 目标：references/continuity.md
- 证据：check_storyboard.py 输出 3 条锚点 WARN，原稿本身合规
