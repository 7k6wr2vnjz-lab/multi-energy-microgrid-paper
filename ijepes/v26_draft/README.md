# v26 文字改写草稿（draft/v26-text-rewrite）

**状态：草稿；未定稿、未打 tag、未进 main。** 本目录位于分支 `draft/v26-text-rewrite`。

## 这是什么

2026-12-24 基于 **v24**（20 页、10 图、6 表、69 篇文献，数值对应 release 24）做的**全文文字改写**：重写摘要、引言与文献定位（新 Table 1、三问+四贡献）、加入 §3.5 Scope of the model 与 §3.3 的 CU 说明、把 6.4 Limitations 扩为 7 条、补符号定义与 0.72 h 预算说明、统一术语与拼写、按 Elsevier 模板修正 GenAI 声明标题并加 Funding 占位。

**未改动任何数值、结果、结论、图表数据与参考文献条目**（69 条顺序与编号不变）。公式重排为 (1)–(31)，v24 → v26 映射见 `IJEPES_v26_draft_修改说明.md` §4；补充材料不引用主稿公式编号，重排不影响其引用。

## 编号说明

本稿起草时名为 v25；归档时发现仓库已有 2026-12-23 的 **v25 快照**（`ijepes/v25/`，tag `v25`，含多事件/起始时刻/训练日新结果），故本稿改记为 **v26 文字改写草稿**（`draft/v26-text-rewrite`）。

## 文件

| 文件 | 内容 |
|---|---|
| `IJEPES_v26_draft_manuscript_EN.md` | 主稿全文（Markdown + LaTeX 公式；31 式、6 表、10 图注、Declarations、69 条文献） |
| `IJEPES_v26_draft_manuscript_EN.pdf` | 上稿渲染的 PDF（Chrome 打印，24 页，含 10 幅图；仅供阅读，非投稿排版） |
| `IJEPES_v26_draft_Ancillary.md` | Highlights（5 条，71–77 字符）、Cover Letter、Figure Captions、Competing Interest |
| `IJEPES_v26_draft_修改说明.md` | 逐条对照审稿清单（已解决 / 仍待作者）、公式编号映射、语言改动、待确认事项 |

审稿报告（v18–v24 版本审阅 + IJEPES 投稿信息核对 + 逐项修改清单）在 `docs/reviews/2026-12-24_IJEPES_review_v18-v24.md`。

## 尚未完成（需作者或新算例；不可编造）

1. **并入 v25 新结果**（Table 7、S35.2/Table S35c、S40–S41、S4 预充电）：本稿以 v24 为底，尚未吸收 v25 的多事件/起始时刻/训练日内容；合并后才是可定稿的 v26。
2. **Funding 事实**：稿中为占位符，须作者填写资助或"无资助"标准句。
3. **公开复现包**（P0-4）：当前 Data availability 仍为"合理请求"。
4. **新算例/算力**（P0-2、P0-3、P1-3、P1-4）：真实规模算例、AC 全事件复核、算法基线未做。
5. **新增近 5 年文献 8–12 篇**：未编引，待作者补。
6. **Word/PDF 定稿排版**：本 PDF 为阅读稿；投稿版需把本稿文字灌回 v24/v25 的 docx 公式对象并跑 `soffice` 校验。
