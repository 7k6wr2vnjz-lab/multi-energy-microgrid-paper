# 改稿工作流（v16 起适用）

目标：每次改动有 commit 可查，每个发布版本有 tag 可回到，分支只用于"正在进行的修改任务"。

## 1. 分支约定

| 分支 | 用途 | 规则 |
|---|---|---|
| `main` | 定稿快照线 | 只接受已复核的合并，不直接在其上改稿；每个版本对应一个 tag |
| `draft/<vN>-<主题>` | 下一版修改（如 `draft/v16-abstract-rewrite`、`draft/v16-figs`） | 从 `main` 拉出，小步提交，可随时 push 备份 |
| `fix/<主题>` | 已发布版本的勘误（错字、数字、引用） | 从对应 tag 拉出，合并后按小版本号 `vN.1` 打 tag |

一个主题一条分支；不要用分支名存放"版本"（版本一律用 tag）。

## 2. 开一版新稿（示例：v16）

```bash
git switch main && git pull
git switch -c draft/v16-<主题>
# 编辑 manuscript/EN/Multi_Energy_Microgrid_Manuscript_EN.md（固定文件名，不要加 v16 后缀）
git add manuscript/EN/Multi_Energy_Microgrid_Manuscript_EN.md
git commit -m "[2026-12-23 10:00] docs(EN): 重写摘要与引言贡献段"
git push -u origin draft/v16-<主题>

# 定稿：合回 main 并打 tag
git switch main && git pull
git merge --no-ff draft/v16-<主题>
git tag -a v16 -m "v16：摘要/引言重写，新增 …"
git push origin main --tags
```

## 3. Commit 信息格式

首行：`[YYYY-MM-DD HH:MM] <type>(<scope>): <摘要，≤50 字>`

- type：`docs`（正文/补充材料内容改动）、`fix`（勘误、数字纠正）、`feat`（新增章节/图表/算例）、`style`（仅排版格式）、`chore`（仓库结构、工具）
- scope：`CN` / `EN` / `supp` / `figs` / `repo`
- body 写"为什么改 + 改了什么"，涉及数值给出处（如"与表 5 对齐，300.4590 CU"）

## 4. 文件放置

- 正文：`manuscript/CN/`、`manuscript/EN/`，文件名固定（不含 vN）；PDF 与 docx 同步更新
- 补充材料：`manuscript/supplement/`
- Highlights：`manuscript/EN/Highlights.txt`（或 docx）
- 图件源文件/数据：不入本仓库；需要归档时挂 GitHub Release 附件（tag 已存在，直接在该 Release 上传 zip）
- 禁止入库：`.DS_Store`、`~$*.docx`、`.~*`、审阅副本（`*_Review_Copy.*`）、重复导出包

## 5. 版本号

- 主序列 `vN`：实质性改稿后发布
- 小版本 `vN.1`：错误修正或仅格式调整，`git tag -a v16.1`
- 里程碑可另加语义化 tag（如投稿日 `submitted-ijepes-20270105`），与 `vN` 共存

## 6. 回退与取回

```bash
git switch --detach v13        # 看整版快照；看完 git switch -
git diff v13 v15 -- manuscript/EN/*.md
git restore --source=v13 -- manuscript/EN/Multi_Energy_Microgrid_Manuscript_EN.md
git revert <commit>            # 撤销 main 上某次改动
```
