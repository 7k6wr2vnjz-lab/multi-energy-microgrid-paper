# IJEPES 投稿前审稿报告：v18–v24 版本审阅、期刊核对与修改清单

- 审阅日期：2026-12-24
- 审阅对象：`https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper`（private；本地克隆 main @ `443701e`，2026-12-23 16:00 最后一次提交）
- 审阅范围：v18（2026-12-22）至 v24（2026-12-23）共 7 个版本（v18、v19、v20、v21、v22_P0、v23、v24）的主稿 PDF、补充材料 PDF、v24 附件（Cover Letter / Highlights / Competing Interest / Figure Captions）及 v24 docx；CHANGELOG、README、ARTIFACTS_MANIFEST 只作版本记录核对。
- **未做**：未接触 GitHub Releases 中的投稿包/复现包（仓库内无这些资产），**未运行任何作者代码或复算任何数字**；所有数值判断均为文内一致性与跨版本一致性抽检。
- 本轮**不改任何稿件文件**；修改按本报告第 6 节逐项批准后执行。

---

## 0. 结论（先看这一段）

| 项目 | 结论 |
|---|---|
| 期刊匹配度 | **较高（7.5/10）**：主题落在 IJEPES 第 2/4/9 方向（规划、微电网、韧性建模、多能系统）；但 6–8 kW 日模型 + 基准成本单位"CU"的写法有触碰"local/building level 或 techno-economic analysis 属 out of scope"红线的风险，需改框架 |
| 审稿结论（IJEPES reviewer 视角） | **Major Revision（大修后再审）**；**当前 v24 不具备直接录用条件**，但也不属于"不具备送审价值/直接拒稿"的档次 |
| 录用概率区间 | **按 v24 原样投稿：约 15%–25%**；**认真完成 P0+P1 重大修改并经二审后：约 45%–60%**；仅做细节修改（P2）不会超过 20% |
| 最关键的 3 条理由 | ① 理论增量偏薄且文献定位不足（P0-1）；② 核心定量结论来自 6–8 kW 合成日模型与单一 72 h 人工馈线场景（P0-2）；③ 验证链有"事后调参"痕迹且不可独立复现（P0-3/P0-4） |
| 值得肯定 | 问题意识清楚（总量达标 ≠ 存在同时满足所有分区限额的调度）、命题推导与数值自洽、补充材料与敏感性覆盖远超同档稿件、合规件齐全度高 |

---

## 1. 版本审阅（v18 → v24）

### 1.1 逐版核对表（以仓库 main 树实际文件为准）

| 版本 | 提交日期 | 主稿页数 | 补充页数 | 相对上一版的实质变化 | 审阅判断 |
|---|---|---|---|---|---|
| v18 | 2026-12-22 15:48 | 22 | 44 | 按"分区服务能否同时达标"重写主线；新增 4×4 交叉调度（4,832 次）；1.053 kW 选址对照；平衡 AC 复核；图 11；主稿 22 页；65 篇文献、11 图 | 骨架成立；但 11 处图注含"ChatGPT assisted…"、GenAI 声明过宽、无 CRediT、行号未删、作者单位待确认 |
| v19 | 2026-12-22 16:32 | 23 | 47 | 48 h 交叉回放扩到 36/48/60/66 h（64 组）+16 个硬约束可行性；S34–S36（逐区风险、0.4819826 kW 最小选址增量、价格敏感性）；选址叙述从"1.053 kW 固定增量"改为"最小需求增量" | 数值证据更硬；但新结果（0.482 kW、60 h 阈值）与摘要/主线整合不完整 |
| v20 | 2026-12-22 16:59 | 23 | 47 | 仅表达、图注、作者页与附件修订；计算结果沿用 v19（5.2 规划/留出约束活跃度、5.3 +1.6283 CU、5.4 分区额度 vs 实际失供、5.7 容量再分配） | 编辑性提升，无科学变化 |
| v21 | 2026-12-22 18:08 | 23 | 47 | P0 合规：删主稿 11 条 + 补充 12 条图注 AI 字样；按 Elsevier 模板重写 GenAI 声明；补 CRediT；统一数据声明版本号；Cover Letter 补 scope 与全体作者确认；朱建明单位改为 b（应急管理科学与工程学院）；移除行号 | 合规基本达标；**Funding/致谢仍缺**（沿袭至 v24） |
| v22（v22_P0） | 2026-12-22 22:12 | 23 | 47 | P0+P1 重写：摘要重写；引言补 gap/主题综述/贡献映射/区别段/roadmap；正文改常规学术英语；新增 6.4 Limitations；Cover Letter 改 Dear Editor-in-Chief 并加 scope 段；GenAI 声明收紧为"plotting scripts for some figures"；以 v21 可编辑公式/图表重建定稿，无新增实验 | 可读性与结构明显改善；方法学缺陷未动 |
| v23 | 2026-12-23 11:11 | 22 | 47 | 55 处文字修改（42 压缩 / 11 改写 / 2 删除，另 21 处保留）；摘要 216→189 词；主线改为"存在总量达标调度 ≠ 存在同时满足所有分区限额的调度"；结果/引文/署名未改 | 主线最清楚的一版；但"压缩"开始把正文压到语义断续 |
| v24 | 2026-12-23 14:47 | **20** | **48** | 摘要 196 词；主文 23→20 页；10 图 6 表 69 文献；补充 S1–S39（A1–A5）。新增 **S37**（全量 ×100 缩放）、**S38**（1–35 h 补算 + 36–66 h 扫描，得 38→39 h 首破、39–52 h masked、52 h GRAD 0.98670、53 h 四级全超总量）、**S39**（原主稿 Fig 8 储能时序移入补充，改 Fig S13）；新增文献 14/15/46/47/66–68；图 8/9/10 重排；P0 清理（删主稿 10 条 + 补充 13 条图注 AI 字样、Data availability 修订、热负荷均值 5.41/6.01/6.61 kW、术语统一、GenAI 声明统一） | **当前最成熟版本**；但正文过度压缩、Funding 缺失、核心缺陷自 v18 延续 |

