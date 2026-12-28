# Capacity planning of networked multi-energy microgrids with zonal risk limits for critical loads

**IJEPES 作者审阅稿 V28**　考虑关键负荷分区风险限额的互联多能微电网容量规划

本轮使用 V27 的数值、模型和实验结果，重写标题、摘要、关键词与引言，同步修改中英对照稿、补充材料、投稿信、亮点及图形摘要。V27 保留在同一分支。

| 文件 | 用途 |
| --- | --- |
| [英文稿](IJEPES_v28.pdf) · [可编辑稿](IJEPES_v28.docx) | 首页为题名、摘要、关键词和引言，第 2 页列出贡献 |
| [中文稿](IJEPES_v28_CN.pdf) · [可编辑稿](IJEPES_v28_CN.docx) | 研究组对照阅读 |
| [补充材料](IJEPES_v28_Supplement.pdf) · [可编辑稿](IJEPES_v28_Supplement.docx) | 补充方法、数据与结果 |
| [同刊样本与修改依据](Review/IJEPES_style_audit.pdf) · [题名清单](Review/IJEPES_titles.csv) | 供作者复核，不随论文提交 |
| [投稿材料](Ancillary/) · [图件](Artwork/out/) | 投稿信、五条亮点、声明工作表、图形摘要及独立图件 |
| [图表和文稿校验](Review/Checks.txt) · [摘要数值核验](Review/Front_checks.txt) | 原生公式、表格、引文、图件、标题和关键数字 |

## 复核方法

- 运行 Revision/titles.py 可从 Crossref 分别查询单复数题名，再按 DOI 合并。随附 CSV 是本次检索快照。元数据后续可能更新。统计范围为包含 microgrid 的期刊题名，包含综述。
- 同级目录需有 v27。使用 python-docx 运行 Revision/revise.py 重建文稿，之后将 V 设为 v28 目录绝对路径，用 Pandoc 和 Typst 运行 Revision/proof.py 生成校样。Revision/checks.py 和 Revision/validate_front.py 分别核对结构和数值。校样与 Word 分页可能不同。
- 在 Artwork 目录中用 MATPLOTLIBRC="$PWD/matplotlibrc" python -B scripts/run_all.py 重绘所有图件。复现实验沿用 [v26/Replication](../v26/Replication/)，未重新求解。本版 ZIP 不重复打包历史求解环境。
- 本稿尚未投稿。经费、利益冲突、作者贡献与全体作者确认、数据访问方式、AI 使用披露等事项仍待作者核准。
