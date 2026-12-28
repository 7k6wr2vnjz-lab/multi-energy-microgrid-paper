# IJEPES 修订稿 v27

本版重绘论文插图，改写英文稿、中文对照稿和补充材料。未改变求解模型、投资方案、场景、筛选阈值或原始数据。实验记录和求解复现环境沿用同一分支的 [v26/Replication](../v26/Replication/)。此目录供作者审阅，尚未向期刊提交。

## 阅读顺序

1. [英文主稿](IJEPES_v27.pdf) 第 4 页为图 2。可编辑文件是 [IJEPES_v27.docx](IJEPES_v27.docx)。
2. [中文对照稿](IJEPES_v27_CN.pdf) 供研究组核对方法、结论和术语。正式稿为英文。
3. [补充材料](IJEPES_v27_Supplement.pdf) 保留推导、复现实验、计算表与敏感性分析。
4. [Artwork/out](Artwork/out/) 含 10 张主图、13 张补图和图形摘要的矢量 PDF、可编辑文字 SVG 及 600 dpi PNG。Word 与阅读校样采用 PNG，编辑及单独交图优先采用矢量文件。
5. [Ancillary](Ancillary/) 含投稿信、亮点、图注和声明工作表。经费、利益冲突、作者贡献和全员批准、数据链接和分享条款、AI 使用记录仍需作者最终确认。请勿把核对表或待填稿直接提交。
6. [改动与验收](Review/改动与验收.md) 与 [检查记录](Review/Checks.txt) 提供核验结果。

## 复绘

使用已有的 Python 科研环境，从 Artwork 目录运行以下命令。优先使用 Arial 字体。无此字体时脚本会依次尝试 Liberation Sans 和 DejaVu Sans，换字体后请复查标签宽度。

```sh
MATPLOTLIBRC="$PWD/matplotlibrc" python -B scripts/run_all.py
MATPLOTLIBRC="$PWD/matplotlibrc" python -B scripts/fig02.py
```

第一行重绘全部图件，第二行只重绘图 2。脚本从 source_data 读取绘图数据，图 2 的设备位置、连线与能流由 fig02.py 按第 3 节模型绘制。extract_main.py 和 extract_supplement.py 仅记录数据整理流程，重新提取需要既有的研究档案及路径配置。history.csv 记录 S1 至 S12 所用历史图件的文件摘要。

## 文档复核

同级 v26 文件齐备时可用 python-docx 执行 Revision/revise.py。Revision/proof.py 调用 Pandoc 和 Typst 生成独立校样，需要把 V 环境变量设为 v27 绝对目录，设置可用的 pandoc 命令，选择可写的工作目录，校样中间文件保存在其上一级 proof27 中。Revision/checks.py 用 python-docx、Pillow、lxml 及 PyMuPDF 检查最终交付件。重建会更新当前版本文件，编辑过的稿件请另存。
