> 编号说明：本稿 2026-12-24 起草时名为 v25；归档时发现本项目已有 2026-12-23 的 v25 快照（`ijepes/v25`，tag `v25`，含多事件/起始时刻/训练日新结果），故本稿改记为 **v26 文字改写草稿（draft/v26-text-rewrite）**，待并入 v25 新结果后定稿。内容自 2026-12-24 交付版起未改动。

# IJEPES v26 draft — Ancillary Materials（Highlights / Cover Letter / Figure Captions / Competing Interest）

Draft v26 (text rewrite of v24, 2026-12-24). All numbers and claims are unchanged from v24 / numerical release 24.

---

## Highlights

- Two dispatch tests separate masked local failures from system shortages
- A pooled plan meets 302 aggregate tests but fails up to eight zonal tests
- 0.482 kW of local CHP resolves ten failures that larger additions cannot
- Priority-weighted planning extends compliance from 38 h to 52 h on one feeder
- At 53 h all four designs exceed the aggregate allowance on that feeder

(5 bullets; lengths: 71, 73, 72, 77, 70 characters, all ≤85.)

---

## Cover Letter

Dear Editor-in-Chief,

We submit the manuscript "Resilience planning of networked multi-energy microgrids with zonal critical load service constraints" for consideration as an original research article in the *International Journal of Electrical Power & Energy Systems*.

Resilience-oriented planning of networked microgrids usually constrains only the system-wide energy not served. This aggregate view can conceal a local failure: a plan may meet the total allowance while no feasible dispatch satisfies the service limits of every zone at once. The manuscript develops a diagnostic that separates such masked local failures from a genuine system shortage, embeds it in the capacity planning of networked electricity–heat microgrids, and tests it against four ways of dividing the same allowance.

The main findings are as follows. In three interconnected microgrids, a pooled plan meets the aggregate limit on all 302 replay days yet fails the equal, load-proportional and priority-weighted zone limits on 5, 6 and 8 days. Re-siting 0.482 kW of CHP fuel-input capacity (2.41% of local mean demand) at the isolated site resolves ten failures of a net-peak design, whereas additions of up to 1.58 kW at either neighbour resolve none. On an eight-zone network derived from the IEEE 123-node feeder, the pooled plan first breaches priority-weighted limits at 39 h of a prolonged interruption; planning for those limits extends compliance to 52 h, and at 53 h all four designs exceed the aggregate allowance.

We believe the manuscript fits the journal's scope on power system planning, microgrids and resilience modelling, and speaks to the coverage of integrated energy systems and planning under extreme events. Highlights, a graphical abstract and supplementary material are enclosed. The supplementary sections document the service tests, cost sensitivities, scaling check and balanced power-flow checks; the numerical replication package (release 24) is available from the corresponding author.

The manuscript has not been published or submitted elsewhere, and no preprint has been posted. The authors report no competing interests. All authors have approved the submission.

Sincerely,

Guoqing Wang (corresponding author)
School of Engineering Science, University of Chinese Academy of Sciences
Yuquanlu Campus, No. 19A Yuquan Road, Shijingshan District, Beijing 100049, China
wgq94@ucas.ac.cn

---

## Figure captions

Fig. 1. When aggregate service masks a local failure. (a) A failed tie blocks a transfer. (b) Some attainable loss pairs meet the aggregate limit; none meets both local limits. (c) Reference-day demand and renewable supply. (d) Feeder zones in the 72-hour study.
Fig. 2. Network and energy conversion. (a) Electricity transfers between microgrids. (b) Local generation, conversion and storage of electricity and heat. (c) Transfer paths available under different connection states. Table 2 specifies the daily scenarios.
Fig. 3. Energy-balance screening. (a) Reference profiles and conditional risk calibration. (b) Electrical and coupled energy deficits during an interruption. (c) Dates selected before the final dispatch check over 358 candidates.
Fig. 4. Feeder topology and graded allowances. (a) Filled symbols mark loaded buses and numbered circles mark hubs. The cross indicates the opening of branch 7–8 in type 3 events. (b) Allocation of 2,512.8 kWh among eight zones.
Fig. 5. Local failures in the corrected replay. (a) Aggregate and worst-zone ratios on the eight days when the POOL investment exceeded a graded limit; the ratio limit is one. (b) Worst-zone CVaR for the net-peak and full-year investments on the ten net-peak failure days; each microgrid has a limit of 2/3 kWh.
Fig. 6. CHP siting under equal limits. (a) Additional CHP input capacity needed at microgrid 2 on each of the ten days when the net-peak plan failed, November 2019 to January 2020. (b) Peak CVaR over 302 days for additions at a single site; the curves for microgrids 1 and 3 coincide and the dashed line marks 2/3 kWh. (c) Failure counts at full and 80% fuel availability.
Fig. 7. CHP location and critical loss. (a) Changes in CHP input capacity from PROP to GRAD; positive bars denote increases. (b) Cumulative critical ENS in zone 4 during event 19; shading marks the interruption and the dotted line the graded allowance.
Fig. 8. Service under the duration sweep on the event 19 profile. (a) Each row tests a fixed investment against one zonal rule; amber denotes aggregate feasibility with a breach of the specified local limits. (b) Minimum loss ratios at 48 h; bold entries test each investment under its design rule.
Fig. 9. Screening and computational effort. (a) Bound and exact risk for the October plan; on the highlighted day the bound falls below the allowance while the minimum risk exceeds it, and the dashed line marks equality. (b) Exact calls for 358 dates. (c) Three serial runs per method on a logarithmic time axis with medians labelled; Seq., Rank and EB denote chronological, ranked and energy-balance-guided selection.
Fig. 10. Daily service margins. (a) Highest normalised loss over 302 days for each investment and evaluation rule; bold entries use the design rule. (b, c) Battery capacity and peak ratio for nine values of the priority multiplier g; the reference value is 0.50.

Graphical abstract. (a) Days exceeding each limit for the pooled investment. (b) Graded service during extensions of one feeder interruption. The first aggregate failure occurs at 53 h for all investments.

---

## Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.
