#!/usr/bin/env python3
"""校验漫剧分镜稿是否符合「分镜组 + 六字段」规范。

用法:
    python3 check_storyboard.py <分镜稿.txt> [--json]

输入为纯文本分镜稿（Word 稿请先导出为 txt，每段一行）。
仅使用标准库。退出码 0 = 无 ERROR，1 = 有 ERROR，2 = 用法/读取错误。
"""
import json
import re
import sys

FIELDS = ["景别", "摄法", "元信息", "画面动作", "台词", "表演设定"]
GROUP_RE = re.compile(r"^分镜组([一二三四五六七八九十百\d]+)\s*[：:]\s*(.+)$")
BUDGET_RE = re.compile(r"总时长\s*[：:]\s*([\d.]+)\s*秒.*?共\s*(\d+)\s*个")
SHOT_RE = re.compile(r"^分镜c(\d+)\s*$")
FIELD_RE = re.compile(r"^【(.+?)】(.*)$")
DUR_RE = re.compile(r"时长\s*([\d.]+)\s*s")


def parse(lines):
    groups, cur, shot = [], None, None
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        m = GROUP_RE.match(line)
        if m:
            cur = {"name": m.group(2), "index": m.group(1), "budget": None,
                   "declared_count": None, "shots": [], "blocks": []}
            groups.append(cur)
            shot = None
            continue
        if cur is None:
            continue
        m = BUDGET_RE.search(line)
        if m and cur["budget"] is None:
            cur["budget"] = float(m.group(1))
            cur["declared_count"] = int(m.group(2))
            continue
        m = SHOT_RE.match(line)
        if m:
            shot = {"id": int(m.group(1)), "fields": {}, "order": []}
            cur["shots"].append(shot)
            continue
        m = FIELD_RE.match(line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if key in FIELDS:
                if shot is not None:
                    shot["fields"][key] = val
                    shot["order"].append(key)
                continue
            cur["blocks"].append(key)
            shot = None
            continue
        if shot is not None and shot["order"]:
            shot["fields"][shot["order"][-1]] += " " + line
    return groups


def check(groups):
    issues = []

    def add(level, where, msg):
        issues.append({"level": level, "where": where, "msg": msg})

    if not groups:
        add("ERROR", "全文", "未找到任何「分镜组X：」标题，无法校验")
        return issues

    for g in groups:
        tag = f"分镜组{g['index']}·{g['name']}"
        shots = g["shots"]
        if g["budget"] is None:
            add("ERROR", tag, "缺少「总时长：X秒，共N个实际镜头。」预算声明")
        if not shots:
            add("ERROR", tag, "组内没有任何分镜cNN")
            continue

        total = 0.0
        for s in shots:
            where = f"{tag} c{s['id']:02d}"
            missing = [f for f in FIELDS if f not in s["fields"]]
            if missing:
                add("ERROR", where, "缺少字段：" + "、".join(missing))
            present = [f for f in s["order"] if f in FIELDS]
            if present != [f for f in FIELDS if f in present]:
                add("ERROR", where, "字段顺序错误，应为 " + "→".join(FIELDS))

            meta = s["fields"].get("元信息", "")
            dm = DUR_RE.search(meta)
            if not dm:
                add("ERROR", where, "【元信息】未写「时长X.Xs」")
            else:
                total += float(dm.group(1))
            if "约束" not in meta:
                add("WARN", where, "【元信息】未写约束项")

            cam = s["fields"].get("摄法", "")
            if cam:
                if not re.search(r"\d+\s*mm", cam):
                    add("WARN", where, "【摄法】缺焦段（如 50mm）")
                if "°" not in cam:
                    add("WARN", where, "【摄法】缺角度度数（如 斜前30°）")
                if not any(k in cam for k in ("固定机位", "跟随", "一镜到底", "抬高", "推", "拉", "摇", "移")):
                    add("WARN", where, "【摄法】缺机位方式")

            perf = s["fields"].get("表演设定", "")
            if perf and "不" not in perf and "无" not in perf:
                add("WARN", where, "【表演设定】没有负向约束（不…／无…）")

            line_txt = s["fields"].get("台词", "")
            if "画外音" in line_txt:
                guard = meta + " " + perf
                if not any(k in guard for k in ("闭口", "不代做", "不做口型")):
                    add("ERROR", where, "台词为画外音，但未声明画面方「保持闭口」或「不代做口型」")
            if "跨镜" in meta:
                nxt = next((x for x in shots if x["id"] == s["id"] + 1), None)
                if nxt and "画外音" not in nxt["fields"].get("台词", ""):
                    add("WARN", where, "声明本句跨镜连续，但下一镜台词未标「现场画外音」")

        if g["budget"] is not None and abs(total - g["budget"]) > 0.051:
            add("ERROR", tag, f"时长加总 {total:.1f}s ≠ 声明 {g['budget']:.1f}s（差 {total - g['budget']:+.1f}s）")
        if g["declared_count"] is not None and len(shots) != g["declared_count"]:
            add("ERROR", tag, f"实际 {len(shots)} 镜 ≠ 声明 {g['declared_count']} 镜")

        ids = [s["id"] for s in shots]
        if ids != list(range(1, len(ids) + 1)):
            add("WARN", tag, f"镜号不连续或未从 c01 起：{ids}")

        for pos, s in (("首", shots[0]), ("末", shots[-1])):
            dm = DUR_RE.search(s["fields"].get("元信息", ""))
            dur = float(dm.group(1)) if dm else None
            if dur is None or abs(dur - 0.3) > 0.001:
                add("WARN", tag, f"{pos}镜不是 0.3s 锚点镜头（当前 {dur}s），走位易跳变")
            elif "全景" not in s["fields"].get("景别", ""):
                add("WARN", tag, f"{pos}镜为 0.3s 但景别不是关系全景/关系小全景")

        for need in ("人物资产", "全局固定参数"):
            if need not in g["blocks"]:
                add("ERROR", tag, f"缺少【{need}】块")
        if not any(b in g["blocks"] for b in ("场景与起始站位", "场景与连续状态")):
            add("ERROR", tag, "缺少【场景与起始站位】或【场景与连续状态】块")

    return issues


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if len(args) != 1:
        print(__doc__)
        return 2
    try:
        with open(args[0], encoding="utf-8") as f:
            lines = f.readlines()
    except OSError as e:
        print(f"读取失败：{e}")
        return 2

    groups = parse(lines)
    issues = check(groups)
    errors = [i for i in issues if i["level"] == "ERROR"]
    warns = [i for i in issues if i["level"] == "WARN"]

    if as_json:
        print(json.dumps({"groups": len(groups),
                          "shots": sum(len(g["shots"]) for g in groups),
                          "errors": errors, "warnings": warns},
                         ensure_ascii=False, indent=2))
    else:
        print(f"分镜组 {len(groups)} 个，镜头 {sum(len(g['shots']) for g in groups)} 个")
        for g in groups:
            tot = sum(float(DUR_RE.search(s["fields"].get("元信息", "")).group(1))
                      for s in g["shots"] if DUR_RE.search(s["fields"].get("元信息", "")))
            print(f"  组{g['index']} {g['name']}: {len(g['shots'])}镜 / {tot:.1f}s "
                  f"(声明 {g['budget']}s / {g['declared_count']}镜)")
        print()
        for i in issues:
            print(f"[{i['level']}] {i['where']} — {i['msg']}")
        print(f"\n合计 ERROR {len(errors)}，WARN {len(warns)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())