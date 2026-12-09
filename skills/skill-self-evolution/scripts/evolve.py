#!/usr/bin/env python3
"""技能经验库：记录、复盘、固化。仅标准库。

用法:
  evolve.py log     --skill <技能目录> --category C --observed O --fix F
                    [--cause X] [--target references/x.md] [--task T] [--evidence E]
  evolve.py review  --skill <技能目录> [--threshold 3]
  evolve.py promote --skill <技能目录> --category C --rule R [--target references/x.md]
  evolve.py status  [--root <user_skills目录>] [--skill <技能目录>]

退出码: 0 正常 / 1 review 发现待固化类别 / 2 用法或读写错误
"""
import argparse
import json
import os
import sys
from collections import OrderedDict
from datetime import date

LOG_REL = os.path.join("evolution", "log.jsonl")
VIEW = "EVOLUTION.md"
ANCHOR = "## 经验沉淀区"


def log_path(skill):
    return os.path.join(skill, LOG_REL)


def read_entries(skill):
    p = log_path(skill)
    if not os.path.isfile(p):
        return []
    out = []
    with open(p, encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                out.append(json.loads(ln))
            except json.JSONDecodeError:
                print(f"[WARN] 跳过损坏行: {ln[:60]}", file=sys.stderr)
    return out


def write_entries(skill, entries):
    p = log_path(skill)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    render(skill, entries)


def render(skill, entries):
    name = os.path.basename(os.path.normpath(skill))
    groups = OrderedDict()
    for e in entries:
        groups.setdefault(e.get("category", "未分类"), []).append(e)
    lines = [f"# {name} · 经验库", "",
             f"共 {len(entries)} 条记录，{sum(1 for e in entries if e.get('status') == 'promoted')} 条已固化。",
             "", "> 本文件由 skill-self-evolution/scripts/evolve.py 从 evolution/log.jsonl 渲染，请勿手改。", ""]
    if not entries:
        lines += ["（暂无记录）", ""]
    for cat, items in groups.items():
        done = sum(1 for e in items if e.get("status") == "promoted")
        lines += [f"## {cat}", "", f"{len(items)} 条，已固化 {done} 条。", ""]
        for e in items:
            flag = "已固化" if e.get("status") == "promoted" else "待固化"
            lines += [f"### {e['id']} · {e.get('date', '')} · {flag}", "",
                      f"- 观察：{e.get('observed', '')}"]
            if e.get("cause"):
                lines.append(f"- 根因：{e['cause']}")
            lines.append(f"- 修正：{e.get('fix', '')}")
            if e.get("target"):
                lines.append(f"- 目标：{e['target']}")
            if e.get("evidence"):
                lines.append(f"- 证据：{e['evidence']}")
            lines.append("")
    with open(os.path.join(skill, VIEW), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def cmd_log(a):
    if not os.path.isdir(a.skill):
        print(f"技能目录不存在：{a.skill}")
        return 2
    entries = read_entries(a.skill)
    eid = f"e{len(entries) + 1:03d}"
    entries.append({
        "id": eid, "date": date.today().isoformat(), "task": a.task or "",
        "category": a.category, "observed": a.observed, "cause": a.cause or "",
        "fix": a.fix, "target": a.target or "", "evidence": a.evidence or "",
        "status": "logged",
    })
    write_entries(a.skill, entries)
    same = [e for e in entries if e["category"] == a.category and e["status"] != "promoted"]
    print(f"已记录 {eid}（{a.category}）。该类别待固化 {len(same)} 条。")
    if len(same) >= 3:
        print(f"READY: 「{a.category}」已达固化门槛，可执行 promote。")
    return 0


def cmd_review(a):
    entries = read_entries(a.skill)
    if not entries:
        print("经验库为空。")
        return 0
    groups = OrderedDict()
    for e in entries:
        groups.setdefault(e["category"], []).append(e)
    ready = []
    print(f"{os.path.basename(os.path.normpath(a.skill))}：{len(entries)} 条记录\n")
    for cat, items in groups.items():
        pend = [e for e in items if e["status"] != "promoted"]
        mark = "READY" if len(pend) >= a.threshold else "积累中"
        if mark == "READY":
            ready.append(cat)
        print(f"[{mark}] {cat}：待固化 {len(pend)} / 共 {len(items)}")
        for e in pend:
            print(f"    {e['id']} {e.get('date', '')} 修正：{e['fix']}")
    if ready:
        print("\n以下类别可固化：" + "、".join(ready))
        return 1
    print("\n暂无达到门槛的类别。")
    return 0


def cmd_promote(a):
    entries = read_entries(a.skill)
    pend = [e for e in entries if e["category"] == a.category and e["status"] != "promoted"]
    if not pend:
        print(f"没有「{a.category}」的待固化记录。")
        return 2
    target = a.target or next((e["target"] for e in pend if e.get("target")), "")
    if not target:
        print("需用 --target 指定要写入的 reference 文件（相对技能目录）。")
        return 2
    fp = os.path.join(a.skill, target)
    if not os.path.isfile(fp):
        print(f"目标文件不存在：{fp}")
        return 2
    with open(fp, encoding="utf-8") as f:
        body = f.read()
    ids = "、".join(e["id"] for e in pend)
    entry = f"- {date.today().isoformat()}（{ids}）{a.rule}\n"
    if ANCHOR in body:
        head, tail = body.split(ANCHOR, 1)
        tail = tail.replace("（暂无）\n", "").replace("（暂无）", "")
        body = head + ANCHOR + tail.rstrip() + "\n" + entry
    else:
        body = body.rstrip() + f"\n\n{ANCHOR}\n\n" + entry
    with open(fp, "w", encoding="utf-8") as f:
        f.write(body)
    for e in pend:
        e["status"] = "promoted"
        e["promoted_rule"] = a.rule
        e["promoted_date"] = date.today().isoformat()
    write_entries(a.skill, entries)
    print(f"已固化 {len(pend)} 条到 {target}：{a.rule}")
    return 0


def cmd_status(a):
    if a.skill:
        roots = [a.skill]
    elif a.root:
        roots = [os.path.join(a.root, d) for d in sorted(os.listdir(a.root))
                 if os.path.isfile(os.path.join(a.root, d, "SKILL.md"))]
    else:
        print("需 --root 或 --skill")
        return 2
    print(f"{'技能':<32}{'记录':>6}{'已固化':>8}{'待固化类别':>12}")
    for r in roots:
        es = read_entries(r)
        done = sum(1 for e in es if e["status"] == "promoted")
        cats = {}
        for e in es:
            if e["status"] != "promoted":
                cats[e["category"]] = cats.get(e["category"], 0) + 1
        hot = sum(1 for v in cats.values() if v >= 3)
        print(f"{os.path.basename(os.path.normpath(r)):<32}{len(es):>6}{done:>8}{hot:>12}")
    return 0


def main():
    p = argparse.ArgumentParser(add_help=True)
    sub = p.add_subparsers(dest="cmd", required=True)

    l = sub.add_parser("log")
    l.add_argument("--skill", required=True)
    l.add_argument("--category", required=True)
    l.add_argument("--observed", required=True)
    l.add_argument("--fix", required=True)
    l.add_argument("--cause")
    l.add_argument("--target")
    l.add_argument("--task")
    l.add_argument("--evidence")

    r = sub.add_parser("review")
    r.add_argument("--skill", required=True)
    r.add_argument("--threshold", type=int, default=3)

    pr = sub.add_parser("promote")
    pr.add_argument("--skill", required=True)
    pr.add_argument("--category", required=True)
    pr.add_argument("--rule", required=True)
    pr.add_argument("--target")

    s = sub.add_parser("status")
    s.add_argument("--root")
    s.add_argument("--skill")

    a = p.parse_args()
    return {"log": cmd_log, "review": cmd_review,
            "promote": cmd_promote, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())