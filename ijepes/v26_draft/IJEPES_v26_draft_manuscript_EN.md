# Resilience planning of networked multi-energy microgrids with zonal critical load service constraints

> 编号说明：本稿 2026-12-24 起草时名为 v25；归档时发现本项目已有 2026-12-23 的 v25 快照（`ijepes/v25`，tag `v25`，含多事件/起始时刻/训练日新结果），故本稿改记为 **v26 文字改写草稿（draft/v26-text-rewrite）**，待并入 v25 新结果后定稿。内容自 2026-12-24 交付版起未改动。

**Draft v26 — text rewrite of v24 (2026-12-24).** Body text rewritten for structure, clarity and literature positioning; all numerical results, equations, figures and conclusions are those of v24 / numerical release 24 and have not been altered.

Yuankai Zhang<sup>a</sup>, Guoqing Wang<sup>a,\*</sup>, Jianming Zhu<sup>b</sup>, Jun Huang<sup>a</sup>

<sup>a</sup> School of Engineering Science, University of Chinese Academy of Sciences, Yuquanlu Campus, No. 19A Yuquan Road, Shijingshan District, Beijing 100049, China
<sup>b</sup> School of Emergency Management Science and Engineering, University of Chinese Academy of Sciences, Yuquanlu Campus, No. 19A Yuquan Road, Shijingshan District, Beijing 100049, China
\* Corresponding author: Guoqing Wang (wgq94@ucas.ac.cn). Other authors: zhangyuankai25@mails.ucas.ac.cn (Y. Zhang), jmzhu@ucas.ac.cn (J. Zhu), junh@ucas.ac.cn (J. Huang).

---

## Abstract

Resilience planning of networked microgrids usually constrains only the aggregate energy not served (ENS), so a plan can satisfy the system-wide allowance while no admissible dispatch honours the service limit of every zone at once. This paper develops a diagnostic that separates such masked local failures from a genuine system shortage and embeds it in the capacity planning of networked electricity–heat microgrids. For fixed capacities, two optimization problems over the same recourse set — minimizing the aggregate loss risk and minimizing the largest zone-level risk-to-allowance ratio — determine whether redispatch can meet all zone limits together, and the test is invariant to the choice among tied aggregate optima. A necessary energy-bound condition screens operating periods for column-and-constraint generation, and exact dispatch checks certify the final design. In three interconnected microgrids, a plan sized for the pooled allowance meets the aggregate limit on all 302 replay days, yet fails the equal, load-proportional and priority-weighted zone limits on five, six and eight days. Re-siting 0.482 kW of CHP fuel-input capacity (2.41% of local mean demand) at the isolated site resolves ten failures of a net-peak design, whereas additions of up to 1.58 kW at either neighbouring site resolve none. On an eight-zone network derived from the IEEE 123-node feeder, the pooled plan first breaches priority-weighted limits at 39 h of a prolonged interruption; planning for those limits extends compliance to 52 h, and at 53 h all four designs exceed the aggregate allowance.

**Keywords:** Microgrids; resilience planning; critical loads; conditional value-at-risk; capacity siting; distribution networks

---

## 1. Introduction

When a fault opens the last tie between a hospital district and the neighbouring generation that could have backed it up, the energy not served (ENS) in the district is decided by a network-wide dispatch. A plan can satisfy a system-wide ENS allowance and still leave the district without service, because an aggregate allowance lets the operator concentrate curtailment where delivery is cheapest. For a planner, the question is therefore not only how much capacity to install, but whether any admissible dispatch can honour every local commitment at the same time.

This paper addresses that question in two settings. The first is a three-microgrid electricity–heat system with mean loads of 6–8 kW, in which the same generator increment can be sited at different members. The second is an eight-zone distribution feeder derived from the IEEE 123-node test system, with voltage limits, restricted fuel supply and interruptions lasting several days. In both, a local commitment bounds the loss of critical load in a zone, and all zones draw on the same total allowance.

The distinction between aggregate and zonal compliance has a direct consequence for planning. Suppose a design satisfies the aggregate allowance but no single dispatch keeps every zone within its own limit. Then redispatch cannot repair the shortfall at fixed capacities, however the shortage is moved between zones, and the next measure has to change equipment or network access. We call this a **masked local failure** and treat its identification as the first task of the paper. The second task is to compare ways of dividing the same allowance — pooled, equal, load-proportional and priority-weighted — on identical capacity sets and a common benchmark. The third is to establish how the two notions of failure separate as an interruption lengthens: when a local breach still permits aggregate compliance, and when even the least aggregate loss exceeds the total allowance.

### 1.1. Local service in resilience planning

Quantitative resilience assessment describes interruptions by their depth and duration [1,2], and outage-survival studies relate the duration of service to load patterns and weather [46,47]. These measures evaluate a given operating outcome; applied to planning, they are usually aggregated over the system. Interconnecting microgrids can reduce the aggregate loss by giving neighbours access to spare generation [3,4], but the value of that spare capacity depends on which ties survive a fault.

A second strand embeds resilience in planning itself. Equipment sizing and placement [5,6], energy trading [7], scheduling under extreme conditions [8,9], joint expansion of energy hubs and networks [10], load prioritization [11] and restoration [16–20] each determine how much of the installed capacity can reach load after a disturbance. Fair curtailment and equity-driven expansion address who bears the loss [12–15], and dynamic microgrid design or restoration scheduling [41–45] shape the resources available during an outage. What these studies share is a treatment of local service either as a priority weight inside a single objective or as an aggregate performance metric. They do not ask whether a single dispatch exists that meets separately prescribed limits for every zone at the same capacities, nor do they distinguish a local delivery failure from a system-wide shortage.

A third strand concerns computation. Representative-period and time-series aggregation techniques [21–27] reduce the number of operating states; Benders decomposition [28–35] and column-and-constraint generation (C&CG) [36–40] certify candidate investments against an envelope of operating conditions. These methods are designed for an aggregate objective. Candidate-period screens and finite-set termination criteria test whether an aggregate requirement is met, and zone-level feasibility enters, if at all, only after the capacity decision has been made.

Table 1 summarizes the three strands. The gap they leave is twofold. First, no existing test distinguishes, at fixed capacities, between a schedule that is merely badly allocated and one that cannot exist: the aggregate optimum may be attained while every schedule breaches at least one zone limit. Second, the effect of how a fixed total allowance is divided among zones has not been compared on a common footing, so it is unclear whether the choice of rule changes the investment decision or only the reported margin.

**Table 1. Representative studies and the treatment of local service.**

| Strand | Studies | What is represented | What remains open |
|---|---|---|---|
| Resilience metrics and quantification | [1,2,46,47] | Depth and duration of interruptions; dependence of survival on load and weather | Metrics evaluate a given schedule; they do not test whether another dispatch could meet prescribed zone limits |
| Capacity planning, siting and restoration | [5–11,16–20,41–45] | Sizing, placement, expansion, trading, scheduling and restoration determine the resources available after a fault | Local service enters as priority weights or an aggregate objective; joint feasibility of separate zone limits is not tested |
| Equity and allocation of losses | [12–15] | Fair curtailment, vulnerable communities, equity-driven expansion, risk-sensitive restoration | How a fixed allowance should be divided among zones, and what each rule implies for the capacity decision, is not compared on a common basis |
| Temporal aggregation and decomposition | [21–40] | Representative periods, Benders and C&CG certify an aggregate objective over candidate periods | Screens and stopping rules are built for aggregate objectives; zone-level feasibility is checked only after solving |
| This study | — | One dispatch tested against both pooled and zonal limits on the same recourse set | — |

### 1.2. Contributions

We ask three questions. (i) At fixed capacities, can one dispatch satisfy all zone limits at once, and how can a failure be attributed to local delivery rather than to an insufficient total allowance? (ii) Does dividing the same allowance differently change the capacity decision, and where is additional capacity worth locating? (iii) Over what range of interruption durations do zonal and aggregate compliance diverge?

The paper makes four contributions.

1. **A diagnostic for masked local failure.** Two optimization problems on the same recourse set — minimizing the aggregate loss risk and minimizing the largest zone-level risk-to-allowance ratio — separate local delivery failure from system shortage. The diagnosis holds for every aggregate-optimal dispatch, not only for the one returned by the solver, and the optimal ratio provides a monotone relaxation factor ρ\* that measures how far the common standard would have to be relaxed at fixed capacities. The argument rests on subadditivity of CVaR [50], but the diagnostic itself is new: it identifies the case in which aggregate compliance coexists with the impossibility of meeting all local limits.

2. **A controlled comparison of service-allocation rules and siting.** Every investment is evaluated under four rules — pooled (POOL), equal (EQ), load-proportional (PROP) and priority-weighted (GRAD) — on identical capacity sets and the same total allowance. A matched siting experiment then locates the capacity requirement at a specific member: 0.482 kW of CHP fuel-input capacity at the isolated microgrid clears ten failures that additions of up to 1.58 kW at either neighbour do not touch while the ties are open. This separates the effect of equipment location from that of the service rule.

3. **An energy-bound screen for C&CG.** A necessary interval condition on the electricity and coupled electricity–heat deficits (Proposition 2) ranks and selects candidate periods before exact dispatch; inserted into C&CG, it preserves the finite-set stopping criterion (Proposition 3). The screen reduces exact checks by 8.4% and median runtime by 19.0% relative to fixed ranking on the 358-date benchmark, and its bound is shown not to be sufficient: it identifies 101 of 102 violations there.

