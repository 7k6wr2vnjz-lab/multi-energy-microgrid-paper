#set page(paper:"a4",margin:(x:19mm,top:19mm,bottom:18mm),footer:[#text(size:8pt,fill:rgb("526679"))[IJEPES   /   V28     作者审阅记录#h(1fr)2026-12-28]])
#set text(font:("Arial","PingFang SC","Songti SC","Arial Unicode MS"),size:10.7pt,fill:rgb("162e44"),lang:"zh")
#set par(leading:.69em,spacing:.76em)
#let teal=rgb("006e66")
#let hd(t)=block(above:15pt,below:8pt)[#text(size:13pt,weight:"bold",fill:teal)[#t]]
#let doi(n)=link("https://doi.org/10.1016/j.ijepes."+n)[#text(size:8.6pt,fill:teal)[10.1016/j.ijepes.#n]]
#let gridtab(cols,..x)=table(columns:cols,stroke:none,inset:(x:6pt,y:7pt),fill:(_,y)=>if y==0 {rgb("dcebe9")}else if calc.odd(y){rgb("f1f5f8")},..x)
#text(size:8.8pt,fill:teal,weight:"bold")[INTERNATIONAL JOURNAL OF ELECTRICAL POWER & ENERGY SYSTEMS]
#v(6pt)
#text(size:18pt,weight:"bold")[题名、摘要与引言的修改依据]
#block(fill:rgb("eef5f5"),inset:9pt,width:100%)[
#text(size:12.8pt,weight:"bold")[Capacity planning of networked multi-energy microgrids with zonal risk limits for critical loads] \
考虑关键负荷分区风险限额的互联多能微电网容量规划]
#hd[01　题名抽样与判断]
按 IJEPES 的 ISSN 0142-0615 在 Crossref 查询 2024—2026 年期刊文章，题名检索分别使用 microgrid 和 microgrids。合并后有 256 个不同 DOI。剔除 1 篇客座社论、2 条勘误、1 条撤稿声明及 1 篇已撤稿论文，保留综述。统计取自记录中的 published 年份。
#gridtab((1.65fr,1fr,1fr,1fr,1fr),[检索结果],[2024],[2025],[2026],[合计],[纳入题名],[91],[67],[93],[251],[带中英文问号],[0],[0],[0],[0])
样本支持采用直接陈述研究对象和技术问题的题名。它不代表期刊硬性禁用问句，也无法说明标题形式与录用率之间存在因果关系。原题强调何时出现失守，却没有说清论文优化什么。新题给出决策、系统和约束三项信息。
#hd[02　同刊论文如何组织研究动机和方法]
#gridtab((.95fr,1.55fr),
[参考论文与原文链接],[实际写法及本文采用的处理],
[多能微电网主动调度，2025 \
#doi("2025.110510")],
[先说明多能耦合如何影响系统韧性，再提出调度模型。本文把燃料受限、余热减少和热泵用电增加写成连续的物理过程。],
[微电网频率安全，2025 \
#doi("2025.110986")],
[从运行瓶颈推到方法缺口，在引言末具体说明模型贡献。本文把连续提问改为预算关系、容量优化及受控对照。],
[动态微电网规划，2026 \
#doi("2025.111521")],
[摘要交代投资变量、优化方法与模型精度检验。本文将分区限额及求解方法移到摘要前半段。],
[配电网韧性规划，2024 \
#doi("2024.109976")],
[分别交代投资与运行决策，并说明跨场景验证。本文区分给定投资下的调度评估与重新优化投资。])
#hd[03　摘要中的结果分别回答什么问题]
#text(weight:"bold")[固定设备，改变分配规则。] 359 个规划日逐日可满足 2 kWh 总限额。要求跨日共用分区限额时，最低总预算为 3.581 kWh。两者均为风险预算。

#text(weight:"bold")[改变投资，保持评价规则。] 基准目标值由 298.5067 增至 300.4209 CU，增幅 0.64%。完全预知下，后续 302 天超过分级限额的天数从 8 降到 0。

#text(weight:"bold")[更换测试场景。] 两套投资通过相同的 895/900 例。单独延长冬季故障时，线性模型中总量方案在 39 小时首次超限，分级方案至 52 小时仍达标。预留无功会改变阈值。
