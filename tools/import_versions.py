#!/usr/bin/env python3
"""Reconstruct the v1..v15 git history of the microgrid paper.

Reads the original manuscript files from their scattered locations, copies
them into a canonical layout under manuscript/, then creates one commit
per version (author/committer dates taken from the files' mtimes) and an
annotated tag per version.

Usage:
    python3 tools/import_versions.py --dry-run   # print the plan, touch nothing
    python3 tools/import_versions.py             # build the history
Idempotent guard: refuses to run if .git already exists.
"""
import os
import shutil
import subprocess
import sys
from datetime import datetime, timedelta

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

C16 = "/Users/a86133/Documents/Codex/2026-12-16/microgrid-paper-v2"
C17 = "/Users/a86133/Documents/Codex/2026-12-17/new-chat/outputs"

CN = "manuscript/CN"
EN = "manuscript/EN"
SUP = "manuscript/supplement"

MANU_CN = "Multi_Energy_Microgrid_Manuscript_CN"
MANU_EN = "Multi_Energy_Microgrid_Manuscript_EN"
SUPP = "Multi_Energy_Microgrid_Supplement"

# Each version: (tag, mode, summary, [(src, dest), ...])
# mode "full"  -> replace the whole manuscript/ tree with this version's files
# mode "patch" -> overwrite only the given files, keep the rest (v13.1)
VERSIONS = [
    ("v1", "full", "初版稿件入库（CN 修订稿、EN 稿，docx）", [
        (f"{C16}/work/v1/01_多能源微网容量规划_中文修订稿.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C16}/work/v1/02_Microgrid_Planning_English_Manuscript.docx", f"{EN}/{MANU_EN}.docx"),
    ]),
    ("v2", "full", "第二版中英文稿（docx）", [
        (f"{C16}/outputs/01_多能源微网容量规划_中文论文_v2.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C16}/outputs/02_Multi_Energy_Microgrid_Manuscript_v2.docx", f"{EN}/{MANU_EN}.docx"),
    ]),
    ("v3", "full", "英文主稿 v3（docx + pdf）", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v3.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v3.pdf", f"{EN}/{MANU_EN}.pdf"),
    ]),
    ("v4", "full", "英文主稿 v4（docx + pdf）", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v4.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v4.pdf", f"{EN}/{MANU_EN}.pdf"),
    ]),
    ("v5", "full", "英文主稿 v5（docx + pdf）", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v5.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v5.pdf", f"{EN}/{MANU_EN}.pdf"),
    ]),
    ("v6", "full", "英文主稿 v6（md/docx/pdf）+ 补充材料 v6（md/docx/pdf）", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v6.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v6.pdf", f"{EN}/{MANU_EN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v6.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v6.docx", f"{SUP}/{SUPP}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v6.pdf", f"{SUP}/{SUPP}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v6.md", f"{SUP}/{SUPP}.md"),
    ]),
    ("v7", "full", "中英文主稿 v7（CN: md/docx/pdf；EN: md/docx）", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v7_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v7_CN.pdf", f"{CN}/{MANU_CN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v7_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v7_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v7_EN.md", f"{EN}/{MANU_EN}.md"),
    ]),
    ("v8", "full", "中英文主稿 v8（md/docx）+ 补充材料 v8.md", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v8_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v8_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v8_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v8_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v8.md", f"{SUP}/{SUPP}.md"),
    ]),
    ("v9", "full", "中英文主稿 v9（md/docx）+ 补充材料 v9.md", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v9_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v9_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v9_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v9_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v9.md", f"{SUP}/{SUPP}.md"),
    ]),
    ("v10", "full", "中英文主稿 v10（md/docx/pdf）+ AppliedEnergy 版式 EN pdf + 补充材料 v10.md", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_CN.pdf", f"{CN}/{MANU_CN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_EN.pdf", f"{EN}/{MANU_EN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v10_AppliedEnergy_Style_EN.pdf", f"{EN}/{MANU_EN}_AppliedEnergy_Style.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v10.md", f"{SUP}/{SUPP}.md"),
    ]),
    ("v11", "full", "中英文主稿 v11（CN md/docx/pdf；EN md/docx）+ AppliedEnergy 版式 EN docx/pdf + 补充材料 v11.md", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_CN.pdf", f"{CN}/{MANU_CN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_AppliedEnergy_Style_EN.docx", f"{EN}/{MANU_EN}_AppliedEnergy_Style.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v11_AppliedEnergy_Style_EN.pdf", f"{EN}/{MANU_EN}_AppliedEnergy_Style.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v11.md", f"{SUP}/{SUPP}.md"),
    ]),
    ("v12", "full", "中英文主稿 v12（CN md/docx/pdf；EN md）+ AppliedEnergy 版式 EN docx/pdf + 补充材料 v12.md + Highlights", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v12_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v12_CN.pdf", f"{CN}/{MANU_CN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v12_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v12_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v12_AppliedEnergy_Style_EN.docx", f"{EN}/{MANU_EN}_AppliedEnergy_Style.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v12_AppliedEnergy_Style_EN.pdf", f"{EN}/{MANU_EN}_AppliedEnergy_Style.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v12.md", f"{SUP}/{SUPP}.md"),
        (f"{C17}/Highlights_v12.docx", f"{EN}/Highlights.docx"),
    ]),
    ("v13", "full", "中英文主稿 v13（md/docx/pdf）+ 补充材料 v13.md + Highlights", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_CN.pdf", f"{CN}/{MANU_CN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_CN.md", f"{CN}/{MANU_CN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_EN.pdf", f"{EN}/{MANU_EN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v13.md", f"{SUP}/{SUPP}.md"),
        (f"{C17}/Highlights_v13.docx", f"{EN}/Highlights.docx"),
    ]),
    ("v13.1", "patch", "v13 英文稿小版本（仅覆盖 EN docx/pdf，其余同 v13）", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_1_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v13_1_EN.pdf", f"{EN}/{MANU_EN}.pdf"),
    ]),
    ("v14", "full", "英文主稿 v14（md/docx/pdf）+ 补充材料 v14.md + Highlights", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v14_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v14_EN.pdf", f"{EN}/{MANU_EN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v14_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v14.md", f"{SUP}/{SUPP}.md"),
        (f"{C17}/Highlights_v14.txt", f"{EN}/Highlights.txt"),
    ]),
    ("v15", "full", "英文主稿 v15（md/docx/pdf）+ 中文稿 v15（docx/pdf）+ 补充材料 v15.md + Highlights；按 v13 评估意见重写摘要/引言/贡献结构，新增 rho* 判据、持续时间试验、价格与季节敏感性、AC 回代等", [
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v15_EN.docx", f"{EN}/{MANU_EN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v15_EN.pdf", f"{EN}/{MANU_EN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v15_EN.md", f"{EN}/{MANU_EN}.md"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v15_CN.docx", f"{CN}/{MANU_CN}.docx"),
        (f"{C17}/Multi_Energy_Microgrid_Manuscript_v15_CN.pdf", f"{CN}/{MANU_CN}.pdf"),
        (f"{C17}/Multi_Energy_Microgrid_Supplement_v15.md", f"{SUP}/{SUPP}.md"),
        (f"{C17}/Highlights_v15.txt", f"{EN}/Highlights.txt"),
    ]),
]

GITIGNORE = """.DS_Store
*.tmp
~$*
.~*
__pycache__/
.workbuddy/
"""

GITATTRIBUTES = """* -text
*.md text eol=lf
*.txt text eol=lf
*.docx binary
*.pdf binary
"""


def fmt_ts(ts):
    return datetime.fromtimestamp(ts).astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")[:-2] + ":" + datetime.fromtimestamp(ts).astimezone().strftime("%z")[-2:]


def run(cmd, date=None, check=True, cwd=REPO):
    env = os.environ.copy()
    if date:
        env["GIT_AUTHOR_DATE"] = date
        env["GIT_COMMITTER_DATE"] = date
    r = subprocess.run(cmd, cwd=cwd, env=env, text=True, capture_output=True)
    if check and r.returncode != 0:
        sys.stderr.write(f"FAILED: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}\n")
        sys.exit(1)
    return r


def version_time(files):
    """Version timestamp = earliest mtime among the version's source files
    (when that version started being produced). Keeps the timeline monotonic:
    a late re-export of one file (e.g. v9 CN docx touched on 12-19) must not
    push the whole version past later versions."""
    return min(os.path.getmtime(s) for s, _ in files)


def human_size(n):
    return f"{n/1024/1024:.1f} MB" if n >= 1024 * 1024 else f"{n/1024:.0f} KB"


def main():
    dry = "--dry-run" in sys.argv
    for tag, mode, summary, files in VERSIONS:
        ts = version_time(files)
        assert all(os.path.exists(s) for s, _ in files), f"{tag}: missing source"
    print(f"repo: {REPO}")
    for tag, mode, summary, files in VERSIONS:
        ts = version_time(files)
        total = sum(os.path.getsize(s) for s, _ in files)
        print(f"  {tag:<6} {fmt_ts(ts)}  {mode:<5} {len(files):>2} files {human_size(total):>8}  {summary[:60]}")
    if dry:
        return

    have_git = os.path.exists(os.path.join(REPO, ".git"))
    if have_git:
        existing = set(run(["git", "tag"]).stdout.split())
        if not existing:
            sys.exit("refusing: .git exists but no tags found; inspect repo manually")
    else:
        existing = set()
        run(["git", "init", "-b", "main", "-q"])
        with open(os.path.join(REPO, ".gitignore"), "w") as f:
            f.write(GITIGNORE)
        with open(os.path.join(REPO, ".gitattributes"), "w") as f:
            f.write(GITATTRIBUTES)

        # initial infra commit (30 min before v1)
        v1_ts = version_time(VERSIONS[0][3])
        init_date = fmt_ts(v1_ts - 1800)
        run(["git", "add", ".gitignore", ".gitattributes", "README.md", "docs", "tools", "CHANGELOG.md", "MANIFEST.md"])
        run(["git", "commit", "-q", "-m", "chore: 初始化论文版本仓库（导入工具、版本规范、README）"], date=init_date)

    ms = os.path.join(REPO, "manuscript")
    for tag, mode, summary, files in VERSIONS:
        if tag in existing:
            print(f"skip {tag} (already tagged)")
            continue
        ts = version_time(files)
        date = fmt_ts(ts)
        if mode == "full" and os.path.isdir(ms):
            shutil.rmtree(ms)
        for src, dest in files:
            d = os.path.join(REPO, dest)
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(src, d)
        run(["git", "add", "-A"])
        body = "\n".join(f"- {dest}  ({human_size(os.path.getsize(src))})" for src, dest in files)
        msg = f"[{date[:16].replace('T', ' ')}] {tag}：{summary}\n\n{body}"
        run(["git", "commit", "-q", "-m", msg], date=date)
        run(["git", "tag", "-a", tag, "-m", f"{tag}：{summary}"], date=date)
        print(f"committed + tagged {tag}")
    run(["git", "log", "--oneline", "--decorate"])


if __name__ == "__main__":
    main()