4. **Evidence on duration thresholds and voltage.** On an eight-zone feeder, the pooled design first breaches priority-weighted limits at 39 h, designing for those limits extends compliance to 52 h, and at 53 h every design exceeds the aggregate allowance. A balanced AC check over three events quantifies the voltage margin and the balancing-power assumption behind the linear model.

The four rules are not claimed to exhaust possible service standards. They span the range from no local commitment (POOL) to commitments that differ by zone priority (GRAD), and they share one total allowance, which makes the comparison meaningful.

### 1.3. Organization

Section 2 defines outage-conditioned risk and the diagnostic. Section 3 presents the capacity and dispatch model, including its scope and assumptions. Section 4 develops the screening bound and the resolution-transfer result. Section 5 reports the case studies, and Sections 6 and 7 discuss implications, limitations and conclusions.

---

## 2. Diagnosing local service feasibility

### 2.1. Risk conditional on an outage

Let i, d, s and t index members, dates, joint scenarios and hours. An outage scenario belongs to the set D if grid access is lost for at least one hour. With unconditional scenario probabilities π, outage probability p and conditional weights w, the critical energy not served by member i on day d in scenario s is

$$U_{i,s}=\sum_{t}\ell^{c}_{i,s,t}\,\Delta t,\qquad U_s=\sum_i U_{i,s}\tag{1}$$

$$p=\sum_{s\in D}\pi_s,\qquad w_s=\frac{\pi_s}{p}.\tag{2}$$

For a nonnegative loss vector X, the upper-tail CVaR at confidence level α averages the loss over the worst probability mass 1−α, allowing for a fractional mass at the quantile [48,49]:

$$R_\alpha(X;w)=\min_{\zeta\ge 0}\Big\{\zeta+\frac{\sum_s w_s (X_s-\zeta)^+}{1-\alpha}\Big\}.\tag{3}$$

**Proposition 1.** Suppose p > 0 and the loss is zero outside D. Then an outage-conditioned confidence level α has the unconditional equivalent

$$\beta=1-p(1-\alpha),\qquad R_\beta(X;\pi)=R_\alpha(X;w),\tag{4}$$

and, at a fixed confidence level,

$$R_\alpha(X;\pi)=\frac{p}{1-\alpha}\,E(X\mid D)\quad\text{whenever } p\le 1-\alpha.\tag{5}$$

*Proof.* At any nonnegative threshold, the unconditional expected excess equals p times the conditional expected excess. Substituting 1−β = p(1−α) into Eq. (3) makes the two minimization objectives equal for every threshold. For Eq. (5), every positive outcome lies within the unconditional tail and zero losses fill the remaining probability mass. ∎

Proposition 1 is used only to calibrate the risk measure across distributions. An outage probability of 0.06 maps conditional confidence 0.90 to unconditional confidence 0.994; using 0.90 in both distributions would dilute the outage tail [Eq. (5)].

### 2.2. Joint feasibility at fixed capacity

The total service allowance ε is divided equally among n members. Monotonicity, positive homogeneity and subadditivity of CVaR under a common conditional distribution [50] give a collective upper bound:

$$R_\alpha\Big(\sum_i U_i;w\Big)\le \sum_i R_\alpha(U_i;w)\le \sum_i \varepsilon_i=\varepsilon.\tag{6}$$

The converse need not hold. Fix capacities K and let the daily recourse set $X_d(K)$ contain the joint dispatch of every outage scenario (four in the reference distribution). Define the smallest attainable worst-member risk as

$$M_d(K)=\min_{x\in X_d(K)}\max_i R_\alpha\big(U_i(x);w\big).\tag{7}$$

An empty physical recourse set gives infinite risk. Otherwise, the equal limits are jointly attainable exactly when $M_d \le \varepsilon/n$ ($\varepsilon/3$ for the reference system), since one dispatch must meet every member's threshold simultaneously. Minimizing the pooled loss risk over exactly the same recourse set gives the collective feasibility measure

$$A_d(K)=\min_{x\in X_d(K)} R_\alpha\Big(\sum_i U_i(x);w\Big).\tag{8}$$

### 2.3. Allocation of a fixed allowance and masked failure

A fixed allowance is distributed using reference critical power and a positive loss multiplier. The reference $P_i^c$ is 60% of a member's training peak (or, on the feeder, 60% of the zone rating) and remains fixed during dispatch, whereas the critical demand in hour t equals 0.6 times the realized load. With γ_i the relative allowance multiplier, smaller values grant less loss per unit of reference power:

$$\varepsilon_i=\varepsilon\,\frac{\gamma_i P_i^{c}}{\sum_j \gamma_j P_j^{c}}.\tag{9}$$

Thus $\varepsilon_i/P_i^c$ is proportional to $\gamma_i$. The allocation depends on the reference load and the stated service standard, not on the installed capacities. Equal and load-proportional allocations are special cases and isolate the roles of critical-load scale and priority.

For unequal positive budgets, keep the physical recourse set and define the normalized joint risk and normalized aggregate risk

$$\hat M_d(K;\varepsilon)=\min_{x\in X_d(K)}\max_i \frac{R_\alpha(U_i(x);w)}{\varepsilon_i},\qquad \hat A_d(K)=A_d(K)/\varepsilon.\tag{10}$$

Subadditivity [Eq. (6)] gives $\hat A_d \le \hat M_d$ on the same feasible set. A **masked local failure** occurs when $\hat A_d \le 1 < \hat M_d$: some dispatch meets the aggregate allowance, yet every dispatch breaches at least one local limit. For a deterministic feeder event, the risk reduces to critical ENS and the same definition applies.

Two remarks clarify the diagnosis. First, if $\hat M_d > 1$, every feasible dispatch violates at least one zone limit; hence the classification does not depend on which aggregate-optimal dispatch the solver returns. Second, if $\hat A_d > 1$, even the best aggregate dispatch exceeds the allowance and no redistribution can help. The intermediate case identifies a shortfall that could only be addressed by changing capacities, locations or network access.

**Fig. 1.** When aggregate service masks a local failure. (a) A failed tie blocks a transfer. (b) Some attainable loss pairs meet the aggregate limit; none meets both local limits. (c) Reference-day demand and renewable supply. (d) Feeder zones in the 72-hour study.

For fixed shares and a feasible physical recourse set, multiplying every allowance by ρ divides the optimal joint ratio by ρ. The largest ratio over a set of dates therefore gives the smallest common scale factor that accommodates every date:

$$\rho^*=\max_{d\in T}\hat M_d(K;\varepsilon),\qquad \hat M_d(K;\rho\,\varepsilon)=\hat M_d(K;\varepsilon)/\rho.\tag{11}$$

The positive part of ρ\* − 1 measures how far the common standard would have to be relaxed at fixed capacities; it is a benchmark against which alternative investments can be compared.

---

## 3. Capacity and dispatch model

### 3.1. Electricity, heat and exchange

Each member can install CHP units, gas boilers, heat pumps, batteries and thermal storage. Converters are rated by input power and stores by energy capacity. In the daily network, members exchange electricity over lossless links and balance heat locally under prescribed renewable availability (Fig. 2).

Let f and g denote CHP and boiler gas inputs, h heat-pump electricity, r renewable utilization, b grid purchases and q net imports. Electricity and heat demands are L and H; storage charging and discharging are c and u, and z is heat rejection. The two curtailment variables refer to critical and ordinary load; power is in kW. For each member and hour (indices suppressed):

$$0.35f+r+b+u_e+q+\ell_c+\ell_o=L+h+c_e,\tag{12}$$

$$0.45f+0.9g+3h+u_h=H+c_h+z,\tag{13}$$

$$f\le \lambda K_f,\quad g\le \lambda K_g,\quad h\le K_p,\quad b\le 20a,\quad r\le \tilde r,\tag{14}$$

$$q_i=\sum_{j\ne i}q_{ij},\qquad q_{ij}=-q_{ji},\qquad |q_{ij}|\le 4\,a_{ij}.\tag{15}$$

Here a indicates utility availability, $a_{ij}$ identifies surviving ties, $\lambda$ scales available gas input, and $\tilde r$ is renewable availability. The grid import limit is 20 kW per member and each live tie carries up to 4 kW in either direction. Critical and ordinary curtailment are bounded by 0.6L and 0.4L, respectively. Heat must balance locally, so a gas restriction reduces both CHP electricity and recoverable heat; replacing that heat with a heat pump competes with the remaining electrical load.

**Fig. 2.** Network and energy conversion. (a) Electricity transfers between microgrids. (b) Local generation, conversion and storage of electricity and heat. (c) Transfer paths available under different connection states. Table 2 specifies the daily scenarios.

### 3.2. Storage dynamics and reserve

For both stores, S denotes end-of-hour energy and B the installed energy capacity. Charging and discharging each have efficiency 0.95 and a power limit of 0.5B per hour. The daily comparison fixes initial and terminal charge at 50%; the linked model fixes charge at 50% at the start and end of a sequence of 72 hourly states, and the checkpoint control additionally fixes charge at 50% at both intervening midnights [Eqs. (16)–(17)]:

$$S_t=S_{t-1}+0.95c_t\Delta t-\frac{u_t\Delta t}{0.95},\qquad 0.2B\le S_t\le B,\tag{16}$$

$$0\le c_t,\,u_t\le 0.5B,\qquad S_{-1}=S_{23}=0.5B.\tag{17}$$

