# Multi-Energy Microgrid — 论文版本库

《面向关键负荷分区保障的互联多能微电网韧性规划》（张源凯，中国科学院大学工程科学学院）的稿件版本档案。

远端：<https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper>（private）

- 收录范围：**v1 → v25**（含 v13.1、v15.1、v21 最终 P0 修订、v22_P0、v24 P0 清理、v25 多事件/起始时刻/训练日重构）
  - v1–v15.1：Energy / AppliedEnergy 线，位于 `manuscript/`
  - v16–v25：IJEPES 投稿线，位于 `ijepes/v16` … `ijepes/v25`
- 版本方式：`main` 上按时间顺序每版一次 commit；v1–v15.1 使用既有 annotated tag；v16–v21 的既有 tag 指向 Release 提交，v22–v25 为快照 tag。所有快照均可在 `main` 树中查看。
- 配套产物：完整投稿包、图件包、复现包、审阅包按版本挂载在 **GitHub Releases**（v1–v25），文件级映射见 `ARTIFACTS_MANIFEST.md`。
- 仓库性质：**private**（未发表稿件）；原始文件仍留在 `~/Documents/Codex/...`、`~/Documents/Trae-CN/...`，未做移动或删除。

## 目录结构

```
README.md                 本文件
CHANGELOG.md              每版一行 + v16–v25 逐版改动摘要
MANIFEST.md               v1–v15 文件级映射 + v16–v25 快照来源映射
ARTIFACTS_MANIFEST.md     各版本配套产物 → GitHub Release 附件的完整映射
docs/WORKFLOW.md          分支 / tag / commit 规范
tools/                    v1–v15 历史重建脚本（保留作 provenance）
manuscript/               v1–v15.1：CN/EN 主稿、补充材料、Highlights（固定文件名）
ijepes/
  v16/ … v25/             IJEPES 投稿线每版快照：
                          - 主稿 IJEPES_vN*.docx / .pdf
                          - 补充材料 IJEPES_vN*_Supplement.pdf（v25 同时含 docx）
                          - Ancillary/（Highlights、Cover Letter、Figure Captions、Competing Interest）
                          - Figures/（正文图 PDF；v24、v25 为 10 图 + 图形摘要）
```

说明：v16 的补充材料位于 `ijepes/v16/Supplement/`；v17–v25 的补充材料 PDF 位于版本根目录（v25 同时含补充材料 docx）。补充材料 docx、完整投稿包（`*_Files.zip` / `*_Author_Review.zip` / `*_Submission.zip`）与复现包均挂在对应 Release，避免重复占用 git 历史。

## 版本线

| 范围 | 文件位置 | 说明 |
|---|---|---|
| v1–v15.1 | `manuscript/` | Energy / AppliedEnergy 线；中英文主稿 + 补充材料 + Highlights |
| v16–v24 | `ijepes/vN/` | IJEPES 投稿线；v19–v21 共享 v19 数值复现包；v22 定稿采用 `v22_P0`；v21 采用最终 P0 修订版；v24 含 2026-12-23 P0 清理 |
| v25 | `ijepes/v25/` | 按多事件/起始时刻/训练日新结果重构主线（Table 7、S35.2、S40–S41）；主稿 22 页、补充 49 页；保留 v24 不动 |
| 配套产物 | GitHub Releases | 每版完整包、图件、复现包、审阅/核对说明；详见 `ARTIFACTS_MANIFEST.md` |

## 常用操作

```bash
git tag -n1                                   # 列出全部版本及摘要
git switch --detach v24                       # 查看 v24 完整快照（只读，回到 main: git switch -）
git show v24 --stat                           # v24 那一版的改动清单
git diff v15.1 v24 --stat                     # 跨版本文件级对比
git restore --source=v22 -- ijepes/v22/IJEPES_v22_P0.docx   # 取回旧版文件
```

docx / pdf 为二进制，`git diff` 只显示大小变化；逐版文字改动见 `CHANGELOG.md` 的“IJEPES 投稿线逐版改动（v16–v25）”，完整产物见 Releases。

## 已知限制

- v1–v15 的逐版改动有据可查的是 v13 投稿评估与 v15 复审报告；更早版本只有文件级增量，CHANGELOG 未虚构描述。
- v16–v21 的既有 Release tag 指向归档提交，其稿件快照于 2026-12-23 补入 `main` 的 `ijepes/` 树；v22–v24 的 tag 指向对应快照提交。
- v21 快照采用最终 P0 修订版（AI 图注清理、作者单位确认、移除行号）；Release `v19-21` 保留 v19–v21 合并档案（含较早 v21 基线）。
- v22 快照采用 `v22_P0` 定稿（23 页可编辑重建）；更早的 24 页 v22 改写稿未单独入 main，其改动记录在 CHANGELOG。
- v24 快照包含 2026-12-23 的 P0 清理（删除图注/补充图注 AI 字样、Data availability、热负荷均值、术语统一、GenAI 声明）；原始 v24 上传包保留在本地备份 `~/Documents/Trae-CN/temp_20261223_02/paper_v24/IJEPES_v24_original_backup/`。
- v25 快照（2026-12-23）：新增多事件/起始时刻/训练日核查（Table 7、S35.2/Table S35c、S40、S41），并同步摘要、讨论、图注、Highlights、Cover Letter 与图形摘要。
- v26 文字改写草稿（基于 v24 的全文改写，尚未并入 v25 新结果）在分支 `draft/v26-text-rewrite` 的 `ijepes/v26_draft/`；未打 tag、未进 main；审稿报告在 `docs/reviews/`。
- 内部审阅单、待确认清单、构建目录与中间文件未上传；CHANGELOG 只保留可核查的版本级摘要。
