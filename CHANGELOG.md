# CHANGELOG

`main` 上的每一次提交对应一个版本，与 tag 一一对应；时间取该版最早源文件 mtime。

| Tag | 提交时间 | 变更摘要 |
|---|---|---|
| `v1` | 2026-12-16 16:07 | 初版稿件入库（CN 修订稿、EN 稿，docx）（2 个文件，1.4 MB） |
| `v2` | 2026-12-17 00:06 | 第二版中英文稿（docx）（2 个文件，1.7 MB） |
| `v3` | 2026-12-17 14:16 | 英文主稿 v3（docx + pdf）（2 个文件，8.8 MB） |
| `v4` | 2026-12-17 14:36 | 英文主稿 v4（docx + pdf）（2 个文件，11.4 MB） |
| `v5` | 2026-12-17 15:20 | 英文主稿 v5（docx + pdf）（2 个文件，14.9 MB） |
| `v6` | 2026-12-17 16:09 | 英文主稿 v6（md/docx/pdf）+ 补充材料 v6（md/docx/pdf）（6 个文件，24.4 MB） |
| `v7` | 2026-12-17 16:57 | 中英文主稿 v7（CN: md/docx/pdf；EN: md/docx）（5 个文件，14.4 MB） |
| `v8` | 2026-12-17 23:37 | 中英文主稿 v8（md/docx）+ 补充材料 v8.md（5 个文件，12.0 MB） |
| `v9` | 2026-12-18 01:26 | 中英文主稿 v9（md/docx）+ 补充材料 v9.md（5 个文件，12.7 MB） |
| `v10` | 2026-12-18 15:21 | 中英文主稿 v10（md/docx/pdf）+ AppliedEnergy 版式 EN pdf + 补充材料 v10.md（8 个文件，26.4 MB） |
| `v11` | 2026-12-19 01:59 | 中英文主稿 v11（CN md/docx/pdf；EN md/docx）+ AppliedEnergy 版式 EN docx/pdf + 补充材料 v11.md（8 个文件，29.9 MB） |
| `v12` | 2026-12-19 02:23 | 中英文主稿 v12（CN md/docx/pdf；EN md）+ AppliedEnergy 版式 EN docx/pdf + 补充材料 v12.md + Highlights（8 个文件，21.3 MB） |
| `v13` | 2026-12-19 02:51 | 中英文主稿 v13（md/docx/pdf）+ 补充材料 v13.md + Highlights（8 个文件，21.3 MB） |
| `v13.1` | 2026-12-20 12:54 | v13 英文稿小版本（仅覆盖 EN docx/pdf，其余同 v13）（2 个文件，9.0 MB） |
| `v14` | 2026-12-20 22:48 | 英文主稿 v14（md/docx/pdf）+ 补充材料 v14.md + Highlights（5 个文件，9.2 MB） |
| `v15` | 2026-12-21 01:08 | 英文主稿 v15（md/docx/pdf）+ 中文稿 v15（docx/pdf）+ 补充材料 v15.md + Highlights；按 v13 评估意见重写摘要/引言/贡献结构，新增 rho* 判据、持续时间试验、价格与季节敏感性、AC 回代等（7 个文件，18.3 MB） |
| `v15.1` | 2026-12-21 14:34 | 标题/摘要/关键词修订：EN 标题改为 Resilience planning of networked multi-energy microgrids with zonal critical load service constraints，摘要与关键词重写；CN 与补充材料同步（更新 6 个文件） |

## 说明

- `v13.1` 为 patch 提交：仅覆盖 `manuscript/EN/` 的 docx/pdf，其余文件保留 v13 状态。
- `v14` 不再随版附中文稿；`v15` 重新附中文稿（docx/pdf）。
- 各版文件采用固定入库文件名（去掉版本号后缀），可用 `git diff v13 v15 -- manuscript/EN/Multi_Energy_Microgrid_Manuscript_EN.md` 直接比文本。
- v1–v12 的逐版改动说明在原始材料中没有记录，此处只列文件级事实，不补写推测；有据可查的节点为 v13（投稿评估）与 v15（按评估意见重写摘要/引言/贡献结构，新增 ρ* 判据、持续时间试验、价格与季节敏感性、AC 回代等，见 v15 复审报告）。