On the anchor day, unused CHP output and battery discharge capability must cover 10% of critical demand. The battery must sustain a reserve contribution $b_R$ for $\tau = 1$ h from its end-of-hour state:

$$0\le b_R\le 0.5B_e-u_e,\qquad \tau b_R\le 0.95(S_e-0.2B_e),\tag{18}$$

$$0.35(K_f-f)+b_R\ge 0.1\times 0.6L.\tag{19}$$

The reserve inequalities apply to the scheduled anchor-day operating point; in emergency dispatch the reserved capacity is available for service. Frequency dynamics are outside this static reserve model.

### 3.3. Investment objective and service constraints

The daily objective prices installed capacity once and operation on 1 October 2019 in benchmark cost units (CU). Gas input costs 0.32 CU/kWh, while critical and ordinary curtailment carry weights of 30 and 2 CU/kWh. V sums charging and discharging through both stores at 0.015 CU/kWh, compared with 0.01 CU/kWh for rejected heat. Capacity enters every scenario at the same value, so the mean and tail weights of 0.98 and 0.02 give it a combined weight of one:

$$C_{i,s}=(c^{cap})^\top K_i+\sum_t\Big[0.32(f+g)+c_t^{b}b+30\ell_c+2\ell_o+0.015V+0.01z\Big]\Delta t,\tag{20}$$

$$J=\sum_i\Big[0.98\sum_s \pi_s C_{i,s}+0.02\,R_{0.9}(C_i;\pi)\Big],\tag{21}$$

$$\min_{K,x_0}\;J\quad\text{s.t.}\quad (K,x_0)\in F_0,\qquad M_d(K)\le \varepsilon/3\ \ (d\in T).\tag{22}$$

The anchor feasible set F₀ contains equipment bounds, dispatch for the intact state and the four outages, reserve, the selected service rule, and an expected emissions ceiling of 350/3 kg per member on the anchor day. Gas input and grid purchases carry emission factors of 0.202 and 0.92 kg/kWh. Additional dates impose outage service and dispatch constraints only. Cost risk uses all five probabilities, whereas the service test conditions on interruption. Eq. (22) states the three-member equal allocation; for other zonal rules, the normalized joint optimum in Eq. (10) must not exceed one, and under pooling the aggregate optimum in Eq. (8) is bounded instead. Supplement A1 lists the notation.

**A note on CU.** CU is a numerical benchmark cost unit defined on the anchor day. It compares designs within the daily study on a common footing and has no conversion to the USD used in the feeder study. Table 3 lists both the CU weight and the capital cost in USD; the two are not linked by an exchange rate. Only the feeder study uses the USD figures, annualized at 6% with fixed O&M as described in Section 5.

With perfect foresight, a failed local test rules out redispatch as a remedy within the model. A feasible schedule may depend on the charge available at outage onset; Supplement S4 tests this dependence by fixing pre-outage actions.

### 3.4. Power delivery and cost on the feeder

We use a balanced radial model [51]. With a fixed branch orientation i→j, p⁺ and p⁻ denote the two nonnegative active transfers in the forward and reverse directions, and Q is the signed reactive flow. If the loss fraction is η, the line contributes (1−η)p⁺ − p⁻ at i and (1−η)p⁻ − p⁺ at j to the active balance, so the sum of the nodal injections absorbs η(p⁺ + p⁻). Voltage drop uses the net sent power, while the branch rating limits gross transfers:

$$v_j=v_i+\delta_{ij}-2\big[r_{ij}(p^+-p^-)+x_{ij}Q\big],\qquad p^++p^-+|Q|\le C_{ij}.\tag{23}$$

In Eq. (23), v is squared voltage with 0.95² ≤ v ≤ 1.05². The continuous regulator increment δ lies in [−0.20, 0.20] on four regulated branches and is zero elsewhere. A prescribed opening removes the voltage equation and sets all branch flows to zero; each radial component has a unit voltage reference. At each bus, incoming reactive flow plus grid, hub and capacitor injections balances outgoing flow and the rated reactive-to-active ratio times served load. Hourly CHP input may change by half its rating. Supplement A5 gives device limits and loss factors.

Each feeder event carries a total allowance of 0.72 h × 3,490 kW = 2,512.8 kWh, i.e. an energy budget equal to 0.72 h of the system peak load. This constructed stress budget holds the aggregate ENS allowance identical across the four allocation rules. The annual feeder cost equals annualized equipment and fixed charges plus 365/3 times the operating cost of a normal 72-hour window. Windows are ranked by total demand less 40% of available renewables under type 2 conditions, and the middle-ranked window with normal inputs is used. Event blocks constrain investment without assigning occurrence probabilities; storage carries across both midnights and returns to its initial half charge after 72 hours.

### 3.5. Scope of the model

Three modelling choices define the reach of the results and are stated here rather than only in the limitations. First, the operator has perfect foresight of demand, renewable availability and interruption timing. A failed test under this assumption is therefore a strong result — no admissible schedule exists even with full information — whereas a passed test is a necessary, not a sufficient, condition for operation under uncertainty. Second, feeder disturbances are deterministic event blocks; they are stress scenarios without estimated probabilities, unlike the probability-weighted daily scenarios. Third, the feeder uses a balanced linearized DistFlow model with fixed loss factors, and the AC check of Section 5.8 is limited to three events with balancing power assumed available at a reference bus. These choices are standard in planning studies, but they matter when the numbers are read as field estimates, and Section 6.4 returns to them.

---

## 4. Selecting operating periods

### 4.1. Energy that can reach a group of loads

Consider a nonempty subset A of members and a contiguous interval I of h hours within outage s. Capacities in this section are sums over A. Let Q be the maximum energy that can enter A across available boundary links during I; internal transfers cancel. N is critical demand net of renewable availability and this bound on imports. For either store, B_j(h) bounds its net energy contribution:

$$N_{A,I,s}=\sum_{i\in A,t\in I}\big(0.6L_{i,s,t}-\tilde r_{i,s,t}\big)\Delta t-Q_{A,I,s},\tag{24}$$

$$B_j(h)=\min(0.5h,\,0.76)K_j,\qquad j\in\{e,h\}.\tag{25}$$

Summing the storage balance gives at most 0.95 × 0.8B = 0.76B of net discharge; the power rating gives an independent limit of 0.5hB over h hours, and the smaller limit applies even with charging inside the interval.

Dropping ordinary load and heat-pump consumption gives an electricity-only deficit E. Substituting the heat balance divided by the heat-pump coefficient of performance gives the coupled deficit T. H with subset and interval indices denotes cumulative heat demand, and these expressions assume full equipment availability:

$$E_{A,I,s}=N_{A,I,s}-0.35hK_f-B_e(h),\tag{26}$$

$$T_{A,I,s}=N_{A,I,s}+\frac{H_{A,I,s}}{3}-0.50hK_f-0.30hK_g-B_e(h)-\frac{B_h(h)}{3}.\tag{27}$$

One unit of CHP fuel can displace 0.45/3 units of heat-pump electricity in addition to producing 0.35 units directly, which gives the coefficient 0.50 in Eq. (27). Taking the larger of the two deficits avoids counting the same curtailed energy twice:

$$Z_{A,s}=\max_{I\subseteq I_s}\{0,\,E_{A,I,s},\,T_{A,I,s}\},\qquad B_d(K)=\max_{A\ne\varnothing}\frac{R_\alpha(Z_A;w)}{|A|}.\tag{28}$$

**Proposition 2 (necessary interval condition).** The daily lower bound $B_d$ in Eq. (28) cannot exceed the minimum feasible worst-member risk $M_d$ in Eq. (7).

*Proof.* Summing Eq. (12) over members and hours cancels internal transfers. With renewables, imports and storage at their upper bounds, dropping ordinary and heat-pump demand gives Eq. (26). Substituting Eq. (13) and relaxing heat rejection gives Eq. (27). Taking the maximum over both deficits and all intervals preserves the lower bound. For each feasible dispatch, the scenario deficit in Eq. (28) is bounded by the sum of the members' critical losses; monotonicity and subadditivity of CVaR [50] bound its risk by the sum of their risks. Dividing by the subset size (equal allowances) or by the sum of the subset's allowances (unequal limits), and maximizing over subsets while minimizing over dispatches, gives the stated bound. ∎

For unequal allowances, use the original scenario-wise subset deficit $Z_A$ in Eq. (28) but normalize its CVaR by the combined allowance of the affected subset:

$$\hat B_d(K;\varepsilon)=\max_{A\ne\varnothing}\frac{R_\alpha(Z_A;w)}{\sum_{i\in A}\varepsilon_i}.\tag{29}$$

By the pointwise energy bound and the monotonicity and subadditivity of CVaR, $R_\alpha(Z_A;w) \le \sum_{i\in A} R_\alpha(U_i;w) \le \left(\sum_{i\in A}\varepsilon_i\right)\max_i R_\alpha(U_i;w)/\varepsilon_i$; maximizing over subsets and minimizing over dispatches proves the normalized bound. For the feeder, allowances are summed over zones intersecting the tested subset; for POOL the whole system is tested. For partial outages, only available imports are credited and fuel inputs are scaled hour by hour. The resulting inequalities separate infeasible investments (Supplement A4.3–A4.4), and the full dispatch block of the selected period is inserted (Fig. 3).

**Fig. 3.** Energy-balance screening. (a) Reference profiles and conditional risk calibration. (b) Electrical and coupled energy deficits during an interruption. (c) Dates selected before the final dispatch check over 358 candidates.