> 核对方式：对 v18–v24 的 PDF 逐版抽取文本比对章节标题、摘要字数（脚本口径）、图/表/文献计数、关键词命中（`1.053`/`0.482`/`52 h`/`6.4 Limitations` 等）。v24：20 页、10 图、6 表、69 条文献，与 CHANGELOG 一致；摘要按 CHANGELOG 口径 196 词，脚本分词口径 197 词（分词差异，非问题）。

### 1.2 最新版 v24 相对 v18 的主要变化（8 条）

1. **选址结论改写**：v18 用"1.053 kW 固定增量（三址对照）"；v19 起改为"满足等额限额的最小 CHP 输入增量 0.4819826 kW（电 0.169 kW = 本地均荷 7 kW 的 2.41%）"，并配三址 5 档 × 302 日对照（S35，4,832 次调度）。摘要、结论、Fig 6 同步。
2. **时长阈值成为主结果**：v18 只有 48 h 单点 + 60 h 一句；v24 用 S38（36–66 h 主扫描 496 次 + 1–35 h 补算 175 次 + 63 次硬约束复核）给出 **39 h 首破 → 52 h 仍达标 → 53 h 四套投资全部超总量**，并写入摘要、Highlights、Cover Letter、结论（v19 时期的"60 h 全超"已被更细扫描修正为 53 h）。摘要里对应的旧说法与 60 h 数值在 v24 主稿中已不存在。
3. **新增验证**：S37 全量 ×100 缩放（目标 300.4590→30,045.9017 CU；CHP 增量 0.4820→48.1983 kW；15 个容量回折偏差 <10⁻¹⁰）。
4. **结构调整**：原 v18 §5.5"Storage chronology and interruption length"（原 Fig 8）移入补充 S39/Fig S13；原 Fig 11（cross-policy + priority）合并为 v24 Fig 10；正文 22→20 页、图 11→10、表 6 张；文献 65→69（新增 14/15/46/47/66–68）；补充 S1–S33 → S1–S39。
5. **主线改写**：v22/v23 把 v18 的"分区服务能否同时达标"改写为"**存在总量达标调度 ≠ 存在同时满足所有分区限额的调度**"；引言按 gap→问题→贡献→roadmap 重组；新增 6.4 Limitations。
6. **合规清理**：v21/v24 删除主稿与补充图注中的 AI 字样；GenAI 声明改为 Elsevier 模板（但标题仍用 "in the writing process"，模板为 "in the manuscript preparation process"）；补 CRediT；统一 Data availability 版本为 release 24；修正第二单位；移除行号；补热负荷均值。
7. **摘要多次重写**：v18（218 词，脚本口径，下同）→ v22（218）→ v23（192）→ v24（197）；数字从"1.053 kW"换成"2.41%"，并纳入 39/52/53 h。
8. **删除 Nomenclature 区块**：v18 在图 1 后有 Nomenclature 段，v24 已无（只在 1.2 后留一句"ENS denotes…"残句），符号说明改由正文算式与补充 A1 承担。

### 1.3 跨版本未解决的遗留（v18 与 v24 一致存在）

- 6–8 kW 日模型、2 kWh 限额、"CU"基准成本单位、单一 72 h 馈线场景（单一起始时刻、单一气象轨迹、热负荷由余弦公式合成）——v18 即如此，v24 未改，只加了一句 6.4 Limitations。
- Data availability 均为"available from the corresponding author on reasonable request"；未公开持久化仓库。
- 全文（v18–v24 docx/PDF）均无 Funding/Acknowledgements 段。
- 文献定位始终单薄（v18 65 篇 → v24 69 篇；引言综述段仅 ~15 句、无对照性评述）。

---

## 2. IJEPES 最新投稿信息（核对截至 2026-12-24）

> 说明：以下"官方"指 Elsevier 官网期刊页与 ScienceDirect 的 Guide for Authors（可访问，2026-12-24）；"第三方"指 DOAJ、JournalPlexus、OAJ、Scraiber、LetPub 等二手汇总，**可信度低于官方**，已逐条标注。**注意：搜索引擎首条 `ijepes.org`（ISSN 3006-2004，Warwick Evans Publishing）是同名/缩写混淆的另一本刊，与 Elsevier IJEPES 无关，切勿投错。**

### 2.1 基本信息（官方，[J-1]）

| 项 | 内容 |
|---|---|
| 刊名/ISSN | International Journal of Electrical Power & Energy Systems；ISSN 0142-0615，e-ISSN 1879-3517；Elsevier（英国），月刊 |
| 主编 | Junbo Zhao（Dartmouth College） |
| 影响因子 / CiteScore | **5.3 / 12.6**（期刊页 2026-12-24 显示） |
| 出版模式 | **Open Access（完全 OA）**，APC **USD 4,190**（不含税；机构协议可减免） |
| 官方时效指标（滚动） | Submission to first decision **11 天**；Submission to decision after review **58 天**；Submission to acceptance **143 天**；Acceptance to online publication **10 天** |
| 年均发文量 | ~977–1,044 篇/年（第三方，LetPub/PeakRef/OpenAlex，供参考） |

### 2.2 收稿范围与"准入门槛"（官方，[J-1]）

