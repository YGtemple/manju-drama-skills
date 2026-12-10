#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把结构化镜头字段拼成可直接投喂视频模型的中英文提示词。

用法：
  python3 build_shot_prompt.py --demo
  python3 build_shot_prompt.py --json shot.json
  python3 build_shot_prompt.py --json shots.json --lang both

shot.json 可以是单个对象，也可以是对象数组。
字段（除 action 外均可选）：
  shot_no 镜号 | duration 时长 | size 景别 | angle 机位 | lens 焦段
  composition 构图 | movement 运镜 | lighting 光影 | color 调色
  action 画面描述 | connect 衔接
"""
import argparse
import json
import sys

ZH_TPL = (
    "{size}{angle}，{lens}。构图：{composition}。"
    "运镜：{movement}。光影：{lighting}。调色：{color}。"
    "画面：{action}。衔接：{connect}。"
)
EN_TPL = (
    "{size_en}, {angle_en}, {lens_en}. Composition: {composition_en}. "
    "Camera: {movement_en}. Lighting: {lighting_en}. Grade: {color_en}. "
    "Action: {action_en}."
)

# 常见中文词 -> 英文锚点，模型对英文机位词更敏感
EN_MAP = {
    "大远景": "extreme long shot",
    "远景": "long shot",
    "全身": "full shot",
    "中景": "medium shot",
    "中近景": "medium close-up",
    "特写": "close-up",
    "大特写": "extreme close-up",
    "平视": "eye-level angle",
    "低位仰拍": "low-angle shot",
    "极低仰拍": "extreme low angle",
    "高位俯拍": "high-angle shot",
    "顶视": "top-down overhead shot",
    "倾斜机位": "dutch angle",
    "推近": "slow push-in",
    "拉远": "pull-back",
    "环绕": "360-degree orbit",
    "跟拍": "tracking shot",
    "甩镜": "whip pan",
    "摇臂": "crane shot",
    "上升": "rising crane",
    "手持": "handheld",
    "固定": "static camera",
}


def pick_en(text):
    if not text:
        return ""
    hits = [v for k, v in EN_MAP.items() if k in text]
    return ", ".join(dict.fromkeys(hits)) or text


def build(shot, lang="zh"):
    d = {
        "size": shot.get("size", ""),
        "angle": shot.get("angle", ""),
        "lens": shot.get("lens", ""),
        "composition": shot.get("composition", ""),
        "movement": shot.get("movement", ""),
        "lighting": shot.get("lighting", ""),
        "color": shot.get("color", ""),
        "action": shot.get("action", ""),
        "connect": shot.get("connect", ""),
    }
    for k, v in d.items():
        if v is None:
            d[k] = ""
    d.update({
        "size_en": pick_en(d["size"]),
        "angle_en": pick_en(d["angle"]),
        "lens_en": pick_en(d["lens"]),
        "composition_en": d["composition"] or "centered, shallow depth of field",
        "movement_en": pick_en(d["movement"]),
        "lighting_en": d["lighting"] or "motivated side-back light, soft falloff",
        "color_en": d["color"] or "teal-orange, 35mm grain",
        "action_en": d["action"] or d["action"],
    })

    head = ""
    if shot.get("shot_no") or shot.get("duration"):
        head = "【{no}｜{dur}】\n".format(
            no=shot.get("shot_no", "-"), dur=shot.get("duration", "-"))

    out = []
    if lang in ("zh", "both"):
        out.append(ZH_TPL.format(**d).replace("。。", "。").replace("，。", "。"))
    if lang in ("en", "both"):
        out.append(EN_TPL.format(**d).replace(",.", ".").replace("..", "."))
    return head + "\n\n".join(out)


DEMO = [
    {
        "shot_no": "S01-03",
        "duration": "3s",
        "size": "中近景",
        "angle": "低位仰拍",
        "lens": "35mm，浅景深",
        "composition": "人物占画面右侧三分之一，左侧留出走廊纵深，前景一根立柱挡住左边缘",
        "movement": "起幅中近景，沿人物视线轴缓慢推近至面部特写，落幅停在眼睛，速度前慢后快",
        "lighting": "主光在人物左后方 45°，发丝勾出一圈亮边，面部正面留柔和阴影，背景比人脸暗一档",
        "color": "暗部压入冷青蓝，受光面保留琥珀橙，35mm 胶片颗粒",
        "action": "他本在系扣子，被画外的金属摩擦声打断，手停在第二颗扣子上，抬眼望向画外左侧",
        "connect": "接 S01-04，用他望向左的目光做主观视线转场",
    }
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="镜头字段文件")
    ap.add_argument("--lang", default="both", choices=["zh", "en", "both"])
    ap.add_argument("--demo", action="store_true", help="输出内置示例")
    a = ap.parse_args()

    if a.demo:
        data = DEMO
    elif a.json:
        with open(a.json, encoding="utf-8") as f:
            data = json.load(f)
    else:
        ap.print_help()
        return 1

    if isinstance(data, dict):
        data = [data]
    for i, shot in enumerate(data, 1):
        print(build(shot, a.lang))
        if i != len(data):
            print("-" * 48)
    return 0


if __name__ == "__main__":
    sys.exit(main())