### 4.2. Block selection and termination

**Algorithm 1. Energy-balance-guided C&CG (finite candidate set).**
*Input:* anchor block and objective; candidate set; service allowance; selected subset family and availability profiles; feasibility tolerance; fixed exact-separation order.
*Output:* optimal finite-set capacity and objective, or infeasibility.
1. Initialize the active set as empty; precompute the interval net-demand statistics for every candidate and subset.
2. Solve the restricted capacity master. If infeasible, report infeasibility. Evaluate the analytical bound at the capacity solution on all unenforced candidates.
3. If an analytical violation exceeds tolerance, insert the candidate with the largest positive excess and return to step 2.
4. Otherwise solve the exact separators in the specified order. If any recourse is infeasible or exceeds its budget, insert that candidate and return to step 2.
5. If all remaining candidates pass exact verification, return the incumbent and the restricted-master objective. Repeat the dispatch checks independently and report the audit solves separately.

For m subsets, T slots and s scenarios, direct enumeration tests at most msT(T+1)/2 intervals per candidate. In the daily model, retaining the largest constant per duration reduces subsequent evaluations to msT before tail sorting; the feeder uses zones, outage components and the entire network. Each unsuccessful iteration adds a distinct period. The restricted optimum bounds the full objective from below, and a successful exact pass makes that value attainable. Supplement A4 gives the implementation.

### 4.3. Transferring events to hourly planning

For three-hour slots with constant availability and cost coefficients, averaging power and squared voltage preserves the linear limits. Summing the energy balances preserves slot boundary states and event budgets. Each pair of corresponding hourly CHP inputs in consecutive slots lies three time steps apart. With hourly ramp limit R, each difference is bounded by 3R, hence

$$\big|\bar f_{j+1}-\bar f_j\big|\le \frac{1}{3}\sum_{r=0}^{2}\big|f_{3j+3+r}-f_{3j+r}\big|\le 3R.\tag{30}$$

**Proposition 3 (resolution transfer).** Denote the optimal objective of the same finite-event feeder problem at three-hour and one-hour resolution by J₃\* and J₁\*, respectively. Under the aggregation conditions above, J₃\* ≤ J₁\*. If a restricted hourly master is initialized with the event indices selected by the three-hour solution, and a master-optimal capacity vector admits feasible hourly recourse on the complete candidate set, that vector is optimal for the full hourly problem within solver tolerance.

*Proof.* Averaging preserves the objective, so the coarse optimum bounds the hourly optimum from below. The restricted hourly master also yields a lower bound. Its investment attains that bound if every hourly event admits dispatch. Each failed check adds a distinct event, so the procedure terminates on the finite set. ∎

---

## 5. Case studies

### 5.1. Experimental setup

For Germany–Luxembourg, Spain and France [52,53], hourly records were scaled to 1 October 2019 mean loads of 6, 7 and 8 kW, solar peaks of 9, 7 and 5 kW and wind peaks of 2, 2.5 and 3 kW. The same factors were applied to 359 planning and 302 replay days. Heat profiles were prescribed, with mean heat demands of 5.41, 6.01 and 6.61 kW at the three sites. The French series reported 158,000 MW at 17:00 UTC on 7 July 2020, more than twice either adjacent observation; the two neighbouring values averaged 48,046.5 MW, close to the 49,353 MW reported by RTE [54]. This hour accounted for the only failure of the full-year plan in the raw replay; replacing the spike with the neighbouring mean retained the date and left the planning sample unchanged (S15).

The four daily outages in Table 2 share a 2 kWh risk allowance, i.e. 2/3 kWh per member under equal limits. Their demand and renewable multipliers apply throughout the day, whereas the feeder multipliers apply only during the interruption. The daily grid tariff ranges from 0.45 to 1.00 CU/kWh.

**Table 2. Daily scenarios and feeder disturbances.** Demand, renewable output and fuel availability are multipliers.

| Case | Outage (h) | Probability | Demand | PV/wind | Fuel | Ties |
|---|---|---|---|---|---|---|
| Normal | None | 0.940 | 1.00 | 1.00 | 1.00 | Available |
| Short | 18–19 | 0.030 | 1.00 | 0.85 | 1.00 | Available |
| Intermediate | 17–20 | 0.020 | 1.05 | 0.55 | 1.00 | Available |
| Compound | 16–21 | 0.006 | 1.10 | 0.25 | 1.00 | Available |
| Isolated | 16–21 | 0.004 | 1.10 | 0.25 | 1.00 | Down |
| Type 1 | 18–48 | — | 1.10 | 0.35 | 0.85 | In service |
| Type 2 | 12–60 | — | 1.20 | 0.20 | 0.70 | In service |
| Type 3 | 24–60 | — | 1.15 | 0.25 | 0.60 | One tie open |

Daily hours are inclusive in UTC; feeder intervals exclude the end hour. Factors scale demand, renewable availability and available fuel input; in the isolated case all member ties are open. A dash indicates a deterministic test event.

The IEEE 123-node feeder [55–57], with impedances from [58], retained 123 buses and 122 branches after merging regulator aliases and pruning three unloaded terminals (Fig. 4). Its 85 loaded buses total 3,490 kW; the event allowance in Section 3.4 is 0.72 h of that peak, 2,512.8 kWh. Starting at the largest load, the eight hubs were placed by maximizing the distance to the nearest hub weighted by the square root of demand, and buses were assigned to their nearest hub. For demand and renewable profiles s and w normalized by planning maxima, a bus rated P draws P·s and has 0.40P·w available; critical shares of demand and rating are both 60%. Heat uses a seasonal coefficient of 0.25–0.45 set on the first day D and the same disturbance multiplier as electricity:

$$H_{jt}=P^{rated}_{j}\cdot s_t\,[0.35+0.10\cos(2\pi(D-15)/365.25)].\tag{31}$$

**Fig. 4.** Feeder topology and graded allowances. (a) Filled symbols mark loaded buses and numbered circles mark hubs. The cross indicates the opening of branch 7–8 in type 3 events. (b) Allocation of 2,512.8 kWh among eight zones.

We used 100 evenly spaced pairs from 1,000 window–disturbance combinations for investment and 90 other pairs for replay; some share weather hours. Motivated by prolonged disruptions in Texas [59], we varied the duration of a type 3 disturbance starting at hour 3 on the event 19 profile, preserving its severity and the underlying 72-hour profiles (S38). The CHP price of USD 2,900 per electrical kW [60] gives USD 1,015 per input kW. Battery wear costs 215/(2 × 4,000 × 0.8) = 0.03359 USD/kWh [61]; electricity and gas cost 0.1275 [62] and 0.03317 USD/kWh [63]. Both directions of throughput are charged [64], and capital is annualized at 6% (Table 3).

**Table 3. Capacity and cost assumptions in equipment order.**

| Equipment | Unit | Daily weight (CU/unit) | Max. units per MG | Capital (USD/unit) | Life (yr) | Fixed O&M |
|---|---|---|---|---|---|---|
| CHP | kW | 1.80 | 45 | 1,015.00 | 20 | 2.5% |
| Boiler | kW | 0.35 | 25 | 110.00 | 20 | 1.5% |
| Heat pump | kW | 0.60 | 12 | 400.00 | 15 | 2.0% |
| Battery | kWh | 1.00 | 40 | 406.41 | 12 | 1.5% |
| Heat store | kWh | 0.30 | 40 | 45.00 | 20 | 1.0% |

MG denotes a microgrid; converter ratings measure input power. The daily weight applies once to the installed rating in Eq. (20). Only the feeder uses annualized capital charges and annual fixed O&M as a percentage of capital.

POOL limits total loss; EQ divides the allowance equally; PROP divides it in proportion to reference critical demand; GRAD uses Eq. (9) with hypothetical multipliers 0.50, 0.75 and 1.00 repeated in hub order. Each test fixes the investment and the total allowance. For the reported feeder allocations, total critical ENS was minimized while keeping the worst-zone ratio within 10⁻⁷ of its optimum; cross-rule comparisons use the optimal ratios. Daily runs used single-threaded HiGHS via SciPy 1.18.1 on ARM64 macOS, with primal and dual tolerances of 10⁻⁸. Violations above 10⁻⁶ kWh (absolute limits) and 5 × 10⁻⁶ (normalized limits) were counted. Matplotlib 3.11.2 rendered Figs. 4–10 and the graphical abstract from archived inputs and results.

### 5.2. Local failures under alternative service rules

The pooled investment met the aggregate limit on all 302 replay days, using at most 55.3% of the allowance. Even after optimal redispatch it failed the EQ, PROP and GRAD zone limits on five, six and eight days, respectively (Table 4, Fig. 5a). All were masked failures: the aggregate test passed, yet no dispatch satisfied the three zone limits simultaneously (4,832 investment–rule–day tests, S31). All three zonal investments passed every replay day; the highest worst-zone ratios under their own rules were 0.304 for EQ, 0.074 for PROP and 0.007 for GRAD. GRAD was binding during planning on 15 and 24 January 2019; on its worst replay day, 19 November 2019, the optimal risks of 2.12, 3.96 and 8.06 Wh lay well below allowances of 300, 560 and 1,140 Wh (S34). Under the graded limits, the EQ investment used up to 67.6% of a local allowance, and the GRAD investment cost 0.641% more than POOL (300.4209 vs. 298.5067 CU).