- **总纲**：发表"高质量、原创"研究，推进当代与未来电力/能源系统的建模、分析、规划、运行、控制、优化、保护与信息物理融合；聚焦输配电网、交直流混合、电力电子、分布式与自治能源系统、可再生并网、电气化及数据/计算工具，服务于安全、可靠、韧性、灵活、可持续的电网。
- **明确点名欢迎的方向（与本稿相关）**：第 2 方向"Power System Planning"（随机/鲁棒/机会约束规划、高不确定性与极端事件下的规划、综合系统规划）；第 4 方向"Smart Grids, Microgrids, DERs Grid Integration…"（微电网建模、优化、控制与保护；自愈与韧性电网新概念）；第 9 方向"Modeling and Reliability of Future Energy Systems"（综合能源系统、可靠性与风险建模、极端天气与故障场景的韧性建模、多能系统与部门耦合）。
- **官方 out-of-scope 提示（原文要点）**：
  - "The journal focuses on **system-level challenges not individual component levels**"；
  - 组件级 PV/风电/储能属 out of scope（其与电网的集成/互作在范围内）；
  - **Techno-Economic analysis is out of scope**（更适合 Applied Energy / ECM）；
  - 只做到 local building level、EV/充电桩或局部 DER、而不考虑与电力系统互作的属 out of scope；
  - local renewable energy system design and optimization 属 out of scope；energy conversion/generation、机械部件属 out of scope。
- **准入门槛（编辑初筛判定项）**：主题落在上述方向（system-level）；原创与新颖性；方法/结果质量达到送外审水准；格式与伦理合规（Highlights 必交、GenAI 声明必交等）。Guide 未给出量化录用门槛或影响因子门槛。

### 2.3 文章类型与格式要求（官方 [J-2] + 第三方摘要 [J-6]）

| 项 | 要求 | 来源/可信度 |
|---|---|---|
| 原创研究论文长度 | **preferably ≤ 20 页双倍行距手稿页（含图表）** | 官方 [J-2] 原文 |
| Short communication | ≤ 10 页双倍行距（含图表） | 官方 [J-2] |
| 综述 | 仅邀请/主编批准 | 官方 [J-2] |
| 摘要 | 上限 **250 词** | 第三方对 Guide 的转摘 [J-6]，中置信度（官方页面文本未完整渲染出该数字） |
| 关键词 | 本稿 6 个；官方未在可见文本给出上限 | [J-2] |
| Highlights | **投稿时必须提供**；本稿 5 条、69–80 字符/条，合规（Elsevier 惯例 3–5 条、≤85 字符） | 官方 [J-2] + 行业惯例 |
| Graphical abstract | 鼓励/随稿（本稿 Cover Letter 与图注清单均已列） | [J-2] |
| 参考文献 | Elsevier 数字顺序制（本稿为 "Author. Title. Journal Year;Vol:Pages. DOI" 格式，基本合规） | [J-2] |
| 语言 | 美式或英式英语任选，**不得混用** | 官方 [J-2] |
| 其他 | 可编辑源文件（Word/LaTeX）用于生产；公式、表、图、补充材料各有专门条款 | [J-2] |

### 2.4 原创性 / 伦理要求（官方 [J-2]）

- **Submission declaration**：未在其他处发表（预印本、摘要、报告、学位论文、注册报告除外）；**不在其他期刊审稿中**；所有作者批准；录用后未经许可不得以同形式他处发表；期刊会用筛查工具核查（含查重）。
- **Authorship**：所有作者满足"实质贡献 + 起草/修订 + 终审批准"，且对全文负责。
- **Declaration of competing interests**：必交。
- **Funding sources**：须列资助来源（无资助须写明"No specific grant…"）。
- **Declaration of generative AI use**：必须声明；使用指定句式（"During the preparation of this work the author(s) used [TOOL] to [REASON]…take(s) full responsibility…"）；AI 不得列为作者；**另有"Generative AI and figures, images and other artwork"专门条款**（图像类另有约束）。
- **Research data**：鼓励公开数据/代码并给出 Data availability 声明；可"合理请求"获取，但审稿与读者可据此质疑可复现性。
- **CRediT**：作者贡献分类必须提供。
- 其他：预印本允许（Elsevier 分享政策）；一稿多投/重复发表禁止；申诉每稿仅一次。

### 2.5 审稿流程与周期（官方 [J-1] + 第三方）

- **单匿名审稿（single anonymized）**：编辑初筛→通常**至少 2 名**审稿人独立评审→编辑决定（第三方 DOAJ/JournalPlexus/OAJ 一致；官方 Guide 的 Peer review 段可见编辑回避条款与申诉条款）。
- **编辑初筛**后不符范围或质量不达标可直接拒（desk reject）。
- **第三方周期数据**：DOAJ：投稿到发表平均 **22 周**；JournalPlexus：录用率 **31%**、投稿到修改后决定 186 天（与官方 58 天口径冲突，忽略）；OAJ：录用率 **31%（2024）**；LetPub：平均审稿约 **3.0 个月**（2026-11 口径）；PeakRef：Review time 124 天、投稿到录用 165 天；CrushSci 采样 34 篇：录用周期中位数 122.5 天。**第三方数据仅供参考、彼此冲突**。
- **本稿时间预算**：按官方滚动中位数，送审→一审意见 ≈ 2 个月，投稿→录用 ≈ 5 个月；若大修一轮，整体约 6–8 个月。

### 2.6 本稿（v24）对表核对

| 检查项 | 状态 | 说明 |
|---|---|---|
| 主稿 ≤20 页双倍行距 | ✅ 刚好 20 页（PDF 口径） | 无余量；任何加页都会超指引 |
| 摘要 ≤250 词 | ✅ ~196 词 | 偏短且数字密度过高（见 P1-8） |
| Highlights 必交、≤85 字符 | ✅ 5 条、69–80 字符 | 第 2 条 "graded" 与 GRAD 规则撞名（见 D-13） |
| 关键词 | ✅ 6 个 | — |
| Graphical abstract | ✅（Cover Letter/图注清单列明） | — |
| CRediT | ✅ | — |
| Competing interests | ✅ | — |
| GenAI 声明 | ⚠️ 有，但小标题写 "in the writing process"，模板为 "in the manuscript preparation process" | 见 D-11；另需与历史版本表述一致性自查 |
| 数据可用性声明 | ⚠️ 有，但仅"合理请求" | 见 P0-4 |
| Funding 声明 | ❌ **全文无 Funding/Acknowledgements 段** | 见 D-12 |
| 双盲/单盲 | 单匿名（作者信息保留在稿内） | 符合期刊 |
| 重复发表/预印本 | Cover Letter 声明"未发表、未一稿多投、无预印本" | 与本仓库 private 状态一致 |

