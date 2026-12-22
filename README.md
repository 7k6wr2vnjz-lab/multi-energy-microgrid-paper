# Multi-Energy Microgrid — 论文版本库

《面向关键负荷分区保障的互联多能微电网韧性规划》（张源凯，中国科学院大学工程科学学院）的稿件版本档案。

远端：<https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper>（private）

- 收录范围：**v1 → v15.1**（含 v13.1），中英文主稿 + 补充材料 + Highlights，共 17 个版本快照
- 版本方式：`main` 上按时间顺序每版一次 commit，每版一个 annotated tag（`v1` … `v15`、`v15.1`）；文件名固定去版本号，便于跨版本 `git diff` 文本
- 配套产物：图件包、复现包、投稿包、审阅包、评估报告等按版本挂载在 **GitHub Releases**（`v1` … `v21`，含 `v19-21`），文件级映射见 `ARTIFACTS_MANIFEST.md`；`v16`–`v21` 为 IJEPES 投稿线（其中 `v18` 为独立一版，`v19`–`v21` 为同一版本；正文以 Release 附件为准）
- 仓库性质：**private**（未发表稿件）；原始文件仍留在 `~/Documents/Codex/...` 未做任何移动或删除

## 目录结构

```
README.md                 本文件
CHANGELOG.md              每版一行：tag / 提交时间 / 变更摘要 / 文件数
MANIFEST.md               v1–v15 每个入库文件 → 原始文件路径的完整映射，以及 Release 说明
ARTIFACTS_MANIFEST.md     各版本配套产物 → GitHub Release 附件的完整映射
docs/WORKFLOW.md          后续版本的分支 / tag / commit 规范（改稿前先读）
tools/import_versions.py  v1–v15 历史重建脚本（保留作 provenance，已执行完毕）
manuscript/
  CN/                     Multi_Energy_Microgrid_Manuscript_CN.{docx,md,pdf}
  EN/                     Multi_Energy_Microgrid_Manuscript_EN.{docx,md,pdf}
                          Multi_Energy_Microgrid_Manuscript_EN_AppliedEnergy_Style.{docx,pdf}
                          Highlights.{txt,docx}
  supplement/             Multi_Energy_Microgrid_Supplement.{md,docx,pdf}
```

同一路径在不同版本下文件集合不同（如 v1–v5 无中文版，v14 无中文稿），`git checkout vN` 看到的是该版完整状态。

## 常用操作

```bash
git tag -n1                                   # 列出全部版本及摘要
git switch --detach v13                       # 查看 v13 完整快照（只读，回到 main: git switch -）
git diff v13 v15 -- manuscript/EN/Multi_Energy_Microgrid_Manuscript_EN.md   # 文本稿跨版对比
git show v15 --stat                           # v15 那一版的改动清单
git restore --source=v13 -- manuscript/EN/Multi_Energy_Microgrid_Manuscript_EN.md  # 取回旧版文本
```

docx / pdf 为二进制，`git diff` 只显示大小变化；正文级对比请用 `.md`。

## 已知限制

- 每版的 commit 时间取自源文件 mtime（最早的一个），`v1` 的提交作者沿用本机 git 配置（张源凯aa）。
- v1–v15 之间"改了什么"有据可查的是 v13 投稿评估（2026-12-19）与 v15 中文稿复审（2026-12-21）两份报告，见 `~/WorkBuddy/2026-12-19-02-58-32/交付/`；更早版本只有文件级增量，CHANGELOG 未虚构描述。
- 图包、复现包、审阅包、投稿 zip 未入库，已按版本挂载到 GitHub Releases，清单见 `ARTIFACTS_MANIFEST.md`。
- `v15.1` 为 v15 之后的标题/摘要/关键词修订版（源 `outputs/v15_revised/`）；`v16`–`v21` 为 IJEPES 投稿线（`v18` 与 `v19`–`v21` 为后续两版，其中 `v19`–`v21` 为同一版本，`v21` 为当前推荐稿），仅以 Release 附件形式归档，未并入 `main` 稿件树。