**Table 4. Installed capacity and outcomes under a common graded service test.**

| Scale | Rule | Objective | Units | CHP (kW) | Battery (kWh) | Peak ratio | Failures |
|---|---|---|---|---|---|---|---|
| Daily | POOL | 298.5067 | CU | 51.140 | 3.966 | 1.976 | 8 |
| Daily | EQ | 300.4590 | CU | 52.153 | 4.386 | 0.676 | 0 |
| Daily | PROP | 300.4279 | CU | 52.191 | 4.354 | 0.092 | 0 |
| Daily | GRAD | 300.4209 | CU | 52.303 | 4.191 | 0.007 | 0 |
| Feeder | POOL | 2,829,001.60 | USD/yr | 10,093.38 | 0 | 1.191 | 1 |
| Feeder | EQ | 2,829,691.21 | USD/yr | 10,099.43 | 0 | 3.200 | 2 |
| Feeder | PROP | 2,829,102.44 | USD/yr | 10,094.26 | 0 | 1.320 | 1 |
| Feeder | GRAD | 2,829,187.14 | USD/yr | 10,095.01 | 0 | 1.000 | 0 |

CHP capacity is measured at the fuel input. Daily objectives use benchmark cost units (CU) and feeder objectives use USD per year. Peak ratios and failure counts apply the same graded limits to each investment over 302 days or 100 hourly feeder events.

**Fig. 5.** Local failures in the corrected replay (after the French series correction of Section 5.1). (a) Aggregate and worst-zone ratios on the eight days when the POOL investment exceeded a graded limit; the ratio limit is one. (b) Worst-zone CVaR for the net-peak and full-year investments on the ten net-peak failure days; each microgrid has a limit of 2/3 kWh.

### 5.3. Period selection, siting and access to fuel

Under equal limits of 2/3 kWh per microgrid, the October plan failed on 102 replay days (Table 5). Selecting the two highest-demand days reduced the count to 13; selecting the two days with the highest stressed net demand met the aggregate target every day but left ten local failures. Updating local deficits as equipment changed selected two dates (24 January and 15 January 2019), as did net-peak ranking. The resulting full-year plan cost 1.6283 CU more than the net-peak plan and met every limit (Fig. 5b).

**Table 5. Effect of planning dates and gas assumptions on the 302-day replay under equal limits.**

| Plan | Cost (CU) | CHP (kW) | Battery (kWh) | System failures | Local failures | Masked days | Peak M (kWh) |
|---|---|---|---|---|---|---|---|
| Anchor | 278.3433 | 34.922 | 3.779 | 142 | 157 | 15 | 15.1563 |
| Oct. peak | 280.3850 | 39.160 | 3.071 | 105 | 119 | 14 | 11.4234 |
| Electric bound | 281.2430 | 39.992 | 4.146 | 102 | 127 | 25 | 11.0920 |
| Coupled bound | 281.8070 | 40.022 | 4.078 | 90 | 106 | 16 | 10.2085 |
| October | 282.3076 | 40.535 | 4.147 | 86 | 102 | 16 | 9.7406 |
| Peak pair | 297.1611 | 49.734 | 5.072 | 2 | 13 | 11 | 1.8540 |
| Net peak | 298.8308 | 50.989 | 4.547 | 0 | 10 | 10 | 1.3163 |
| Full year | 300.4590 | 52.153 | 4.386 | 0 | 0 | 0 | 0.2028 |
| Gas 80% | 323.6406 | 65.119 | 4.557 | 0 | 0 | 0 | 0.0000 |

October and Full year use exact verification over their respective windows; Peak pair and Net peak add two dates each; Gas 80% anticipates fuel derating. Failure counts are days, with masked failures included in local failures. M is the optimal worst-member CVaR. Table A3 gives all ratings and original identifiers.

On 22 January 2020, the isolated scenario left microgrid 2 short by 1.957 kWh over the critical interval. With conditional probability 1/15, that scenario occupied two thirds of the worst tenth of the outage distribution and contributed 1.304 kWh to the optimized worst-zone risk of 1.316 kWh. Across the 302 daily sizing problems, the largest CHP increment needed at microgrid 2 was 0.482 kW of fuel input on 19 November 2019 (Fig. 6a). At 35% efficiency this supplies 0.169 kW of electricity, or 2.41% of the 7 kW mean load, and it cleared all ten failures. Adding up to 1.58 kW at either neighbour cleared none while the ties were open (Fig. 6b, S35). Scaling all extensive quantities by 100 reproduced the same dates and normalized ratings (S37).

**Fig. 6.** CHP siting under equal limits. (a) Additional CHP input capacity needed at microgrid 2 on each of the ten days when the net-peak plan failed, November 2019 to January 2020. (b) Peak CVaR over 302 days for additions at a single site; the curves for microgrids 1 and 3 coincide and the dashed line marks 2/3 kWh. (c) Failure counts at full and 80% fuel availability.

The value of local CHP capacity also depended on fuel access [65]. A 20% gas restriction during outages reduced both CHP electricity and recovered heat; electric heating then competed with critical loads for the remaining power, and the full-year plan failed on 128 days. Planning for the restriction raised CHP input capacity from 52.153 to 65.119 kW and the objective by 7.72%, restoring compliance on every replay day (Fig. 6c).

### 5.4. Investment and service on the feeder

The three-hour PROP model selected events 23 and 19. At hourly resolution the investment passed 99 of the 100 events. In event 19, which began on 9 January 2019, zone 8 needed 91.894 kW of heat at hour 57, while available fuel limited CHP heat output to 91.419 kW. With CHP as the zone's sole heat source, relaxing the electrical loss limit could not close the heat deficit. Hourly reoptimization raised the CHP input rating in zone 8 from 338.590 to 340.347 kW; lower ratings elsewhere limited the net increase to 0.57 kW, and annual cost rose by USD 65.60 to USD 2,829,102.44. The revised PROP plan met its limits in all 100 hourly checks.

Each hourly investment met its own service contract over all 100 planning events. Under a common graded contract, EQ failed twice, POOL and PROP once each, and GRAD never (Table 4). GRAD cost USD 185.54 more per year than POOL and USD 504.07 less than EQ. Tightening solver tolerances in the restricted hourly models changed the objectives by less than USD 0.000001 (S16); equipment prices have a larger effect on the estimated premium (S29).

For zone 4, rated at 180 kW, the equal allowance of 314.10 kWh is 3.20 times the graded allowance of 98.17 kWh; the shares fix this ratio. In event 19, minimizing the largest graded ratio for the EQ investment still gave 3.20, with 314.10 kWh unserved in zone 4. Under the same test the zone lost 116.96 kWh with POOL, 129.60 kWh with PROP and 98.17 kWh with GRAD. Switching from PROP to GRAD raised CHP input capacity by 47.83, 7.91 and 18.77 kW at hubs 1, 4 and 7, respectively (Fig. 7a); reductions elsewhere left a net increase of 0.75 kW. During the outage the open ties prevented the zones from sharing the same generators.

**Fig. 7.** CHP location and critical loss. (a) Changes in CHP input capacity from PROP to GRAD; positive bars denote increases. (b) Cumulative critical ENS in zone 4 during event 19; shading marks the interruption and the dotted line the graded allowance.

In event 19, GRAD served 18.79 kWh more than POOL in zone 4 (Fig. 7b). Crediting that zone alone, the USD 185.54 annual premium breaks even at approximately 9.87/f USD per kWh, where f is the number of such events per year. Interruption costs vary with customer mix and duration [66–68]; the scenario frequency and the value of changes elsewhere remain separate inputs (S21, S24, S38). At f = 0.5, 1 and 2 events per year the break-even value is USD 19.75, 9.87 and 4.94 per kWh, respectively.

### 5.5. When local and aggregate limits fail

For the POOL investment under graded limits, the minimum graded ratio rose from 0.987 at 38 hours to 1.072 at 39 hours (Fig. 8a). Over all 14 durations from 39 through 52 hours, the aggregate test passed while the graded test failed. GRAD still met graded limits at 52 hours with a ratio of 0.987. At 48 hours all four plans met the total limit, two met proportional limits, only GRAD met graded limits, and none met equal limits (Fig. 8b). Between 52 and 53 hours, minimum aggregate losses rose from 2,448.64–2,490.91 to 2,645.01–2,686.59 kWh across investments; once all exceeded 2,512.8 kWh, redistributing the allowance could no longer restore service. In the separate 90-event replay, POOL and GRAD failed only event 233, both on aggregate loss (S38).

**Fig. 8.** Service under the duration sweep on the event 19 profile. (a) Each row tests a fixed investment against one zonal rule; amber denotes aggregate feasibility with a breach of the specified local limits. (b) Minimum loss ratios at 48 h; bold entries test each investment under its design rule.

### 5.6. Selecting dispatch blocks and verifying the investment

Chronological C&CG selects the first violation. Ranked C&CG orders dates by decreasing sums of 0.66L − 0.25R over hours 16–21. Screening updates the bound after each investment and reverts to chronological checks when the bound finds no violation. All methods share a stopping rule and an independent final audit. For the 24-date cases we used monthly medoids and extremes; three serial runs rotated method order and timed master construction, screening and separation separately from the final audit.