### 2.7 信息来源清单

- **[J-1]** Elsevier 期刊主页（About the journal / Aims & Scope / 指标 / APC / 时效）：https://www.elsevier.com/journals/international-journal-of-electrical-power-energy-systems/0142-0615/order-journal —— 访问于 2026-12-24。
- **[J-2]** IJEPES Guide for Authors（Elsevier/ScienceDirect）：https://www.elsevier.com/journals/international-journal-of-electrical-power-energy-systems/0142-0615/guide-for-authors —— 访问于 2026-12-24。
- **[J-3]** DOAJ 记录（单匿名审稿、22 周、APC 4,190 USD、2024 起 OA）：https://doaj.org/toc/681795afbe8b490db8baaeb4911be539 —— 访问于 2026-12-24，第三方。
- **[J-4]** JournalPlexus 期刊档案（录用率 31%、单匿名审稿）：https://journalplexus.com/journal/international-journal-of-electrical-power-energy-systems —— 访问于 2026-12-24，第三方。
- **[J-5]** OAJ 中文期刊库条目（录用率 31% (2024)、single-blind）：oaj.com.cn（重定向页）—— 访问于 2026-12-24，第三方。
- **[J-6]** Scraiber 作者指南摘要（摘要 250 词、20 页）：https://scraiber.com/journals/international-journal-of-electrical-power-energy-systems —— 第三方对 Guide 的二次转摘。
- **[J-7]** LetPub 期刊页（审稿约 3 个月、JCR Q1 82/369）：https://www.letpub.com/journal-selector/journal/3722 —— 第三方。
- **[R-1]** 仓库 README.md / CHANGELOG.md / ARTIFACTS_MANIFEST.md（本地克隆 commit `443701e`）与 tags v18–v24。

---

## 3. 期刊匹配度（IJEPES 口径）

- **主题契合（强）**：规划（第 2 方向）+ 微电网/多能/韧性（第 4、9 方向）+ 配电网（123 节点馈线）——都在官方 topic list 内；"zonal critical load service" 属于 resilience modeling / planning under extreme events 的正当子问题。
- **系统层级（需修正）**：官方明确"system-level not component-level"、且"只到建筑/局部 DER 层面、不考虑与电力系统互动的论文 out of scope"。本稿 §5.2–5.3 的"三微网 6–8 kW、2 kWh 限额、CU 成本单位"足以让初筛编辑质疑是否属于局部系统设计；§5.4 的"$9.87/f 盈亏平衡"读起来像 techno-economic analysis（官方明列 out of scope）。**对策**：摘要/引言/§5.1 首段把daily benchmark定位为"数值验证示例（illustrative）"，把"配电系统规划"作为主叙事；经济盈亏平衡只留补充或降为一句。
- **与近年该刊同主题论文的关系**：已引 [10]（IJEPES 2025, 171:110989）、[41]–[45]（IJEPES 2025–2026 共 5 篇）说明作者有意对标 IJEPES 近作；但**没有逐篇对比**，这对"为什么值得 IJEPES 读者读"不利。
- **结论**：匹配度 7.5/10；**因范围文案失误而被 desk reject 的风险约 10–15%**，可通过重写定位消除。

---

## 4. 审稿意见（IJEPES 审稿人视角，极度客观）

### 4.1 五维评分（10 分制，审稿人个人尺度）

| 维度 | 分数 | 判断 |
|---|---|---|
| 创新性 | **5.5–6** | 问题框架（"总量达标 ≠ 分区可同时达标"）是干净的，但理论工具（CVaR 次可加性 + 同一可行集上的两个标准优化）近乎定义性推演；"masked failure" 是已知现象的命名；筛选界（Prop. 2/3）是容量充裕性界的自然变体。相对 IJEPES 2025–2026 的规划/韧性论文，方法增量偏小，靠"诚实、系统化的诊断与阈值刻画"取胜 |
| 技术严谨性 | **7.5** | 命题 1–3 的证明基本正确（抽检 Eq.(4)/Eq.(5)/Eq.(9)/Eq.(25)/Prop.3 均可验证）；LP 建模细节（储能、备用、爬坡、电压线性化）规范；但大量简化（固定线损系数、平衡 DistFlow、确定性事件、完美预知）未被充分论证 |
| 结果可信度 | **6** | 文内自洽性抽检**未发现算错**：Table 4/5/6、5.2–5.8 的关键数字可对账（如 1.316 kWh = 1.957×(1/15)/0.1 + 1.304；0.641%、185.54/504.07、8.4%/19.0%、1.6283 CU 等）；但外部效度弱：6–8 kW 合成日模型、单一天气/起始时刻的 53 h 阈值、无概率事件、事后 AC 调带 |
| 论证完整性 | **7** | 补充 48 页、S1–S39 + A1–A5、4,832/6,040 次回放、±50% 价格/热量敏感性、×100 缩放、AC 复核——覆盖面远超同档稿件；但缺三类关键论证：与既有方法的头对头比较、真实规模算例、不确定性下的稳健性 |
| 写作质量 | **6.5** | v24 语法正确、极简；但压缩过度（"0.72 h"、"9.87/f"、"corrected replay"等内部术语直入正文/图注）；段落跳跃；公式与符号定义割裂（Nomenclature 被删）；摘要数字堆叠 |

### 4.2 录用概率区间及判断依据

