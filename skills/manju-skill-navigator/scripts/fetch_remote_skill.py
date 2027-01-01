#!/usr/bin/env python3
r"""本地缺失时，从 GitHub 取回远程技能。

用法（本机没有 python3 命令，一律用 py -3）：
  py -3 fetch_remote_skill.py --list                      列出索引（技能名 → 仓库）
  py -3 fetch_remote_skill.py --probe <名字>               只查本地有没有
  py -3 fetch_remote_skill.py --name <名字>                取回并打印 SKILL.md
  py -3 fetch_remote_skill.py --name <名字> --dest <目录>   取回并写入该目录（连同同目录文件）
  py -3 fetch_remote_skill.py --name <名字> --repo <仓库>   同名多版本时指定仓库
  py -3 fetch_remote_skill.py --name <名字> --all           连同 references 子目录一起取

设计约束：
- 只用标准库，不依赖 gh、git 或 token。仓库是公开的，raw 与 api 均可匿名访问。
- 先探本地，本地有就不联网。避免无谓请求与版本漂移。
- 套装类技能必须 --all 或整仓库 clone，只取 SKILL.md 会缺 references 与 scripts。
- 本包 13 个成员也在索引里（仓库同为 manju-drama-skills）。取回时把 --dest 指到
  .user_skills/<名> 并带 --all —— 它们是套装，只拿 SKILL.md 会缺 references。
- probe 只认"能加载的目录"（.user_skills、workspace\.skills）。Doubao\skills 不算，
  那里有但 .user_skills 没有，对 agent 依然等于没有，仍会去远端取。
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

OWNER = "YGtemple"

# 技能名 → 候选仓库（按优先级）。同名多版本时首个为推荐版本。
INDEX = {
    # 本包自带成员（在 YGtemple/manju-drama-skills 的 skills/<名>/ 下）
    "manju-drama-skills": ["manju-drama-skills"],
    "manju-skill-navigator": ["manju-drama-skills"],
    "manju-storyboard": ["manju-drama-skills"],
    "shot-language-director": ["manju-drama-skills"],
    "performance-prompt-director": ["manju-drama-skills"],
    "short-story-hitlab": ["manju-drama-skills"],
    "douyin-to-wechat-material": ["manju-drama-skills"],
    "skill-self-evolution": ["manju-drama-skills"],
    "manju-voice-director": ["manju-drama-skills"],
    "film-creation-workflow": ["manju-drama-skills"],
    "ai-storyboard-transitions": ["manju-drama-skills"],
    "manju-prompt-library": ["manju-drama-skills"],
    "kling-visual-design": ["manju-drama-skills"],
    # 漫剧老李套装（必须整仓库）
    "short-drama-director": ["manju-laoli-skill"],
    "sd-recon-engine": ["manju-laoli-skill"],
    "sd-script-engine": ["manju-laoli-skill"],
    "sd-asset-engine": ["manju-laoli-skill"],
    "sd-decision-engine": ["manju-laoli-skill"],
    "sd-storyboard-engine": ["manju-laoli-skill"],
    "sd-combat-engine": ["manju-laoli-skill"],
    "sd-xuanhuan-engine": ["manju-laoli-skill"],
    "sd-real-engine": ["manju-laoli-skill"],
    "sd-feed-engine": ["manju-laoli-skill"],
    "sd-qc-engine": ["manju-laoli-skill"],
    # 扬子影视（必须整仓库）
    "ai-film-router": ["ai-studio-yangzi"],
    "film-synopsis": ["ai-studio-yangzi"],
    "film-characters": ["ai-studio-yangzi"],
    "film-worldbuilding": ["ai-studio-yangzi"],
    "film-treatment": ["ai-studio-yangzi"],
    "film-screenplay": ["ai-studio-yangzi"],
    "film-lira-assets": ["ai-studio-yangzi"],
    "film-acting": ["ai-studio-yangzi"],
    "film-cinedance": ["ai-studio-yangzi"],
    "film-expert-bridge": ["ai-studio-yangzi"],
    "film-knowledge-bridge": ["ai-studio-yangzi"],
    # 视频技能合集
    "video-master-suite": ["video-skills-collection"],
    "video-generation-preferences": ["video-skills-collection"],
    "ai-drama-master-suite": ["ai-drama-master-suite", "video-skills-collection"],
    "drama-master": ["video-skills-collection"],
    "ai-drama-video-production": ["video-skills-collection"],
    "jimeng-studio": ["video-skills-collection"],
    "jimeng-short-drama-director": ["video-skills-collection"],
    "shortfilm-assembly-line": ["video-skills-collection"],
    "blockbuster-script-director": ["video-skills-collection"],
    "chinese-script-studio": ["video-skills-collection"],
    "script-asset-master": ["video-skills-collection"],
    "video-ref-image-master": ["video-skills-collection"],
    "drama-storyboard-director": ["drama-storyboard-director", "video-skills-collection"],
    "seedance-novel-storyboard": ["video-skills-collection"],
    "script-to-shot-engine": ["video-skills-collection"],
    "ai-drama-prompt-library": ["video-skills-collection"],
    "ai-story-vault": ["video-skills-collection"],
    "video-script-reverse": ["video-skills-collection"],
    "pure-code-animation": ["video-skills-collection"],
    "video-prompt-master": ["video-prompt-master", "video-skills-collection"],
    # 独立仓库
    "jianying-editor": ["jianying-editor-skill", "video-skills-collection"],
    "rea-video": ["rea-video"],
    "zm": ["zmcutskill"],
    "zm-talk-visual": ["zmcutskill"],
    "zm-promo-freedom": ["zmcutskill"],
}

# 需要整仓库才能工作的套装
SUITES = {"manju-laoli-skill", "ai-studio-yangzi"}

# api 不可用时按这些布局猜 raw 路径（相对仓库根）
DIR_CANDIDATES = ["{n}", "skills/{n}", "skills/{n}/{n}", "src/{n}", ".claude/skills/{n}", "plugins/{n}"]
# 目录名与技能名不一致的特例（中文目录）
DIR_ALIASES = {
    "chinese-script-studio": "skills/剧本创作工作室",
    "ai-drama-prompt-library": "skills/ai短剧漫剧提示词库",
}


def local_roots():
    """当前环境可能存放技能的所有目录。"""
    roots = []
    env = os.environ.get("DOUBAO_SKILL_ROOTS", "")
    if env:
        roots.extend(p for p in env.split(os.pathsep) if p)
    here = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.dirname(here)                 # .../manju-skill-navigator
    user_skills = os.path.dirname(skill_dir)          # .../.user_skills
    workspace = os.path.dirname(user_skills)          # .../workspace
    roots.extend([user_skills, os.path.join(workspace, ".skills")])
    seen, out = set(), []
    for r in roots:
        k = os.path.normcase(os.path.abspath(r))
        if k not in seen and os.path.isdir(r):
            seen.add(k)
            out.append(r)
    return out


def probe(name):
    """返回本地已存在的路径列表；空列表表示本地没有。"""
    hits = []
    for r in local_roots():
        p = os.path.join(r, name, "SKILL.md")
        if os.path.isfile(p):
            hits.append(os.path.join(r, name))
    return hits


def _get(url, timeout=20, retries=2):
    """带重试的 GET。404 直接抛，网络错误重试。"""
    last = None
    for i in range(retries + 1):
        req = urllib.request.Request(url, headers={"User-Agent": "manju-skill-navigator"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, OSError) as e:   # 含 IncompleteRead 与连接超时
            last = e
            if i < retries:
                time.sleep(1.5)
    raise last


def repo_tree(repo):
    """返回 (分支名, SKILL.md 路径列表)。

    不用 git/trees 接口：大仓库（zmcutskill 3000+ 文件）的递归树超过 1 MB，
    分块读取会中断。改用 contents 接口逐层列举，深度上限 3，足够覆盖
    `skills/<名>/SKILL.md`、`<名>/SKILL.md`、`skills/a/b/SKILL.md` 三种布局。
    """
    last = None
    for branch in ("main", "master"):
        try:
            _contents(repo, branch, "")          # 探分支是否可用
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 404:
                continue
            raise
        return branch, _walk_skills(repo, branch)
    raise SystemExit(f"取仓库树失败：{repo}（{last}）")


def _contents(repo, branch, path):
    url = f"https://api.github.com/repos/{OWNER}/{repo}/contents/{urllib.parse.quote(path)}?ref={branch}"
    data = json.loads(_get(url).decode("utf-8"))
    return data if isinstance(data, list) else [data]


def _walk_skills(repo, branch, max_depth=3, max_dirs=160):
    """广度优先找 SKILL.md，跳过明显的体积目录。"""
    skip = {".git", "node_modules", "assets", "asset", "audio", "sfx", "media", "dist", "build"}
    found, queue, dirs = [], [("", 0)], 0
    while queue:
        path, depth = queue.pop(0)
        try:
            items = _contents(repo, branch, path)
        except urllib.error.HTTPError:
            continue
        for it in items:
            name = it.get("name", "")
            if it.get("type") == "file" and name == "SKILL.md":
                found.append(it["path"])
            elif it.get("type") == "dir" and depth < max_depth and name not in skip and not name.startswith("."):
                dirs += 1
                if dirs <= max_dirs:
                    queue.append((it["path"], depth + 1))
    return found


def _dir_files(repo, branch, d, depth=1):
    """列出某目录下（含一层子目录）的全部文件路径，供 --all 使用。"""
    out = []
    try:
        items = _contents(repo, branch, d)
    except urllib.error.HTTPError:
        return out
    for it in items:
        if it.get("type") == "file":
            out.append(it["path"])
        elif it.get("type") == "dir" and depth > 0:
            out.extend(_dir_files(repo, branch, it["path"], depth - 1))
    return out


def find_skill_paths(repo, name):
    """在仓库里定位该技能的 SKILL.md，返回所在目录与同目录全部文件。"""
    branch, skill_paths = repo_tree(repo)
    matches = [p for p in skill_paths if p.rsplit("/", 2)[-2:-1] == [name]]
    if not matches:
        # 兜底：目录名与技能名不一致时（如中文目录「剧本创作工作室」），按 frontmatter name 匹配
        for p in skill_paths:
            try:
                head = _get(f"https://raw.githubusercontent.com/{OWNER}/{repo}/{branch}/{urllib.parse.quote(p)}", timeout=15).decode("utf-8", "replace")
            except urllib.error.URLError:
                continue
            if head.startswith("---") and f"\nname: {name}\n" in head[:800]:
                matches.append(p)
                break
    if not matches:
        raise SystemExit(f"仓库 {repo} 里没有名为 {name} 的技能。用 --list 看可用名字。")
    d = matches[0].rsplit("/", 1)[0] if "/" in matches[0] else ""
    siblings = _dir_files(repo, branch, d) if d else [matches[0]]
    return branch, d, siblings


def fetch(repo, name, dest=None, want_all=False):
    try:
        branch, d, files = find_skill_paths(repo, name)
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as e:
        # api.github.com 在部分网络下不通；raw 域名通常仍可用，改走直取
        print(f"[api 未命中] {type(e).__name__}，改用 raw 直取", file=sys.stderr)
        fetch_raw(repo, name, dest)
        return
    print(f"[定位] {OWNER}/{repo}@{branch} → {d}/  （目录下 {len(files)} 个文件）", file=sys.stderr)
    if not files:
        # 目录列不出文件，最常见是匿名 API 限额（60/h）用尽。此时不能"成功写入 0 个文件"，
        # 至少用 raw 把入口取回来，并明确告诉调用方 references 还缺。
        print(f"[警告] {d or '/'} 列不出文件（多半是 GitHub API 限额用尽），改走 raw 只取入口 SKILL.md", file=sys.stderr)
        _raw_one(repo, branch, f"{d}/SKILL.md" if d else "SKILL.md", dest)
        return
    if repo in SUITES:
        print(f"[提示] {repo} 是套装，建议整仓库 clone：git clone --depth 1 https://github.com/{OWNER}/{repo}.git", file=sys.stderr)
    targets = files if (want_all or dest) else [f"{d}/SKILL.md" if d else "SKILL.md"]
    got = []
    for p in targets:
        url = f"https://raw.githubusercontent.com/{OWNER}/{repo}/{branch}/{urllib.parse.quote(p)}"
        try:
            body = _get(url)
        except urllib.error.HTTPError as e:
            print(f"[跳过] {p}（HTTP {e.code}）", file=sys.stderr)
            continue
        if dest:
            rel = p[len(d) + 1:] if d else p
            out = os.path.join(dest, *rel.split("/"))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(body)
            got.append(out)
        else:
            sys.stdout.write(body.decode("utf-8", "replace"))
    if dest:
        print(f"[完成] 写入 {len(got)} 个文件到 {dest}", file=sys.stderr)


def fetch_raw(repo, name, dest=None):
    """不走 api，直接猜 raw 路径取 SKILL.md。只取入口，拿不到 references。"""
    dirs = []
    if name in DIR_ALIASES:
        dirs.append(DIR_ALIASES[name])
    dirs += [c.format(n=name) for c in DIR_CANDIDATES]
    for branch in ("main", "master"):
        for d in dirs:
            try:
                body = _get(_raw_url(repo, branch, f"{d}/SKILL.md"), timeout=12, retries=0)
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    continue
                raise
            except (urllib.error.URLError, OSError):
                continue
            print(f"[定位-raw] {OWNER}/{repo}@{branch} → {d}/", file=sys.stderr)
            if repo in SUITES:
                print(f"[提示] {repo} 是套装，强烈建议整仓库 clone", file=sys.stderr)
            if dest:
                os.makedirs(dest, exist_ok=True)
                out = os.path.join(dest, "SKILL.md")
                with open(out, "wb") as f:
                    f.write(body)
                print(f"[完成] {out}", file=sys.stderr)
            else:
                sys.stdout.write(body.decode("utf-8", "replace"))
            print("[提示] 只取到 SKILL.md；references 与 scripts 需整仓库 clone。", file=sys.stderr)
            return
    raise SystemExit(f"raw 也找不到 {name}（{repo}）。请整仓库 clone。")


def _raw_one(repo, branch, path, dest=None):
    """只取一个文件。API 不可用时的兜底，仅够拿到 SKILL.md。"""
    body = _get(_raw_url(repo, branch, path))
    if dest:
        os.makedirs(dest, exist_ok=True)
        out = os.path.join(dest, "SKILL.md")
        with open(out, "wb") as f:
            f.write(body)
        print(f"[完成] {out}（仅入口；references 与 scripts 未取，需 API 恢复后补 --all）", file=sys.stderr)
    else:
        sys.stdout.write(body.decode("utf-8", "replace"))


def _raw_url(repo, branch, path):
    return f"https://raw.githubusercontent.com/{OWNER}/{repo}/{branch}/{urllib.parse.quote(path)}"


def main():
    ap = argparse.ArgumentParser(description="本地缺失时从 GitHub 取回漫剧技能")
    ap.add_argument("--list", action="store_true", help="列出技能索引")
    ap.add_argument("--probe", metavar="NAME", help="只查本地是否存在")
    ap.add_argument("--name", help="技能名")
    ap.add_argument("--repo", help="指定仓库（同名多版本时）")
    ap.add_argument("--dest", help="写入目录；省略则打印到标准输出")
    ap.add_argument("--all", action="store_true", help="连同该技能目录下所有文件一起取")
    a = ap.parse_args()

    if a.list:
        for s in sorted(INDEX):
            print(f"{s:<32} {' / '.join(INDEX[s])}")
        return 0

    name = a.probe or a.name
    if not name:
        ap.print_help()
        return 2

    hits = probe(name)

    if a.probe:
        print(f"本地已有：{hits[0]}" if hits else "本地没有")
        return 0 if hits else 1

    if hits and not a.repo:
        print(f"[本地命中] {hits[0]}，不联网。要强制取远端版本请加 --repo。", file=sys.stderr)
        print(open(os.path.join(hits[0], "SKILL.md"), encoding="utf-8").read())
        return 0

    repos = [a.repo] if a.repo else INDEX.get(name, [])
    if not repos:
        raise SystemExit(f"索引里没有 {name}。用 --repo 指定仓库，或 --list 看已有条目。")
    for repo in repos:
        try:
            fetch(repo, name, a.dest, a.all)
            return 0
        except SystemExit as e:
            print(str(e), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