All methods reached 300.4590 CU (Table 6). Ranking reduced added blocks from 27 to five. Screening selected 24 and 15 January 2019 before the first dispatch call, leaving a single 358-date scan. Relative to ranking, screening saved 8.4% of calls and 19.0% of median runtime: the smaller master saved 0.87 s and separation fell from 5.39 to 4.92 s, while bound updates took 0.007 s. In the five-member case, fixed ranking already selected the binding date; both methods added one block, and median runtime rose from 1.42 s with ranking to 1.45 s with screening. Batched Benders separation with up to four cuts per iteration reached the same objectives as C&CG in 289 and 1,184 exact checks on the two 24-date systems. On the 20-member radial system the monolithic LP and the guided master both reached 1,972.0627 CU with 732,016 and 96,568 variables, respectively (S17, S31).

**Table 6. Daily investment with equal allowances and a common verification rule.**

| MG / days | Selection method | Checks | Blocks | Cost (CU) | Median time (range), s |
|---|---|---|---|---|---|
| 3 / 24 | Sequential C&CG | 42 | 5 | 299.0962 | 2.20 (2.17–2.26) |
| 3 / 24 | Ranked C&CG | 30 | 2 | 299.0962 | 0.91 (0.89–0.95) |
| 3 / 24 | Energy-balance-guided C&CG | 24 | 2 | 299.0962 | 0.83 (0.81–0.83) |
| 5 / 24 | Sequential C&CG | 36 | 4 | 476.0182 | 4.46 (4.44–4.58) |
| 5 / 24 | Ranked C&CG | 25 | 1 | 476.0182 | 1.42 (1.40–1.42) |
| 5 / 24 | Energy-balance-guided C&CG | 24 | 1 | 476.0182 | 1.45 (1.39–1.52) |
| 3 / 358 | Sequential C&CG | 1222 | 27 | 300.4590 | 88.78 (88.15–93.82) |
| 3 / 358 | Ranked C&CG | 391 | 5 | 300.4590 | 7.04 (6.91–8.60) |
| 3 / 358 | Energy-balance-guided C&CG | 358 | 2 | 300.4590 | 5.70 (5.53–5.93) |

MG denotes the number of microgrids. Checks count exact dispatch calls during separation and exclude the independent final audit. Blocks count the added candidate periods. Ranges span three serial runs.

The bound identified 101 of 102 violations for the October plan (Fig. 9a). On 18 December 2019 the bound was 0.6423 kWh, below the 2/3 kWh allowance, while exact dispatch required 0.9100 kWh; the bound credits the full usable storage range regardless of earlier withdrawals and allows imports up to their individual limits. On the feeder, simultaneous transfers can violate voltage limits even if each transfer is feasible alone, and the bound identified 2 of 4, 7 of 18 and 3 of 16 violations in the three feeder portfolios with failures — a weaker performance that reflects the voltage coupling the energy bound does not see.

**Fig. 9.** Screening and computational effort. (a) Bound and exact risk for the October plan; on the highlighted day the bound falls below the allowance while the minimum risk exceeds it, and the dashed line marks equality. (b) Exact calls for 358 dates. (c) Three serial runs per method on a logarithmic time axis with medians labelled; Seq., Rank and EB denote chronological, ranked and energy-balance-guided selection.

### 5.7. Sensitivity to service levels, prices and network operation

The five daily designs spanning 1 to 3 kWh in steps of 0.5 kWh pass a common 2 kWh replay. As the planning allowance increases, the objective falls from 302.0951 to 299.0781 CU and the peak replay ratio rises from below 0.001 to 0.465 (S27). We varied the priority of microgrid 1 across nine settings using multipliers (g, (1+g)/2, 1); the objective varied by 0.0119 CU, while reducing g from 1.00 to 0.10 increased battery capacity at microgrid 1 from 0.901 to 1.478 kWh. The peak ratio under the common rule fell to zero at g = 0.35 and 0.25, then rose to 0.066 at g = 0.10 (Fig. 10). Increasing the battery rating at the priority site did not consistently improve the network service margin. Halving the gas coefficient reduced masked failures for POOL from eight to five, and halving grid tariffs raised them to ten; GRAD passed all four ±50% tests (S36). Under ±50% heat demand in the two-event PROP model, hub 1 varied from 3,400.01 to 3,579.76 kW as capacity shifted between hubs, while total CHP changed by less than 0.5 kW (S28). Four seasonally weighted windows reduced annual costs for both fixed plans by USD 138.42, preserving the USD 185.54 premium; repricing capital in 2024 dollars [69] raised it to USD 249.84, and reoptimizing the two-event, three-hour model with both changes gave USD 206.99 (S29).

**Fig. 10.** Daily service margins. (a) Highest normalized loss over 302 days for each investment and evaluation rule; bold entries use the design rule. (b, c) Battery capacity and peak ratio for nine values of the priority multiplier g; the reference value is 0.50.

### 5.8. Voltage margins in the hourly replay

For each plan in events 19, 22 and 11 we held the optimal graded ratio and total critical ENS fixed, minimized gross transfers and checked the resulting schedule by balanced AC power flow. The reference bus in each connected component supplied or absorbed the difference between scheduled and actual losses. With the original linear limits we found 203 bus-hours outside the voltage band, all for POOL in event 19; the largest excursion was 0.000034 p.u. With the linear band tightened to 0.951–1.049 p.u., all twelve replays stayed within 0.95–1.05 p.u. The ratios in event 19 remained 1.191, 3.200, 1.320 and 1.000 in policy order, and the largest active adjustment at a reference bus rose from 10.85 to 11.41 kW. The AC check assumes that this adjustment is available at the required location and hour (S32); Section 6.4 discusses the implication.

---

## 6. Discussion

### 6.1. What the diagnostic does and does not establish

The diagnostic answers one narrow question: with the installed equipment and the surviving network, does there exist a dispatch that respects every zone's allowance at the same time? If the answer is no and the aggregate optimum is within the total allowance, the shortfall is local, and neither rescheduling nor a different rule for dividing the allowance can remove it [Eq. (10)]. If the minimum aggregate risk itself exceeds the allowance, no redistribution can help. The ρ\* statistic [Eq. (11)] then states how far the standard would have to be relaxed at fixed capacities, without changing the equipment.

This does not identify which zone must receive new capacity; that requires the siting test of Section 5.3. Nor does it claim that operators will find the favourable dispatch under uncertainty: the test is a planning-stage feasibility statement under perfect foresight, so a failure is conclusive while a pass is permissive. The results in Section 5 should be read in the light of those two asymmetries.

### 6.2. Allocating the service allowance

Equity criteria influence both investment [12,14] and restoration [13,15]. Here the total allowance is held fixed and the question is which local commitments the same assets can support. Under the daily benchmark all three zonal plans passed every replay day, and the differences appeared only over the longer feeder interruption: at 48 hours GRAD met graded limits but failed equal limits. An equal energy allowance gives a zone with twice the critical demand half as much time at complete interruption; a proportional rule equalizes loss per unit of reference demand; a priority-weighted rule can express the intended duration of local backup. The choice among them is a service-standard decision, not an outcome of the optimization, and it should be made from the demand behind each connection and the intended duration of local supply. The cost differences were small in our cases (0.641% between GRAD and POOL in the daily study; USD 185.54 per year between GRAD and POOL on the feeder), so the practical reason to choose a rule is the protection it expresses rather than its cost.

### 6.3. Implications for planning and verification

The gap between the local and aggregate thresholds measures how long a change in siting or network access could still matter under the specified disturbance. Once the aggregate service fails, reallocating the allowance cannot restore feasibility; before that point, the binding issue is where capacity sits and whether it can be reached. Screening is most useful when a sustained local deficit identifies the binding date before a net-demand ranking does (S17, S31); on the feeder, where simultaneous transfers can violate voltage limits, the energy bound misses violations that only the exact check detects, and the exact check remains the decisive step.

The planner can use the same two tests on any candidate portfolio before deciding on new equipment: compute the aggregate risk and the worst-zone ratio at fixed capacity, compare both with their allowances, and, if the ratio alone fails, turn to the siting study rather than to a larger uniform addition. In the daily benchmark, 0.482 kW at the isolated site resolved ten failures that up to 1.58 kW at either neighbour did not, because the ties were open. Storage was absent from all four hourly investments at reference prices; in a separate storage-equipped case, carrying charge across midnight reduced critical ENS by 23.5% and 54.5% at 2 and 4 kWh/kW, respectively, relative to a half-charge midnight requirement (S39).

### 6.4. Limitations

The following limitations bound the claims.

1. *Perfect foresight.* The operator knows demand, renewable output and interruption timing. Less information can only restrict the feasible responses, so failures are conclusive but passes are not.
2. *Deterministic feeder events.* Event blocks are stress scenarios without estimated occurrence frequencies. The duration thresholds therefore describe a single onset (hour 3) and a single weather profile; other onsets or profiles could shift them, and no return period is implied.
3. *Synthetic daily benchmark.* The three-microgrid model is a small, scaled test system (6–8 kW mean load, 2 kWh allowance, constructed CU prices). The ×100 scaling check (S37) verifies linear homogeneity, not transferability to utility-scale voltages, gas networks or heat systems; heat balance is local and gas/heat network congestion is omitted.
4. *Linearized feeder and AC check.* Power flow is a balanced linearized DistFlow model with fixed loss factors. The AC check covers three events and 12 replays, relies on a tightened linear band (0.951–1.049 p.u.) to obtain margins within the 0.95–1.05 p.u. band, and assumes balancing power up to 11.41 kW is available at a reference bus at the required time. Without that balancing power the voltage conclusion would need re-examination.
5. *Allowances and prices.* The 0.72-hour feeder budget, the 60% critical share and the CU prices are constructed service and cost assumptions; the daily cost has no currency interpretation. The break-even value of lost load depends on event frequency, which is an input rather than an estimate.
6. *Generalisability.* Results come from one three-member system and one eight-zone feeder with one topology; statements about the relative performance of EQ, PROP and GRAD are conditional on these systems and allowances.
7. *Data and code.* Numerical release 24 is available from the corresponding author on request and includes the processed inputs, optimization scripts, dispatch records and plotting code; no public repository is maintained at the time of writing.