| 情景 | 录用概率 | 依据 |
|---|---|---|
| **v24 按现稿投 IJEPES** | **15%–25%** | 正面：scope 契合、送审概率高、数值自洽、补充完备、合规件基本齐；负面：4 项 P0 硬伤（新颖性/外推性/验证链/可复现性）在 IJEPES 双审稿人下大概率至少一人主张 major 或 reject；该刊年发文近千篇、IF 5.3 的"规划+CVA+C&CG+算例"型稿件极多，编辑对"增量型"论文容忍度低；第三方录用率 31% 是含少量高质量综述的大盘值，本稿竞争位次约在中位偏上 |
| **完成 P0+P1 后（v25+ 大修）** | **45%–60%** | 若补齐真实规模算例 + 公开复现包 + 重写文献定位，本稿的"诚实、完整、可验证"优势会转为加分；剩下风险是审稿人仍认为理论增量不足（约 40–50% 概率"再修一轮"或"拒"） |
| **只做 P2 细节** | ≤20% | 细节润色不解决任何 P0 |
| 直接录用（minor/accept） | <5% | 无任何版本接近；不要指望 |

**判定级别说明**：按 Elsevier 审稿表，建议 **Major Revision**。不要因为"我们做了 24 版、补充 48 页"就自我安慰——审稿人看的是"相对现有文献的新增知识"，不是工作量。

### 4.3 值得保留的优点（防止修改时改坏）

1. **问题定义清晰**：两个独立调度问题（min-sum vs min-max，同一可行集）区分"被掩盖的局部失败"与"系统性短缺"，且结论对聚合最优解的任何选择不变（贡献 1 的"holds for every choice"性质是对的）。
2. **命题体系完整**：Prop.1（条件 CVaR 的无条件等价 β=1−p(1−α) 与 p≤1−α 时 Rα=p/(1−α)E(X|D)）、Prop.2（区间能量下界）、Prop.3（3 h→1 h 分辨率迁移）证明无误，写作干净。
3. **证据链密度高**：302 天复放、359 规划日、4×4 交叉、6,040 次回放、±50% 价格、9 档优先级、5 档限额、×100 缩放（S37）、时长 1–66 h 扫描（S38）—— 作为"审稿人想查的都查了"的诚意之作，能显著降低 technical rigor 质疑。
4. **数值自洽**：正文/表格/摘要的关键数字逐项对账一致（见 4.1）；补充给出"日期—数字—脚本名"的溯源（如 `scale24.py`, `duration24.py`, `verify24.py`）。
5. **合规意识**：CRediT、Competing Interest、GenAI 声明、Highlights、Cover Letter 的 scope 段均已具备（仅差 Funding 与 GenAI 标题）。

### 4.4 致命问题（P0，不解决即无法录用）

> 格式：编号｜涉及版本与位置｜问题｜修改目标｜依据

**P0-1 创新增量与文献定位不足（novelty / positioning）**
- 版本/位置：v18–v24 全部（v24 §1.1–1.2 pp.1–2、Table 1；§6 pp.17–18）；69 篇文献中直接同类 ≤10 篇；v22 重写后综述段仍只有 ~15 句。
- 问题：理论核心 = CVaR 次可加性（Artzner 1999，[50]）+ 同一可行集上两个标准 LP（min Σ 与 min max）；"masked failure" 的判据几乎由定义直接推出；筛选界（Eq. 22–27）是容量充裕性界的变体。全文**没有**与既有"分区/局域可靠性约束规划"（含配电可靠性、分区 ENS、负荷优先级、孤岛恢复）的头对头比较，也没有证明两个调度测试"不可被直接施加分区约束的随机/鲁棒规划替代"。Table 1 只是 8 行"研究—决策—关联"清单，无方法/约束/规模/结论对照。
- 修改目标：
  (a) §1.1 重写为"三层综述"（韧性规划指标 → 分区/局域服务约束的既有处理 → 调度可行性与诊断），补 10–20 篇 2022–2026 最相关工作，新增"方法-约束-规模-结论-与本文差异"对照表（替换或扩充 Table 1）；
  (b) §1.2 三条贡献每条改成"相对 X，本文提供 Y，由结果 Z 支撑"的可检验陈述，并显式写出"与最接近的两篇的区别"；
  (c) 增加一小段说明：为何现有方法（如直接在随机规划中给每区加 CVaR 约束）不能给出"是否存在单一调度同时满足所有区"的诊断与 ρ* 机制。
- 依据：[J-1] "high-quality and original research that advances…"；[J-2]；IJEPES 审稿常规（贡献需相对已有工作可辨识）。

**P0-2 案例规模与参数真实性不足（external validity）**
- 版本/位置：v18–v24 全部；v24 §5.1 pp.9–11（6–8 kW、2 kWh、CU）、Table 2–3、§5.5 p.14、§6.4 p.18。
- 问题：核心定量结论建立在"三个 6–8 kW 均荷微网 + 2 kWh 风险限额 + 无量纲 CU 成本"的日模型，以及一条 72 h 人工 8 分区 123 节点馈线（热负荷由 0.35+0.10cos 公式合成、事件无概率、单一 event 19 起始小时 3 与单一天气轨迹）。S37 的 ×100 缩放只证明线性齐次性，**不**提供尺度外推效度；"53 h 全超总量"与"39–52 h 窗口"是单轨迹结论。对 IJEPES 的 system-level 读者，这些数字更像"数值示例"而非规划证据；也容易被编辑判为 local/component-level 或 techno-economic 而触碰 out-of-scope 红线。
- 修改目标：
  (a) 至少补 1 个真实规模算例（MW 级、真实馈线/真实热-气-电价）或公开标准多区测试系统；
  (b) 对 53 h/39–52 h 阈值给出 ≥3 组天气轨迹 × ≥3 个起始时刻的包络（箱线/区间表），否则把结论改为"在该 profile 下"；
  (c) 6–8 kW 日模型在 §5.1 明确标为 "illustrative verification example"，并压缩其在正文的比重；
  (d) 摘要/结论的 "planners should…" 改为条件性表述（"在本算例条件下…"）。
- 依据：[J-1] "system-level challenges not individual component levels"、out-of-scope 清单；[J-2]；论文 §6.4 自认；审稿人对"可信算例"的通行要求。

