#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""选题卡自检：2 分钟小爆款的结构体检。

用法：
    python3 hit_check.py --demo
    python3 hit_check.py --json card.json

card.json 结构见 DEMO。
"""

import argparse
import json
import sys

TRACKS = {
    "亲情债", "隔代", "同辈", "乡土", "女性", "悬疑", "志怪", "超现实",
}

# 150 秒五段式：名称, 最短, 最长
SEGMENTS = [
    ("钩子", 8, 16),
    ("铺陈", 25, 50),
    ("加压", 30, 48),
    ("反转", 18, 32),
    ("落点", 10, 20),
]

FORBIDDEN_TITLE_WORDS = [
    "感人", "泪目", "看哭", "必看", "震撼", "破防", "封神", "天花板",
]

DEMO = {
    "logline": "留守男孩把一罐雪埋进院子，等打工的母亲回来，雪化了，人还没回。",
    "dilemma": "告诉奶奶自己想妈妈，还是继续装作不想",
    "turn": "第 88 秒，观众发现母亲其实已经回来了三天，只是在村口不敢进家门",
    "title": "妈妈回来了三天，却一直在村口坐着没敢进门",
    "cover": "孩子捧着一罐化成水的雪，罐底有张纸条",
    "first7s": "第 1 秒：手把雪往罐子里按；第 5 秒：罐子旁边摆着两双筷子",
    "timeline": {"钩子": 12, "铺陈": 36, "加压": 42, "反转": 26, "落点": 14},
    "series": {"doable": True, "cut": "第一集断在母亲进村的那一刻"},
    "difference": "年代颗粒",
}


def check_card(card):
    issues = []
    warns = []

    tl = card.get("timeline") or {}
    total = sum(v for v in tl.values() if isinstance(v, (int, float)))

    # 1. 时长
    if not tl:
        issues.append("缺少 timeline，无法判断时长")
    else:
        if total < 105:
            issues.append(f"总时长 {total}s 偏短，2 分钟档的下限是 105s")
        elif total > 160:
            issues.append(f"总时长 {total}s 偏长，样本里超过 160s 很难留在这个赞数区间")
        else:
            warns.append(f"总时长 {total}s，在 105–160s 区间内（样本中位约 130s）")

    # 2. 段落比例
    for name, lo, hi in SEGMENTS:
        v = tl.get(name)
        if v is None:
            issues.append(f"缺少段落：{name}")
            continue
        if v < lo:
            issues.append(f"{name} 段 {v}s，低于下界 {lo}s")
        elif v > hi:
            issues.append(f"{name} 段 {v}s，高于上界 {hi}s")

    # 3. 标题
    title = (card.get("title") or "").strip()
    if not title:
        issues.append("缺少标题")
    else:
        if len(title) > 22:
            warns.append(f"标题 {len(title)} 字，超过 22 字，信息流里会被截断")
        hit = [w for w in FORBIDDEN_TITLE_WORDS if w in title]
        if hit:
            issues.append(f"标题含情绪滥词：{'、'.join(hit)}，样本里这类写法零命中")
        if not any(ch in title for ch in "，。？！"):
            warns.append("标题没有停顿，读起来会平，建议加一个逗号或问号")

    # 4. 核心字段
    for key, label in [
        ("logline", "一句话故事"),
        ("dilemma", "核心困境"),
        ("turn", "反转点"),
        ("first7s", "前 7 秒"),
        ("difference", "差异化"),
    ]:
        if not (card.get(key) or "").strip():
            issues.append(f"缺少{label}")

    # 5. 困境必须是二选一
    d = card.get("dilemma") or ""
    if d and d.count("还是") == 0 and d.count("或") == 0 and d.count("、") == 0:
        warns.append("核心困境里没看到二选一的连接词，确认它是不是只有一个选择")

    # 6. 差异化路线
    diff = card.get("difference") or ""
    if diff and diff not in {"动物拟人", "年代颗粒", "超现实设定"}:
        warns.append(f"差异化写的是「{diff}」，三条低成本路线是：动物拟人 / 年代颗粒 / 超现实设定")

    # 7. 系列接口
    s = card.get("series") or {}
    if s.get("doable") and not (s.get("cut") or "").strip():
        issues.append("标了可做系列，但没写第一集断在哪")

    return total, issues, warns


def main():
    ap = argparse.ArgumentParser(description="2 分钟小爆款选题卡自检")
    ap.add_argument("--json", help="选题卡 JSON 路径")
    ap.add_argument("--demo", action="store_true", help="跑一条示例")
    args = ap.parse_args()

    if args.demo:
        card = DEMO
        src = "内置示例"
    elif args.json:
        with open(args.json, "r", encoding="utf-8") as f:
            card = json.load(f)
        src = args.json
    else:
        ap.print_help()
        return 2

    total, issues, warns = check_card(card)

    print(f"选题卡自检 · 来源：{src}")
    print(f"标题：{card.get('title', '')}")
    print(f"总时长：{total}s")
    print("-" * 46)

    for w in warns:
        print(f"[提示] {w}")
    if issues:
        for i in issues:
            print(f"[问题] {i}")
    print("-" * 46)
    print("结论：" + ("通过，可以进分镜" if not issues else f"{len(issues)} 个问题需要先改"))

    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