Field application would require outage or interruption statistics, metered critical demand and evidence that each island can supply the balancing adjustment. Those data would also allow the onset time and restoration schedule to be varied jointly with demand, which the present weather-window design does not do.

---

## 7. Conclusions

An investment plan can meet a system-wide ENS allowance and still leave local commitments unmet. In the three-microgrid benchmark, the pooled design met the aggregate allowance on all 302 replay days, yet no dispatch satisfied the equal, load-proportional or priority-weighted zone limits on five, six and eight days. The failure was not a shortage of total energy but the absence of a single dispatch that meets every zone limit at the same time. Moving 0.482 kW of CHP fuel-input capacity to the isolated microgrid — 2.41% of its mean demand — removed ten failures that additions of up to 1.58 kW at either neighbouring site did not.

On the feeder, the same distinction marks how long an interruption the system can absorb under different rules. The pooled design first breached priority-weighted limits at 39 h, designing for those limits extended compliance to 52 h, and at 53 h all four designs exceeded the aggregate allowance. That interval is where location and access to neighbouring supply still matter; beyond it, reallocating the allowance cannot restore service. The diagnostic thus answers a question that aggregate tests leave open — whether redispatch can help at all — before a planner considers new equipment.

Future work includes estimating service limits from utility records, representing interruption timing and restoration uncertainty, and testing the diagnostic on unbalanced three-phase feeders with realistic gas and heat network constraints.

---

## Declarations

**CRediT authorship contribution statement.** Yuankai Zhang: Conceptualization, Methodology, Software, Formal analysis, Data curation, Visualization, Writing – original draft. Guoqing Wang: Conceptualization, Methodology, Supervision, Writing – review & editing. Jianming Zhu: Methodology, Validation, Writing – review & editing. Jun Huang: Validation, Investigation, Writing – review & editing.

**Declaration of competing interest.** The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Funding.** [To be completed by the authors: insert funding source(s) and grant number(s), or, if none, the standard statement "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."]

**Data availability.** The numerical results in this article correspond to numerical release 24, which is available from the corresponding author on reasonable request. It includes processed inputs, optimization scripts, dispatch records, plotting code and checksums. Supplementary sections A1–A5 document the model and data; sections S1–S39 report additional analyses.

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process.** During the preparation of this work the authors used ChatGPT (OpenAI) to assist with language editing and readability, and with code development, testing and plotting scripts. No images were generated or altered by AI. After using this tool, the authors reviewed and edited all content and take full responsibility for the content of the publication.

---

## References

[1] Panteli M, Mancarella P. Influence of extreme weather and climate change on the resilience of power systems: Impacts and possible mitigation strategies. Electric Power Systems Research 2015;127:259–270. https://doi.org/10.1016/j.epsr.2015.06.012

[2] Panteli M, Mancarella P, Trakas DN, Kyriakides E, Hatziargyriou N. Metrics and quantification of operational and infrastructure resilience in power systems. IEEE Transactions on Power Systems 2017;32(6):4732–4742. https://doi.org/10.1109/TPWRS.2017.2664141

[3] Li Z, Shahidehpour M, Aminifar F, Alabdulwahab A, Al-Turki Y. Networked microgrids for enhancing the power system resilience. Proceedings of the IEEE 2017;105(7):1289–1310. https://doi.org/10.1109/JPROC.2017.2685558

[4] Hirsch A, Parag Y, Guerrero J. Microgrids: A review of technologies, key drivers, and outstanding issues. Renewable and Sustainable Energy Reviews 2018;90:402–411. https://doi.org/10.1016/j.rser.2018.03.040

[5] Mashayekh S, Stadler M, Cardoso G, Heleno M. A mixed integer linear programming approach for optimal DER portfolio, sizing, and placement in multi-energy microgrids. Applied Energy 2017;187:154–168. https://doi.org/10.1016/j.apenergy.2016.11.020

[6] Mashayekh S, Stadler M, Cardoso G, Heleno M, Madathil SC, Nagarajan H, et al. Security-Constrained Design of Isolated Multi-Energy Microgrids. IEEE Transactions on Power Systems 2018;33(3):2452–2462. https://doi.org/10.1109/tpwrs.2017.2748060

[7] Wang Z, Hou H, Zhao B, Zhang L, Shi Y, Xie C. Risk-averse stochastic capacity planning and P2P trading collaborative optimization for multi-energy microgrids considering carbon emission limitations: An asymmetric Nash bargaining approach. Applied Energy 2024;357:122505. https://doi.org/10.1016/j.apenergy.2023.122505

[8] Xu Z, Chen Y, Sang L, Qiu H, Wu Z, Ye H. Resilience-oriented planning for microgrid clusters considering P2P energy trading and extreme events. Applied Energy 2025;388:125560. https://doi.org/10.1016/j.apenergy.2025.125560

[9] Li T, Guo X. Optimal hydrogen-assisted resilient schedule of networked multi-energy microgrids under flexible responsive load and risk analysis. Energy 2026;345:139938. https://doi.org/10.1016/j.energy.2026.139938

[10] Seydabadi M, Abedi M, Nafisi H, Gharehpetian GB. Risk-averse resilient joint expansion planning of integrated energy distribution systems with energy hubs. International Journal of Electrical Power & Energy Systems 2025;171:110989. https://doi.org/10.1016/j.ijepes.2025.110989

[11] Nazari Y, Miri SP, Dehghani Arani Z, Gharehpetian GB. Reducing energy not supplied in islanded operation mode of microgrids via optimal load prioritization in distribution expansion planning. Applied Energy 2026;426:128549. https://doi.org/10.1016/j.apenergy.2026.128549

[12] Ezzati F, Dong ZS, Lim G, Jiao J. Resilient microgrid planning for socially vulnerable communities. Applied Energy 2026;410:127434. https://doi.org/10.1016/j.apenergy.2026.127434

[13] Zhou Y, Zamzam AS, Bernstein A. Networked microgrid topology reconfiguration to promote fairness in proactive load shedding. Electric Power Systems Research 2026;253:112557. https://doi.org/10.1016/j.epsr.2025.112557

[14] Lin Y, Wang J, Yue M. Equity-driven distribution power system planning for resilience enhancement. Electric Power Systems Research 2025;241:111197. https://doi.org/10.1016/j.epsr.2024.111197

[15] Sabzi B, Lim GJ, Shi J, Abbasi S. Equitable power grid restoration considering decision maker’s risk tolerance. Computers & Industrial Engineering 2026;212:111751. https://doi.org/10.1016/j.cie.2025.111751

[16] Shen F, Wu Q, Zhao J, Wei W, Hatziargyriou ND, Liu F. Distributed Risk-Limiting Load Restoration in Unbalanced Distribution Systems With Networked Microgrids. IEEE Transactions on Smart Grid 2020;11(6):4574–4586. https://doi.org/10.1109/tsg.2020.2995099

[17] Gholami A, Shekari T, Grijalva S. Proactive Management of Microgrids for Resiliency Enhancement: An Adaptive Robust Approach. IEEE Transactions on Sustainable Energy 2019;10(1):470–480. https://doi.org/10.1109/tste.2017.2740433

[18] Nelson J, Johnson NG, Fahy K, Hansen TA. Statistical development of microgrid resilience during islanding operations. Applied Energy 2020;279:115724. https://doi.org/10.1016/j.apenergy.2020.115724

[19] Mokhtari A, Heydari Tafreshi AM. Operation of Microgrids Under Uncertainty With Critical Loads. IET Generation, Transmission & Distribution 2026;20(1):e70237. https://doi.org/10.1049/gtd2.70237

[20] Cai S, Xie Y, Wu Q, Zhang M, Jin X, Xiang Z. Distributionally robust microgrid formation approach for service restoration under random contingency. IEEE Transactions on Smart Grid 2021;12:4926–4937. https://doi.org/10.1109/TSG.2021.3095485

[21] Pecenak ZK, Stadler M, Mathiesen P, Fahy K, Kleissl J. Robust design of microgrids using a hybrid minimum investment optimization. Applied Energy 2020;276:115400. https://doi.org/10.1016/j.apenergy.2020.115400

[22] Teichgraeber H, Küpper LE, Brandt AR. Designing reliable future energy systems by iteratively including extreme periods in time-series aggregation. Applied Energy 2021;304:117696. https://doi.org/10.1016/j.apenergy.2021.117696

[23] Hilbers AP, Brayshaw DJ, Gandy A. Reducing climate risk in energy system planning: A posteriori time series aggregation for models with storage. Applied Energy 2023;334:120624. https://doi.org/10.1016/j.apenergy.2022.120624

[24] Brown PR, Cole WJ, Mai T. An interregional optimization approach for time series aggregation in continent-scale electricity system models. Energy 2025;324:135830. https://doi.org/10.1016/j.energy.2025.135830