**P0-3 验证链存在"事后调参"与未证明的可行性假设（validation）**
- 版本/位置：v24 §3.4 p.6（线性化 DistFlow、固定线损系数 η）、§5.8 p.17（AC 复核仅 3 事件 / 12 次重放；线性电压带收紧为 0.951–1.049 p.u. 才通过；参考母线注入最多 11.41 kW 吸收不平衡，且"假定该调整在所需位置与时刻可获得"）。
- 问题：线性化平衡潮流 + 固定 η 未给误差评估；AC 复核通过的直接原因是把线性带先收紧 0.001 p.u.，再靠参考母线"补差"——审稿人会读成"为了通过而设定参数"。"With the original linear limits we found 203 bus-hours outside the band" 被一句收紧带消解，缺少 AC 约束下的真正规划解。该缺陷直接影响"电压裕度"和"GRAD 在所有事件达标"的可信度。
- 修改目标：
  (a) 在 AC 层建模（或给明确的稳健裕度推导）而非事后收紧；若保留线性带收紧，须证明 0.951–1.049 来自事前规则（如 ±4% 规划裕度）且对所有事件一致；
  (b) 报告参考母线补差的对偶价格/容量可获得性；说明若不可获得，结论如何变化；
  (c) AC 复核扩展到全部临界/失败事件；
  (d) 给 η 的取值来源与敏感性；说明平衡潮流对单相不平衡/无功的处理局限。
- 依据：[J-2] 数据与方法透明要求；§6.4 自认 "assumes access to balancing power"；审稿惯例（验证必须独立于结论）。

**P0-4 可复现性与数据可用性不达标**
- 版本/位置：v18–v24 全部；v24 p.18 "Data availability: Numerical release 24 is available from the corresponding author on reasonable request"；Cover Letter 同句；48 页补充 + 作者自述 6 个脚本（`scale24.py`, `duration24.py`, `prefix24.py`, `verify24.py` 等）均未公开。
- 问题：论文 90% 的可核查内容在补充与数值工件里，却只有"合理请求"；仓库为 private，审稿人与读者均无法独立核对 4,832 次测试、6,040 次回放、S38 阈值。Elsevier 数据政策鼓励公开存档；在计算密集 + 强依赖自建脚本的论文上，这是审稿人必提项。
- 修改目标：将 processed inputs、脚本、结果 CSV/JSON、manifest 与 checksum 打包到 Zenodo（带 DOI）或公开 GitHub 仓库并打 tag；Data availability 改为 DOI 链接；Cover Letter 同步；确保一句命令可复现 Table 4–6 的主数字。
- 依据：[J-2] Research data / data availability 条款；出版惯例；本仓库自身以"复现包挂 Release"为卖点却未公开。

### 4.5 重大修改项（P1，解决后显著提升录用概率）

| ID | 版本/位置 | 问题 | 修改目标 | 依据 |
|---|---|---|---|---|
| P1-1 | v18–v24 §2.1、§3.3、Table 2、§6.4 | 日模型用"概率 + 条件 CVaR"，馈线用"无概率的确定性 event blocks"，两套不确定性语义混用且未论证 | 补一段：解释为何馈线用可行性/能量限额而非概率；或给事件概率做敏感性；至少把"计划"与"鲁棒可行性"两种语义在摘要/结论中说清 | 审稿人必问的一致性；[J-2] |
| P1-2 | v18–v24 全篇（§6.4 自认） | 完美预知（需求、可再生、故障时刻全知）与真实运行差距大；Precharging（S39）亦依赖预知 | 增加"无预知/预测误差"的小节或情景（如故障起始小时不确定、负荷 ±10% 预测误差、无预充电对照），量化结论变化；否则标题/结论统一限定为 "planning-stage feasibility" | §6.4；审稿惯例 |
| P1-3 | v24 §5.6 p.16 | 筛选法计算贡献主要在 358 日模型；馈线上界只识别 2/4、7/18、3/16 违规，**无馈线运行时/基线比较**，贡献 (3) 有夸大之嫌 | 补馈线基线的 exact calls/时间对比（sequential/ranked C&CG 同表）；解释上界为何弱（同时转移可致电压越限）；把贡献 (3) 改写为"daily model 的加速筛选 + 馈线可行性检测的辅助作用" | 论文自报数字与贡献声明不匹配 |
| P1-4 | v24 §5.6 p.15–16、Table 6 | 算法对比基线只有 sequential/ranked C&CG 与 batched Benders；无现成求解器直接 MILP、无不同规模（节点/日期数）的时间曲线 | 增加 baseline 对比（单块 MILP、标准 C&CG、Benders）+ 规模—时间曲线，报告硬件/求解器/线程 | 算法类贡献的标准审稿要求 |
| P1-5 | v24 §5.2–5.4、Table 4 | 三套分区方案相对 POOL 的成本差 0.64%（$185.54/年 on $2.83M）是否具实际显著性未讨论；"$9.87/f" 公式晦涩 | 给出 0.64% 的绝对/相对解释与 break-even 表（f=0.5/1/2 次年）；明确 CU 与 USD 不通兑；把该段由"经济分析"降为"成本参考" | [J-1] out-of-scope "techno-economic analysis" 风险；读者可读性 |
| P1-6 | v24 全篇（v18 有 Nomenclature，v24 无）；Eq.(16)–(17) p.6 | 删除术语表后符号（b_R、u_e、τ、δ、ε_i、π、η）首次出现处定义不全；"pooled/zonal/local/graded/priority-weighted/peak ratio/normalized joint risk" 混用 | 恢复 Nomenclature（压缩版，≤半栏）或加符号定义表；全文术语统一（建议：POOL/EQ/PROP/GRAD 四个规则名保留，"graded limits" 一律写 "priority-weighted (GRAD) limits"，"peak ratio" 统一为 "worst-zone ratio"）；每个符号首次出现给定义 | 可读性/技术严谨性 |
| P1-7 | v24 §6.4 p.18（v22 新增） | Limitations 只列 4 句，未涵盖本报告 P0-2/P0-3/P1-1/P1-2 的关键限制（尺度、单一天气与起始时刻、合成热负荷、无概率、CU 经济、事后收紧电压带） | 扩写 6.4 至 ~10 条，逐条与结论对应；删去正文中超出限制的规范性表述（"planners should…"） | 审稿人对 limitations 的期待；避免"藏局限" |
| P1-8 | v24 摘要/§1 | 摘要 197 词塞 302/5,6,8/10/2.41%/39/52/53 五组数字但无背景句；引言 1.1 以 17 篇一簇引用堆叠，缺 gap→question→approach 过渡 | 摘要按"背景 1 句—问题 1 句—方法 1 句—结果 2 句—意义 1 句"重写（≤230 词）；引言 1.1 拆为 2–3 段并给 1 段明确 "research gap"；1.2 每条贡献与 §5 小节号挂钩 | 写作质量；IJEPES 读者友好 |
| P1-9 | v24 参考文献（p.18–20） | [54][56][61][62][63] accessed 日期均为 2026-12-17（今天 12-24 已一周）；[61] "NREL (now National Laboratory of the Rockies)" 名称/URL 疑为新更名；[53] 用 "[dataset]" 标注 | 统一访问日期格式；核对 [61]/[62]/[63] 链接可点击且当前名称正确；补 2025–2026 年 IJEPES/Applied Energy 近作 5–10 篇到引言对照段 | [J-2] 引用规范；审稿人对过时/错引敏感 |
| P1-10 | v24 Cover Letter（Ancillary） | 已含 scope 段与"未发表/未一稿多投/无预印本/无利益冲突"，但未提 APC/机构协议、未提推荐审稿人、未提数据/复现包位置；"replication archive available from corresponding author" 与 P0-4 同病 | 补一句复现包 DOI；补"建议审稿人 3–5 位（可选）"；补 APC 承担方式一句 | [J-2] 投稿信惯例；P0-4 联动 |

