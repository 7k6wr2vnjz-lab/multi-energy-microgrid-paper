# Capacity planning of networked multi-energy microgrids with zonal risk limits for critical loads

**IJEPES 作者审阅稿 V29**　考虑关键负荷分区风险限额的互联多能微电网容量规划

本版以 V28 为基线（题名、摘要、关键词、引言与 6.3 标题保持一致），按外部审稿式评估完成 P0 合规清理与 P1 结构/定位修订，并补入两项不改变数值结果的理论与主文说明。模型、数据、求解结果与 V27/V28 完全相同，未重新求解；V27、V28 原样保留。本版仅英文稿，中文对照稿未同步更新。

| 文件 | 用途 |
| --- | --- |
| [英文稿](IJEPES_v29.pdf) · [可编辑稿](IJEPES_v29.docx) | 主稿（24 页 LibreOffice 渲染；10 图、7 表、69 文献） |
| [补充材料](IJEPES_v29_Supplement.pdf) · [可编辑稿](IJEPES_v29_Supplement.docx) | 补充方法、数据与结果（51 页 Word 版式） |
| [投稿材料](Ancillary/) | 投稿信、5 条亮点、图注、利益冲突声明（文件名带 v29） |
| [图件](Artwork/out/) | 重绘的 Fig. 1（PNG/PDF/SVG）与图形摘要；其余主图沿用 V27/V28 |
| [图 1 脚本与数据](Artwork/scripts/fig01.py) | 图例改为 Φ 预算记号后的重绘脚本与 `source_data/fig01.csv` |
| [核对与待确认](Review/Checks_v29.txt) | 文件一致性、页数/字符数校验与作者待确认清单 |

## 相对 V28 的改动

- **合规**：清除 Funding、Competing interest、Data availability、GenAI 声明与 Cover Letter 中的方括号占位；重写 GenAI 声明与 Fig. 2 图注的 Codex 披露（工具/版本/用途 + 作者复核）；补充材料封面题名同步；Data availability 改为“合理请求获取，录用后公开复现包”；**Funding/COI 为默认标准表述，须作者确认**。
- **结构/定位**：以 V28 文本为准，补回 §1.1 标题 `Resilience planning and critical load allocation`；Table 1 重做为四列研究定位表（研究对象/决策/局部服务处理/与本文区别）；§1.2 末尾加 roadmap。
- **符号与理论**：四个预算改记为 Φ_P、Φ_D、Φ_C、Φ_S，并注明与集合 A、储能容量 B、成本 C、停电集合 D 的区别；原 `Proposition 1a` 改为 `Lemma 1 (budget ordering)`，新增 `Remark 1` 给出 `Φ_D ≤ Φ_C ≤ nΦ_D`（三成员时静态分配溢价 ≤ 2Φ_D）；Fig. 1 图例重绘同步；补充材料 S42 同步，S34/S35 标题改为 V28 的描述式标题。
- **主文补充**：§3.3 增加 CU→CNY 年化校验（S2.1/S6：124.8 与 126.7 千元/年，代表日误差 2.3–2.4%）与 350/3 kg 锚日基准上限说明；§5.7 增加概率扰动稳健性（S23：297.1074–303.2561 CU，固定 GRAD 全过）；§6.3 增加电池年费减半后 100-event 结果（0→1,365.8 kWh，CHP 10,093.7→9,622.9 kW）；Table 3–7 与 Fig. 2 图注补齐 Peak ratio、Window、Blocks、Upper bound per MG、孤立场景等定义。
- **Limitations**：§6.4 改为 `Limitations and scope`，分样本/信息结构/线性化馈线与经济代理三段明确边界。
- **Highlights**：改为 V28 口径的 5 条（67/78/70/83/74 字符，含空格，均 ≤85），第 5 条用 “held-out feeder cases”。

## 作者待确认（提交前必须回答）

1. **Funding**：当前默认 “This research did not receive any specific grant…”；如有基金/项目号请替换。
2. **Competing interests**：当前默认 “no known competing financial interests…”；请确认。
3. **Data availability**：当前写 “available from the corresponding author upon reasonable request; replication package will be made publicly available upon acceptance”；如已有 Zenodo/机构库 DOI 请替换为公开链接。
4. **AI 图件**：当前声明假定全部数值图为脚本从归档数据生成，无早期 AI 生成插图保留；Fig. 2 的 Codex 图注与 §5.1 方法披露保留。请确认工具版本与无遗留旧图。
5. **作者信息**：作者顺序、两个单位、邮箱、CRediT、ORCID、全体作者同意投稿。
6. **APC**：IJEPES APC 约 USD 4,190，确认承担方。
7. **页数**：当前主稿 24 页（10 pt 双倍行距、含行号；含图表）高于指南“建议 ≤20 页双倍行距”；若需严格压缩，可将 Table 7 + Fig. 9 移入补充材料并压缩 §5.6，预计省约 2 页。

## 尚未完成的 P2（需要新计算/新理论，不在本版范围）

- 更真实/更大规模的多能配电算例（使电池/热泵/锅炉在参考价格下进入投资组合）以检验 zonal 诊断对投资决策的改变；
- 100 个投资事件的完整 AC/SOCP 校核或线性化误差界；
- 更强算法基准（monolithic vs Benders vs C&CG）或进一步弱化 §4 算法主张；
- `Φ_C > Φ_D` 的充要/充分条件或更紧的静态分配代价界。

建议：本版可先作为送审稿；若在 P2 补齐上述任两项，录用概率可从本轮估计的约 25–35% 提升到约 35–45%。