[25] Teichgraeber H, Brandt AR. Clustering methods to find representative periods for the optimization of energy systems: An initial framework and comparison. Applied Energy 2019;239:1283–1293. https://doi.org/10.1016/j.apenergy.2019.02.012

[26] Kotzur L, Markewitz P, Robinius M, Stolten D. Impact of different time series aggregation methods on optimal energy system design. Renewable Energy 2018;117:474–487. https://doi.org/10.1016/j.renene.2017.10.017

[27] Kotzur L, Markewitz P, Robinius M, Stolten D. Time series aggregation for energy system design: Modeling seasonal storage. Applied Energy 2018;213:123–135. https://doi.org/10.1016/j.apenergy.2018.01.023

[28] Benders JF. Partitioning procedures for solving mixed-variables programming problems. Numerische Mathematik 1962;4:238–252.

[29] Geoffrion AM. Generalized Benders decomposition. Journal of Optimization Theory and Applications 1972;10:237–260. https://doi.org/10.1007/BF00934810

[30] Rahmaniani R, Crainic TG, Gendreau M, Rei W. The Benders decomposition algorithm: A literature review. European Journal of Operational Research 2017;259:801–817. https://doi.org/10.1016/j.ejor.2016.12.005

[31] Van Slyke RM, Wets R. L-shaped linear programs with applications to optimal control and stochastic programming. SIAM Journal on Applied Mathematics 1969;17:638–663. https://doi.org/10.1137/0117061

[32] Birge JR, Louveaux FV. A multicut algorithm for two-stage stochastic linear programs. European Journal of Operational Research 1988;34:384 –392. https://doi.org/10.1016/0377-2217(88)90159-2

[33] Magnanti TL, Wong RT. Accelerating Benders decomposition: Algorithmic enhancement and model selection criteria. Operations Research 1981;29:464–484.

[34] Hooker JN, Ottosson G. Logic-based Benders decomposition. Mathematical Programming 2003;96:33–60. https://doi.org/10.1007/s10107-003-0375-9

[35] Codato G, Fischetti M. Combinatorial Benders’ cuts for mixed-integer linear programming. Operations Research 2006;54(4):756–766. https://doi.org/10.1287/opre.1060.0286

[36] Zeng B, Zhao L. Solving two-stage robust optimization problems using a column-and-constraint generation method. Operations Research Letters 2013;41:457–461. https://doi.org/10.1016/j.orl.2013.05.003

[37] Masternak C, Meunier S, Brisset S, Reinbold V. Microgrid sizing and energy management using Benders decomposition algorithm. Sustainable Energy, Grids and Networks 2024;38:101314. https://doi.org/10.1016/j.segan.2024.101314

[38] Pereira MVF, Pinto LMVG. Stochastic optimization of a multireservoir hydroelectric system: A decomposition approach. Water Resources Research 1985;21:779–792. https://doi.org/10.1029/WR021i006p00779

[39] Constante-Flores GE, Conejo AJ. Security-constrained unit commitment: A decomposition approach embodying Kron reduction. European Journal of Operational Research 2024;319:427–441. https://doi.org/10.1016/j.ejor.2023.06.013

[40] Jabr RA. Robust transmission network expansion planning with uncertain renewable generation and loads. IEEE Transactions on Power Systems 2013;28:4558–4567. https://doi.org/10.1109/TPWRS.2013.2267058

[41] Zhang C, Jian J, Yang L. A two-stage distributionally robust CVaR-constrained framework and its approximations for self-scheduling microgrid. International Journal of Electrical Power & Energy Systems 2025;168:110653. https://doi.org/10.1016/j.ijepes.2025.110653

[42] Sharafi Lari D, Nafar M, Abbasi AR, Bahmani-Firouzi B. Probabilistic scheduling of microgrid resilience: Integrating renewables, storages and demand response in unit commitment and reconfiguration. International Journal of Electrical Power & Energy Systems 2025;168:110710. https://doi.org/10.1016/j.ijepes.2025.110710

[43] Ghasemi AA, Gitizadeh M, Norouzi M. Improving resilience of networked multi-energy carrier microgrids through proactive scheduling. International Journal of Electrical Power & Energy Systems 2025;165:110510. https://doi.org/10.1016/j.ijepes.2025.110510

[44] Rossmann R, Luedtke JR, Roald L. Investments in distribution grid resiliency: A stochastic programming model for dynamic microgrid design. International Journal of Electrical Power & Energy Systems 2026;174:111521. https://doi.org/10.1016/j.ijepes.2025.111521

[45] Liu H, Pan K. A data-adaptive robust load restoration algorithm for networked microgrids within a transactive energy framework. International Journal of Electrical Power & Energy Systems 2026;177:111802. https://doi.org/10.1016/j.ijepes.2026.111802

[46] Sepúlveda-Mora SB, Hegedus S. Resilience analysis of renewable microgrids for commercial buildings with different usage patterns and weather conditions. Renewable Energy 2022;192:731–744. https://doi.org/10.1016/j.renene.2022.04.090

[47] Masrur H, Sharifi A, Islam MR, Hossain MA, Senjyu T. Optimal and economic operation of microgrids to leverage resilience benefits during grid outages. International Journal of Electrical Power & Energy Systems 2021;132:107137. https://doi.org/10.1016/j.ijepes.2021.107137

[48] Rockafellar RT, Uryasev S. Optimization of conditional value-at-risk. The Journal of Risk 2000;2(3):21–41. https://doi.org/10.21314/jor.2000.038

[49] Rockafellar R, Uryasev S. Conditional value-at-risk for general loss distributions. Journal of Banking & Finance 2002;26(7):1443–1471. https://doi.org/10.1016/s0378-4266(02)00271-6

[50] Artzner P, Delbaen F, Eber J, Heath D. Coherent Measures of Risk. Mathematical Finance 1999;9(3):203–228. https://doi.org/10.1111/1467-9965.00068

[51] Baran ME, Wu FF. Optimal sizing of capacitors placed on a radial distribution system. IEEE Transactions on Power Delivery 1989;4(1):735– 743. https://doi.org/10.1109/61.19266

[52] Wiese F, Schlecht I, Bunke W, Gerbaulet C, Hirth L, Jahn M, et al. Open Power System Data – Frictionless data for electricity system modelling. Applied Energy 2019;236:401–409. https://doi.org/10.1016/j.apenergy.2018.11.097

[53] [dataset] Open Power System Data. Data package time series, version 2020-10-06. 2020. https://doi.org/10.25832/time_series/2020-10-06

[54] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

[55] Kersting WH. Radial distribution test feeders. IEEE Power Engineering Society Winter Meeting 2001;2:908–912. https://doi.org/10.1109/PESW.2001.916993

[56] EPRI. OpenDSS examples, documentation and IEEE distribution test cases. https://opendss.epri.com/ExamplesDocsandTestCases.html (accessed 17 December 2026).

[57] Mostafa HAAM. Zonal Energy Management and Optimization System (ZEMOS) for Smart Grid Applications. PhD thesis, University of Waterloo, 2014, Appendix B, Tables B.1–B.3. https://central.bac-lac.gc.ca/.item?app=Library&id=TC-OWTU-8634&oclc_number=892200163&op=pdf

[58] Coelho FCR. Alocação de geração distribuída em sistemas de distribuição de energia elétrica via metaheurística empírica discreta. PhD thesis, Universidade Federal de Juiz de Fora, 2018, IEEE 123-node test-feeder impedances appendix. https://repositorio.ufjf.br/jspui/bitstream/ufjf/6506/1/franciscocarlosrodriguescoelho.pdf

[59] Federal Energy Regulatory Commission, North American Electric Reliability Corporation and Regional Entities. The February 2021 Cold Weather Outages in Texas and the South Central United States. Final report; November 2021. https://www.ferc.gov/sites/default/files/2021-11/Cold%20Weather%20Report_%20November%202021.pdf

[60] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, Table 2-4, 100-kW plant (2013 USD). https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

[61] National Renewable Energy Laboratory (now National Laboratory of the Rockies). Annual Technology Baseline 2024b: Commercial Battery Storage, Table 1 (2022 USD). https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage (accessed 17 December 2026).

[62] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average (12.75 cents/kWh). https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html (accessed 17 December 2026).

[63] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/NG_SUM_LSUM_A_EPG0_PCS_DMCF_A.htm

[64] Cardoso G, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur L. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059–1069. https://doi.org/10.1016/j.apenergy.2018.09.185

[65] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011–8023 (in Chinese). https://doi.org/10.13334/j.0258-8013.pcsee.240835

[66] Leahy E, Tol RSJ. An estimate of the value of lost load for Ireland. Energy Policy 2011;39:1514–1520. https://doi.org/10.1016/j.enpol.2010.12.025

[67] Gorman W. The quest to quantify the value of lost load: A critical review of the economics of power outages. The Electricity Journal 2022;35:107187. https://doi.org/10.1016/j.tej.2022.107187

[68] Gibbons C, Sergici S. Value of lost load study for the ERCOT region. The Brattle Group, 2024. Table ES.1. https://www.brattle.com/wp-content/uploads/2024/09/Value-of-Lost-Load-Study-for-the-ERCOT-Region.pdf

[69] US Bureau of Labor Statistics. Historical Consumer Price Index for All Urban Consumers (CPI-U). US city average, all items, annual averages, 1982–84 = 100. December 2024. https://www.bls.gov/cpi/tables/supplemental-files/historical-cpi-u-202412.pdf