### 4.6 细节问题（P2，逐项可改）

> 每条：ID｜版本/位置｜问题 → 改法｜依据

- **D-01**｜v24 §5.1 p.10｜"Its 85 loaded buses total 3,490 kW, giving 2,512.8 kWh at 0.72 h"——"0.72 h" 无定义（3490×0.72=2512.8）→ 写明 0.72 h 的物理含义（参考持续时间/负荷折算）或改写为"按 0.72 h 参考时长折算"并给依据；依据：可读性。
- **D-02**｜v24 Eq.(16)–(17) p.6｜b_R、u_e、τ 未定义直接入式 → 补一句"b_R is the battery reserve contribution over τ=1 h; u_e is battery discharge power"；依据：符号规范。
- **D-03**｜v24 §3.3 p.6｜"expected emissions ceiling of 350/3 kg per member" 来源未给 → 括号注明数据来源（A5/文献）或给出推导；依据：可核查性。
- **D-04**｜v24 §3.3 p.6 + Table 3 p.11｜CU 与 USD 的换算未解释（Table 3 并列 CU/unit 与 USD/unit，无换算列）→ 在表注给公式（如 CU = 年化资本×系数/365 + 运行权重）及 6% 年化假设；依据：读者会算不出 1.80 CU/kW 的来源。
- **D-05**｜v24 §5.4 p.14｜"breaks even at approximately 9.87/f USD per kWh for f such events per year" → 排版/变量可疑，改为显式公式并给 f=0.5、1、2 的数值；依据：可读性。
- **D-06**｜v24 Table 6 p.15｜"Checks" 是否含最终审计、 "Blocks" 定义、 "3 / 24" 列名未说明 → 表注补口径（"Checks = exact dispatch calls during separation, excluding the independent final audit"）；依据：表格自含性。
- **D-07**｜v24 Table 4 p.12｜Daily 与 Feeder 的 "Peak ratio""Failures" 口径不同（302 天 CVaR vs 100 事件 ENS）→ 表注已部分说明，建议在列名加注 "†"；依据：表格自含性。
- **D-08**｜v24 §5.2 p.11｜"4,832 investment–rule–day tests" 与 S35.1 的 "4,832 dispatches" 同数不同义 → 改述或加脚注区分；依据：避免读者误读。
- **D-09**｜v24 §5.6 p.16｜"732,016 and 96,568 variables" 变量总数口径（含连续/整数/辅助变量）未说 → 一句话说明；依据：复现性。
- **D-10**｜v24 §6.3 p.18｜"23.5% and 54.5% at 2 and 4 kWh/kW" 无分母 → 补 "from 15.10 MWh to 11.38/5.18 MWh" 之类基准；依据：自含性。
- **D-11**｜v24 p.18｜GenAI 声明小标题 "…in the writing process" 与 Elsevier 模板 "…in the manuscript preparation process" 不一致 → 按 [J-2] 模板改写；依据：官方模板。
- **D-12**｜v24 全文（v18–v24 同）｜无 Funding/Acknowledgements → 按 [J-2] 加 "This research did not receive any specific grant…" 或列出资助；依据：官方要求（必填项）。
- **D-13**｜v24 Highlights 第 2 条｜"eight graded tests" 中 "graded" 与规则名 GRAD(priority-weighted) 撞名 → 改为 "eight priority-weighted tests"；依据：术语一致性。
- **D-14**｜v24 Fig 5 caption p.12｜"corrected replay" 是内部术语（指 §5.1 法国序列修正）→ 图注应自含（"after the July 2020 French series correction, S15"）；"worst-zone ratio/peak ratio/normalized joint risk" 统一；依据：图注自含性。
- **D-15**｜v24 §1.2 后 p.2｜"ENS denotes energy not served and CVaR…" 是删 Nomenclature 后的残句，悬在贡献段后 → 移到 §2.1 首次出现处定义；依据：行文流畅。
- **D-16**｜v24 §5.1 p.10｜"share a 2 kWh risk allowance" 与 Table 4 的 ε/3=2/3 kWh 关系需一步推导 → 一句点明 "divided equally, each member's budget is 2/3 kWh"；依据：读者成本。
- **D-17**｜v24 §5.1 p.10｜法国数据修正段（158,000 MW/48,046.5/49,353 三个数字）占 5 行正文 → 压成 2 句，细节入 S15；依据：篇幅（正好 20 页、无余量）。
- **D-18**｜v24 参考文献 p.19–20｜[53] 的 "[dataset]" 标记与 [54][56][61][62][63] 的 URL 断行/accessed 格式不统一 → 统一格式并核对链接可用性；依据：[J-2] 引用规范。
- **D-19**｜v24 Table 1 p.2｜末行 "This study / Joint feasibility of prescribed local limits / Test what redispatch can achieve before changing equipment" 与前 7 行相比缺"研究—决策—对局部服务的含义"的一致性 → 与 P0-1 的对照表合并重做；依据：P0-1。
- **D-20**｜v24 §6.1–6.3 pp.17–18｜三小节标题 "Scope for redispatch / Allocating the service allowance / Implications for planning and verification" 为压缩后的泛化标题，丢失信息 → 改回描述性标题（如 "When redispatch cannot resolve a zonal deficit"）；依据：可检索性。

---

## 5. 不确定性与未核实事项（必须如实告知）

1. **未复算**：仓库不含 Release 附件（复现包/投稿包），本地没有 `scale24.py`、`duration24.py` 等脚本；本报告对数字的核对是**文内/跨版本一致性检查**，不等于独立复现。若表 4–6 或 S37/S38 的原始输出有误，本报告无法发现。
2. **v19–v23 的逐版文字差异**：以 CHANGELOG 摘要 + 章节/数字/关键词命中核对为主，未做 5 个版本全文逐段 diff；CHANGELOG 所述"55 处/42 压缩"等计数未逐条复核。
3. **期刊元数据的时效性**：IF 5.3 / CiteScore 12.6 / 时效指标（11/58/143/10 天）来自 Elsevier 期刊页 2026-12-24 的快照，属滚动指标，投稿时可能已更新；**录用率 31%** 来自第三方（OAJ/JournalPlexus），官方不公布，**不可当作确证**；审稿周期第三方数据彼此冲突（58 天 vs 124 天 vs 186 天 vs 22 周），以官方口径为准但仅作参考。
4. **摘要 250 词上限**：官方 Guide 页面完整文本未能通过渲染抓取，该数字来自第三方对 Guide 的转摘（[J-6]）；本稿 ~196 词无论如何合规。
5. **审稿类型"单匿名"**：官方 Guide 可见文本未直接写"single anonymized"字样（其 Peer review 段只列编辑回避/申诉），"single anonymous" 由 DOAJ、JournalPlexus、OAJ 三方一致给出；置信度高但非官方原文。
6. **参考文献细节**：[61] "National Renewable Energy Laboratory (now National Laboratory of the Rockies)" 的更名/URL 与 [62][63] EIA 页面为作者引用，本次未逐一打开验证；[54] RTE 数据集 accessed 日期 2026-12-17 未过期但请作者自核。
7. **图件质量**：未对 `ijepes/v24/Figures/` 的 10 幅图 PDF 做分辨率/字体/可读性检查（只核了 Caption 文本与正文引用），"图件是否达 Elsevier 印刷标准"待补检。
8. **生成式 AI 声明与历史版本的一致性**：v18 图注含 "ChatGPT assisted…"，v21 起删除；当前声明写"language editing… code development, testing and plotting scripts；No images were generated or altered by AI"。若 v24 仍有图形由 AI 参与排版（哪怕只是代码），建议按 [J-2] 的"Generative AI and figures, images and other artwork"条款自查是否需更精确描述——本报告无法判断作者实际使用边界。
9. **"DOI/预印本"状态**：仓库 README 称 private、未发表；本次仅能核对仓库内容，无法验证是否在别处有预印本/会议摘要。

---

## 6. 下一轮执行清单（待你逐项批准后我再动稿）

**建议基线**：以 v24 为底开 v25（不改 v24 快照）；每项完成后在 CHANGELOG 记一行。

| 批准项 | 内容 | 类型 | 工作量估计 |
|---|---|---|---|
| ☐ P0-1 | 引言/文献/贡献重写 + 对照表 | 文字+文献（需检索） | 大 |
| ☐ P0-2 | 真实规模算例 / 多轨迹包络 / 定位降级 | 新计算（需数据、算力） | 很大 |
| ☐ P0-3 | AC 验证强化、电压带理由、参考母线补差报告 | 新计算/重写 §5.8 | 大 |
| ☐ P0-4 | Zenodo/公开仓库 + DOI + Data availability 改写 | 工程 | 中 |
| ☐ P1-1~P1-10 | 一致性、预知敏感性、筛选基线、成本显著性、术语/Nomenclature、Limitations、摘要引言、文献核对、Cover Letter | 混合 | 中—大 |
| ☐ D-01~D-20 | 20 条细节逐项改（可一次成批） | 文字 | 小 |

**我的建议排序**：先做 **P0-1 + P1-6 + P1-8 + P1-7 + P2 全部**（纯文字/文献，1–2 天可成 v25），把"可读性与定位"先修到位；**P0-4**（公开复现包）与 **P0-3**（AC/验证）并行；**P0-2 / P1-3 / P1-4** 需要新算例和新运行，是决定"再投/改投"的关键决策点——**建议先确认能否拿到真实规模算例数据**，拿不到就把全文定位从"真实规划证据"改为"方法论演示 + 数值验证"，相应收紧摘要和结论。

**批准方式**：回复要执行的 ID（如"全做"或"P0-1, P1-6, D-01–D-20"）。未批准的项我不改；P0-2/P1-3/P1-4 涉及新增计算与数据，若批准请同时指定数据来源与算力/时间约束。

---

*本报告只含评审结论与修改清单，未修改仓库或任何稿件文件。*
