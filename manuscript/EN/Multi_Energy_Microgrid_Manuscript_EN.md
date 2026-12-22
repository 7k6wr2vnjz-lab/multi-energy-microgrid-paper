# Resilience planning of networked multi-energy microgrids with zonal critical load service constraints

Yuankai Zhang

School of Engineering Science, University of Chinese Academy of Sciences, Beijing, China

## Highlights

- Optimal redispatch leaves eight local failures in 302 days after pooled planning.
- The same CHP addition removes ten failures at one site and none at two others.
- Graded planning meets all local limits in 100 constructed feeder events.
- A 48-hour stress test separates local shortages from system-wide scarcity.
- Energy-balance screening cuts recourse blocks from five to two versus ranking.

## Abstract

A fault can leave a microgrid short of power even when neighbouring units have spare capacity. We investigate whether redispatch can meet critical load requirements in every zone when investment decisions are based on a system-wide resilience target. For each capacity portfolio, we solve two dispatch problems under identical operating constraints. One minimizes aggregate loss. The other minimizes the largest fraction of any zone’s loss allowance used under a common dispatch. In a three-microgrid benchmark, the portfolio planned against aggregate risk meets the system-wide limit on all 302 quality-controlled test days. Even with perfect foresight, no dispatch meets all zonal limits on eight of those days. In a separate siting experiment, adding 1.053 kW of combined heat and power fuel-input capacity at the isolated microgrid eliminates all ten failures of a design based on net demand. The same addition at either neighbouring site eliminates none. On a linearized 123-bus feeder, all four portfolios meet the system-wide limit during a simulated 48-hour interruption. Only the portfolio planned with priority-weighted zonal limits meets every local requirement. Testing whether redispatch can close a local shortfall helps planners identify where additional capacity must remain accessible during an outage.

**Keywords:** Networked multi-energy microgrids; resilience planning; critical loads; zonal service constraints; conditional value-at-risk; capacity siting

## Nomenclature

**Abbreviations:** CHP — combined heat and power; COP — coefficient of performance; C&CG — column-and-constraint generation; CU — benchmark cost unit; CVaR — conditional value-at-risk; ENS — energy not served; GB — gas boiler; HP — heat pump; IES — integrated energy system; LP — linear program; OPSD — Open Power System Data; PV — photovoltaics; SOC — state of charge; TES — thermal energy storage; UTC — Coordinated Universal Time.

**Indices and sets:** $i,j$, members or nodes (in the feeder model); $d$, date; $s$, joint scenario; $t$, hour or dispatch slot; $D$, outage-scenario set; $\mathcal T$, candidate-date set; $A$, nonempty subset of members; $I$, contiguous time interval; $I_s$, outage-hour set; $n$, number of members; $h$, interval duration (h).

**Risk and service:** $P_i^c$, reference critical power (kW); $\gamma_i$, relative loss allowance multiplier; $\widehat M_d,\widehat A_d,\widehat B_d$, budget-normalized risk and screening metrics;  $\pi_s$, unconditional scenario probability; $p$, total outage probability; $w_s$, conditional scenario weight; $\alpha,\beta$, conditional and calibrated unconditional CVaR confidence; $\varepsilon,\varepsilon_i$, total and member critical-energy allowances (kWh); $e$, equal member allowance (kWh); $U_{is},U_s$, member and pooled critical ENS (kWh); $R_\alpha$, CVaR operator; $M_d(K)$, exact minimum worst-member risk; $A_d(K)$, exact minimum pooled risk; $B_d(K)$, lower bound on member risk; $\theta_s$, tail-envelope weight.

**Capacity and operation:** $K$, investment capacity vector; $K_f,K_g,K_p$, CHP, boiler and heat-pump input ratings (kW); $K_e,K_h$, electrical and thermal storage ratings (kWh); $f,g,h$, CHP fuel, boiler fuel and heat-pump electrical input (kW); $L,H$, electricity and heat demand (kW); $r,\bar r$, utilized and available renewable power (kW); $b,\bar b$, purchased power and its availability limit (kW); $q_{ij},q_i$, bilateral transfer and net import (kW); $c,u,S$, charging power, discharge power and SOC; $B$, installed storage energy rating; $\ell^c,\ell^o$, critical and ordinary load curtailment (kW); $z,\zeta$, heat rejection and risk threshold; $b^R$, battery reserve (kW); $\tau$, reserve duration (h); $\lambda$, fuel availability fraction; $\Delta t$, time step (h); $a,a_{ij}$, grid and tie availability indicators.

**Screening and economics:** $N_{AIs}$, net critical demand (kWh); $Q_{AIs}$, boundary import upper bound (kWh); $E_{AIs},T_{AIs}$, electrical and coupled deficit (kWh); $Z_{As},L_{As}$, maximum scenario interval deficit; $\overline B_j(h)$, storage contribution upper bound; $C_{is}$, scenario cost; $J$, objective; $c^{cap}$, unit capacity charge; $c_t^b$, grid energy tariff; $V$, throughput. In the feeder, $P,Q$ denote active and reactive power, $v$ squared per-unit voltage, and $r_{ij},x_{ij}$ equivalent impedances.

## 1. Introduction

### 1.1. Background and motivation

When a tie line trips, a hospital district can lose access to generators that still have unused capacity. A planner looking only at the total energy curtailed across the network may see an acceptable outcome. The operator faces a more specific question. Can the remaining generators, converters and stores serve all critical areas within their individual limits at the same time?

The answer determines whether to change the operating schedule or the investment plan. Suppose one dispatch meets a system-wide target but concentrates curtailment in one district. Another dispatch might redistribute the same loss and satisfy every district. If even the best joint dispatch exceeds a local limit, changing the order in which loads are served cannot close the gap. The planner must then revisit capacity, interconnection or the service commitment itself.

We use *critical-service area* for the electrical area to which a service limit applies. It corresponds to one member in the daily benchmark and one zone in the feeder model. Hospitals and emergency coordination centres motivate the question. The experiments use scaled regional profiles with mean member loads of 6–8 kW and a separate eight-zone feeder with 3,490 kW of rated demand. The service limits apply to the aggregate critical load in each area. Individual facilities would require separate load measurements and continuity criteria.

### 1.2. Literature and planning question

Resilience metrics describe how deeply and for how long an interruption affects supply \[1,2\]. Interconnecting microgrids can reduce that loss by giving neighbours access to spare generation \[3,4\]. The value of a particular generator nevertheless depends on which links survive. With combined heat and power (CHP), a fuel interruption also reduces recovered heat. Replacing that heat electrically competes with critical electrical demand. Equipment sizing and placement \[5,6\], energy trading \[7\] and scheduling under extreme conditions \[8,9\] therefore shape the service attainable in each area.

Work on socially vulnerable communities \[10\] and fair load shedding \[11\] has made the distribution of interruptions an explicit planning and operating concern. Restoration, preventive scheduling and microgrid formation address related choices under uncertain disruptions \[12–16\]. Our question arises once a service authority has assigned a maximum tolerable loss to each area. A measure of dispersion can be small when every area exceeds its limit. Conversely, unequal curtailment may be permissible when loads and commitments differ. The largest ratio of loss to allowance answers the compliance question directly. Minimizing that ratio over a shared dispatch also gives operators every opportunity to remedy a local shortfall before it is attributed to the investment plan.

Selecting operating periods creates a second difficulty. A period that contributes little to annual cost can determine the minimum capacity at an isolated hub. Studies of representative periods, extreme conditions and storage chronology \[17–23\] show why the time structure of demand matters. Here the critical period can change when capacity moves from one site to another. We therefore use the current investment to identify intervals in which a connected group of loads cannot receive enough energy. Benders methods return information about recourse through cuts \[24–31\]. We use column-and-constraint generation (C&CG) \[32\] to add all variables and constraints of a selected period. Related applications include microgrid sizing, hydro scheduling and network expansion \[33–36\]. Table 1 compares the decisions addressed in these studies. Exact dispatch over the candidate set determines when the search ends.

Table 1. Planning questions in related work and in the present comparison.

| Studies | Decision or metric | Link to local service |
|:--|:--|:--|
| \[1,2\] | Depth and duration of disruption | Quantify loss over time |
| \[5,6\] | Equipment sizing and placement | Determine which resources can supply a site |
| \[10\] | Microgrid planning for vulnerable communities | Incorporate differences in community vulnerability |
| \[11\] | Reconfiguration for fair load shedding | Change the distribution of curtailed load |
| \[18,19,23\] | Selection and aggregation of operating periods | Represent extremes and intertemporal restrictions |
| \[32,33\] | Decomposition of planning and dispatch | Enforce recourse for candidate investments |
| This study | Fixed-total allowances and two independent dispatch tests | Determine whether any schedule meets all local limits after investment |

### 1.3. Research questions and contributions

We examine three decisions that arise when a system-wide allowance is translated into local service commitments (Fig. 1). The daily benchmark assigns conditional probabilities to outage scenarios. The feeder benchmark uses deterministic event budgets because occurrence rates are unavailable for its constructed interruptions.

(1) **Can redispatch repair a local shortfall?** We solve two dispatch problems on the same physical network. One tests the collective allowance. The other tests all local allowances simultaneously. Comparing their optima identifies failures that persist across alternative operating schedules.

(2) **Where should the next unit of capacity be installed?** We hold the total loss allowance fixed and compare pooled, equal, load-proportional and priority-weighted planning. A separate experiment places the same CHP increment at each of three sites in turn. The feeder study tests whether the resulting service distinction persists with voltage limits, reactive power, losses and cross-day storage.

(3) **Which periods constrain the investment?** An energy balance over a group of members and consecutive hours identifies periods that require a full dispatch block. We compare this rule with chronological selection and a fixed ranking, using the same final feasibility test in each case.

![Figure 1](v10_assets/Figure_01.png)

Fig. 1. Critical-load protection and the two model scales. (a) Hypothetical critical-service areas with interrupted electricity delivery; (b) deterministic normalized ENS geometry illustrating a pooled pass and simultaneous local failure; (c) original anchor-day aggregate critical demand and renewable availability in the daily tier; (d) original IEEE 123-node balanced-equivalent feeder topology, with colour-coded zones and square hub markers (schematic tree embedding). The two model scales address the same local-service question under different scenario interpretations. ChatGPT (OpenAI) assisted with the schematic layout and plotting code.

Section 2 defines the service tests. Sections 3 and 4 describe the physical model and block selection. Section 5 reports the case design, results and planning implications. Section 6 concludes.

## 2. Problem statement: critical-load risk and member service

### 2.1. Outage-conditioned risk

Let i, d, s and t index members, dates, joint scenarios and hours. An outage scenario belongs to D if grid access is lost for at least one hour. We use unconditional probabilities π, outage probability p and conditional weights w. Critical energy not served U includes all hours of a scenario day, including any unmet load outside the interrupted hours. The time step is one hour. We suppress the date index where unambiguous.

$$
\begin{gathered}p = \sum_{s \in D}\pi_{s},\quad w_{s} = \pi_{s}/p,\\ U_{is} = \sum_{t}\ell_{ist}^{c}\Delta t,\quad U_{s} = \sum_{i}U_{is}\end{gathered}\tag{1}
$$

For a nonnegative loss vector X, upper-tail CVaR is the average loss over the worst probability mass 1−α. The expression below handles discrete losses by taking the required fraction of the mass at a quantile \[37,38\]. A nonnegative threshold suffices here.

$$
R_\alpha(X;w)=\min_{\zeta\ge 0}\left\{\zeta+\frac{\sum_s w_s(X_s-\zeta)_+}{1-\alpha}\right\}.\tag{2}
$$

**Proposition 1.** Suppose p is positive and the loss is zero outside D. An outage-conditioned confidence level α has the following unconditional equivalent.

$$
\beta = 1 - p(1 - \alpha),\quad\quad R_{\beta}(X;\pi) = R_{\alpha}(X;w)\tag{3}
$$

At a fixed confidence level, a second relation holds when the outage probability is no larger than the tail mass.

$$
R_{\alpha}(X;\pi) = \frac{p}{1 - \alpha}\, E(X \mid D),\quad\quad p \leq 1 - \alpha\tag{4}
$$

**Proof.** At any nonnegative threshold, the unconditional expected excess equals p times the conditional expected excess. Substituting 1−β = p(1−α) into Eq. (2) makes the two minimization objectives equal for every threshold. For Eq. (4), every positive outcome fits within the unconditional tail and zero losses fill any remaining probability mass.

The calibration in Proposition 1 requires zero loss in every intact state. We use outage-conditioned losses directly in the planning constraints. The unconditional formulation serves as a cross-check. At each reported calibration solution we record intact-state curtailment before comparing the two risk measures. If an intact state carries positive loss, its contribution must enter the unconditional calculation explicitly. Agreement at a particular solution establishes the check for that solution, whereas equivalence of the full feasible sets requires the premise throughout the feasible domain.

### 2.2. A common dispatch for all members

The total service allowance ε is divided equally among n members (n = 3 in the reference system). Monotonicity, positive homogeneity and subadditivity apply under the same conditional distribution \[39\]. Local budgets therefore imply a collective upper bound; in Eq. (5) the reference example uses n = 3.

$$
R_{\alpha}\left( \sum_{i}U_{i};w \right) \leq \sum_{i}R_{\alpha}(U_{i};w) \leq \sum_{i}\varepsilon_{i} = \varepsilon\tag{5}
$$

The converse need not hold. Fix capacities K and let the daily recourse set include the joint dispatch of every outage scenario (four in the reference distribution). Define the smallest attainable worst-member risk as

$$
M_{d}(K) = \min_{x \in X_{d}(K)}\max_{i}R_{\alpha}(U_{i}(x);w)\tag{6}
$$

For empty recourse, M is infinite. With equal budgets, all members can be served within their allowances exactly when M ≤ ε/n (ε/3 for the reference system). A shared upper bound on the member CVaRs, with a separate threshold and excess vector for each member, couples the members through a common feasible dispatch. For positive unequal allowances, the same test can be expressed by minimizing the maximum ratio of risk to allowance.

Minimizing the pooled loss risk over exactly the same recourse set gives the collective feasibility measure.

$$
A_{d}(K) = \min_{x \in X_{d}(K)}R_{\alpha}\left( \sum_{i}U_{i}(x);w \right)\tag{7}
$$

### 2.3. Service allowances for areas of different priority

The equal-budget case makes it possible to isolate the effect of member-level service constraints. In a regional network, however, an area containing an essential facility may require a stricter service standard per unit of critical demand than other areas. Let $P_i^c>0$ be a fixed reference value of critical electrical load and $\gamma_i>0$ a relative loss allowance multiplier, with smaller $\gamma_i$ indicating a stricter standard. A fixed total allowance can be distributed as

$$
\varepsilon_i=\varepsilon\frac{\gamma_iP_i^c}{\sum_j\gamma_j P_j^c}.\tag{8}
$$

Thus $\varepsilon_i/P_i^c$ is proportional to $\gamma_i$. The allocation depends on the reference load and the stated service standard, not on the installed capacities. The equal and load-proportional allocations isolate the roles of critical-load scale and priority.

For unequal positive budgets, retain the physical recourse set and define the normalized joint risk

$$
\begin{gathered}\widehat M_d(K;\boldsymbol\varepsilon)=\min_{x\in X_d(K)}\max_i\frac{R_\alpha(U_i(x);w)}{\varepsilon_i},\\ \widehat A_d(K)=A_d(K)/\varepsilon .\end{gathered}\tag{9}
$$

Subadditivity in Eq. (5) gives $\widehat A_d\le\widehat M_d$ for the same feasible set. A masked failure occurs when $\widehat A_d\le1<\widehat M_d$. For a deterministic feeder event, risk reduces to critical ENS.

A fixed portfolio admits three operational outcomes. If the least attainable aggregate risk exceeds the system allowance, even an operator free to direct the shortfall to any area cannot meet the collective target. If the minimum worst-area ratio is at most one, there is a common schedule that satisfies every commitment. The remaining case is a masked local failure. Some schedule meets the aggregate target, yet every schedule violates at least one local limit. The identity of the affected area may change across schedules.

This last distinction makes pooled investment followed by optimal redispatch a useful operational benchmark. We freeze the capacity and location decisions of the pooled plan, give the operator full knowledge of each event, and minimize the worst local ratio again. A different priority order cannot improve on this minimum under the same physical constraints and information. When the recourse set is empty, we record physical infeasibility separately.

**Uniform relaxation of the service limits.** The optimum also has a direct interpretation in units of the planning standard. Hold the capacities and the shares of the total allowance fixed. Multiplying every allowance by the same positive factor divides the optimal worst-area ratio by that factor. Consequently, the largest optimal ratio over the evaluation set is the infimum of positive uniform multipliers that makes every period locally feasible, provided physical recourse exists in each period.

$$
\rho^*=\max_{d\in\mathcal T}\widehat M_d(K;\boldsymbol\varepsilon),\quad \widehat M_d(K;\rho\boldsymbol\varepsilon)=\widehat M_d(K;\boldsymbol\varepsilon)/\rho.
$$

The positive part of ρ* − 1 measures how much the common standard would have to be relaxed if investment could not change. To see this, multiply each denominator in Eq. (9) by ρ. The same positive factor can be taken outside both the maximum and the minimum. Simultaneous compliance in every period then requires ρ ≥ ρ*. The test changes no dispatch constraints other than the evaluated allowances. It gives a reference point for comparing investment options under the original standard.

## 3. Mathematical formulation

### 3.1. Electricity and heat

Each member can install CHP and gas boilers, heat pumps, batteries and thermal storage. The conversion capacities are measured on the input side, and storage capacities by stored energy. Renewable availability is prescribed. In the daily reference network, members exchange electricity through lossless links and balance heat locally (Fig. 2).

![Figure 2](v9_assets/Figure_02.png)

Fig. 2. Networked integrated energy systems and outage-dependent connectivity. (a) Reference three-member electricity-sharing network; the equipment pictograms are illustrative, not site-specific installations. (b) Member-level energy hub with distinct electricity, gas and heat pathways, CHP/boiler conversion efficiencies, heat-pump COP, storage and critical/ordinary loads. (c) Grid and tie availability for the reference and augmented outage scenarios. Crossed indicators and dashed red ties denote unavailable connections. ChatGPT (OpenAI) assisted with the schematic layout and plotting code.

Let f and g denote CHP and boiler gas inputs, h heat pump electricity, r renewable utilization, b grid purchases and q net imports. The electricity and heat demands are L and H. Storage charging and discharging are c and u, and z is heat rejection. The two curtailment variables refer to critical and ordinary load. Power is in kW.

$$
0.35f + r + b + u_{e} + q + \ell^{c} + \ell^{o} = L + h + c_{e}\tag{10}
$$

$$
0.45f + 0.9g + 3h + u_{h} = H + c_{h} + z\tag{11}
$$

$$
f\le\lambda K_f,\quad g\le\lambda K_g,\quad h\le K_p,\quad b\le20a,\quad r\le\bar r.\tag{12}
$$

$$
q_i=\sum_{j\ne i}q_{ij},\qquad q_{ij}=-q_{ji},\qquad |q_{ij}|\le4a_{ij}.\tag{13}
$$

In Eqs. (10)–(13), the indices for time and scenario are suppressed. The grid indicator a equals one when imports are available and zero during disconnection. The tie indicator $a_{ij}$ acts in the same way for bilateral exchange. A positive $q_{ij}$ denotes an import into i from j, and $q_i$ is the sum of those imports. Equation (11) requires heat demand to be met locally in every hour. CHP fuel contributes to both balances. If a gas shortage reduces heat recovery, operating the heat pump can absorb electricity that would otherwise serve critical demand. Here λ scales the available gas input. Both classes of curtailment are bounded by their respective demand. The daily model treats power exchanges as lossless.

### 3.2. Storage and reserve

Both storage devices have end-of-hour state S and installed energy rating B. Charge and discharge efficiencies are each 0.95 and the corresponding power limits are 0.5B per hour. The matched daily reference comparison imposes 50% initial and terminal charge. The consecutive-event model links 72 hourly states with 50% charge at the initial and final boundaries; a daily-checkpoint control adds the identical 50% condition at intermediate midnights. The latter is a restriction of the linked model's feasible set.

$$
\begin{gathered}S_{t} = S_{t - 1} + 0.95c_{t}\Delta t - u_{t}\Delta t/0.95,\\ 0.2B \leq S_{t} \leq B\end{gathered}\tag{14}
$$

$$
0 \leq c_{t},u_{t} \leq 0.5B,\quad\quad S_{- 1} = S_{23} = 0.5B\tag{15}
$$

On the anchor date, upward headroom must cover 10% of critical demand. Battery reserve is bounded by unused discharge power and by end-of-hour energy for a sustained response of τ = 1 h. Available CHP headroom supplies the balance.

$$
0 \leq b^{R} \leq 0.5B_{e} - u_{e},\quad\quad\tau b^{R} \leq 0.95(S_{e} - 0.2B_{e})\tag{16}
$$

$$
0.35(K_{f} - f) + b^{R} \geq 0.1 \times 0.6L\tag{17}
$$

The reserve inequalities apply to the scheduled anchor-day operating point. In emergency dispatch, the reserved capacity is available for service; frequency dynamics are outside this static reserve model.

### 3.3. Cost and historical constraints

The anchor date is 1 October 2019. The vector cᶜᵃᵖ contains capacity charges per unit. Scenario cost C includes the same capacity charge in every scenario, so the charge enters the weighted objective once. The cost term combines the mean and the sum of member cost CVaRs under the unconditional distribution \[7\]. V is total storage throughput and the superscript b identifies the grid tariff.

$$
\begin{gathered}C_{is} = (c^{cap})^{\top}K_{i} + \sum_{t}\bigl[ 0.32(f + g) + c_{t}^{b}b \\ \quad + 30\ell^{c} + 2\ell^{o} + 0.015V + 0.01z \bigr]\Delta t\end{gathered}\tag{18}
$$

$$
J = \sum_{i}\left\lbrack 0.98\sum_{s}\pi_{s}C_{is} + 0.02R_{0.9}(C_{i};\pi) \right\rbrack\tag{19}
$$

$$
\begin{gathered}\min_{K,x_{0}}J\quad s.t.\quad(K,x_{0}) \in \mathcal{F}_{0},\\ M_{d}(K) \leq \varepsilon/3\quad(d \in \mathcal{T})\end{gathered}\tag{20}
$$

The anchor-day constraints cover five scenarios, member risk and reserve requirements, and an expected emissions cap of 350/3 kg per member. The gas and purchased-electricity emission factors are 0.202 and 0.92 kg/kWh, respectively. Additional dates enforce the four outage-scenario service constraints without an emissions cap.

### 3.4. Modeling assumptions and operating boundaries

Capacity is shared across planning periods. The operating decisions within each period use the realized profiles and grid, tie and fuel availability. The anchor-day reserve and emissions constraints govern the scheduled operating point. The additional emergency blocks test service with the installed capacity available for use. Their feasibility establishes neither compliance with a separate emissions cap on every day nor the ability to maintain an unused reserve throughout an outage.

The local dispatch problem gives the operator perfect foresight. Failure under this assumption rules out a remedy through rescheduling within the model. Success identifies a feasible trajectory whose implementation may depend on the state of charge at outage onset. Supplement S4 examines this dependence by fixing actions before the interruption.

## 4. Solution algorithm: energy-balance screening and C&CG

### 4.1. Lower bounds from electricity and heat balance

Consider a nonempty subset A of members and a contiguous interval I of h hours within outage s. Capacities in this section are sums over A. Let Q be the maximum energy that can enter A across available boundary links during I. Internal transfers cancel. N is critical demand net of renewable availability and this bound on imports. For either store, $\overline B_j(h)$ bounds its net energy contribution.

$$
N_{AIs} = \sum_{i \in A,t \in I}(0.6L_{ist} - {\bar{r}}_{ist})\Delta t - Q_{AIs}\tag{21}
$$

$$
\overline B_{j}(h) = \min(0.5h,0.76)K_{j},\quad\quad j \in \{ e,h\}\tag{22}
$$

The storage contribution can be bounded independently in two complementary ways. Summing the state equation, net discharge over the interval is the decrease in stored energy multiplied by discharge efficiency, less the energy dissipated by charging and discharging. Because the feasible state ranges from 20% to 100% of the installed rating, the greatest deliverable energy from that state decrease is 0.95 × 0.8B = 0.76B. Independently, the maximum discharge power is 0.5B per hour, so a contiguous interval lasting h hours can receive no more than 0.5hB. The smaller of the two limits is valid regardless of charging inside the interval or the location of midnight. This explains the distinction between short-duration power scarcity and longer-duration energy scarcity.

Dropping ordinary load and heat pump consumption gives an electricity-only deficit E. Substituting the heat balance divided by the heat pump coefficient of performance gives the coupled deficit T. H with subset and interval indices denotes cumulative heat demand. These expressions assume full equipment availability.

$$
E_{AIs} = N_{AIs} - 0.35hK_{f} - \overline B_{e}(h)\tag{23}
$$

$$
\begin{gathered}T_{AIs} = N_{AIs} + H_{AIs}/3 \\ \quad - 0.50hK_{f} - 0.30hK_{g} - \overline B_{e}(h) - \overline B_{h}(h)/3\end{gathered}\tag{24}
$$

Each unit of CHP fuel produces 0.35 units of electricity and 0.45 units of recovered heat. At a heat-pump COP of three, the heat can displace at most 0.15 units of electricity, resulting in the coupled coefficient of 0.50. Heat rejection and alternative heating equipment affect the attainable credit. Hence the electrical and coupled bounds capture different restrictions on service. Taking the maximum over intervals avoids double counting energy shortfalls.

$$
\begin{gathered}Z_{As} = \max_{I \subseteq I_{s}}\{ 0,E_{AIs},T_{AIs}\},\\ B_{d}(K) = \max_{A \neq \varnothing}\frac{R_{\alpha}(Z_{A};w)}{|A|}\end{gathered}\tag{25}
$$

Proposition 2 (necessary interval condition). The daily lower bound B in Eq. (25) cannot exceed the minimum feasible worst-member risk M in Eq. (6).

**Proof.** Sum Eq. (10) over the chosen members and hours. Internal exchanges cancel. Grant the subset all available renewable production, its largest admissible boundary import and the storage contribution in Eq. (22). Omitting ordinary service and heat-pump consumption gives the electrical deficit in Eq. (23). To include heat, use Eq. (11) to eliminate heat-pump consumption and relax nonnegative heat rejection and ordinary service. This gives Eq. (24). Both deficits bound unserved critical energy from below over the same interval. Taking their maximum, then maximizing over intervals, preserves the bound without counting any shortfall twice.

For each feasible dispatch, the scenario deficit in Eq. (25) is bounded by the sum of the members’ critical losses. Monotonicity and subadditivity of conditional value-at-risk (CVaR) \[39\] bound its risk by the sum of their risks. Divide by the subset size for equal allowances, or by the sum of the subset’s allowances for unequal limits. Maximizing over subsets and minimizing over dispatches gives the corresponding lower bound.

For unequal allowances, use the original scenario-wise subset deficit $Z_{As}$ in Eq. (25), but normalize its CVaR by the combined allowance of the affected subset:

$$
\widehat B_d(K;\boldsymbol\varepsilon)
=\max_{A\ne\varnothing}\frac{R_\alpha(Z_A;w)}{\sum_{i\in A}\varepsilon_i}.\tag{26}
$$

By the pointwise energy bound, CVaR monotonicity and subadditivity,


$$
\begin{gathered}R_\alpha(Z_A;w)\le \sum_{i\in A}R_\alpha(U_i;w) \\ \le (\sum_{i\in A}\varepsilon_i)\max_i R_\alpha(U_i;w)/\varepsilon_i.\end{gathered}
$$

Taking the maximum over subsets and the minimum over the common recourse proves $\widehat B_d\le\widehat M_d$. A value above one selects a certified violating block; a passing test proceeds to exact separation. The same generalization applies to the deterministic feeder work, with the combined allowance of the zones intersecting the tested bus subset. With equal allowances this is the original bound in normalized units. In the pooled-only control the whole-system deficit is the relevant necessary test. The restricted-master and finite-set termination arguments are unchanged.

### 4.2. Date selection and stopping rule

Figure 3 summarizes energy-balance-guided block selection, exact separation and finite-set certification.

A violated energy balance rules out the current capacities. A passing balance leaves voltage constraints, conversion limits and storage timing to be checked by dispatch. Each failed iteration adds one previously unenforced period with its complete recourse variables and constraints. For a finite candidate set, the process therefore ends after at most one addition per period. At successful termination, the restricted master provides a lower bound and the verified incumbent attains it. This argument requires a common objective and independent recourse across candidate periods. Within a 72-hour feeder event the three days form one indivisible period.

![Figure 3](v9_assets/Figure_03.png)

Fig. 3. Energy-balance screening and verification. (a) Anchor-day data and outage-conditioned risk calibration; (b) energy-deficit calculation over a member subset and contiguous interval; (c) restricted master, bound-guided block insertion and exact separation. The plotted two-block trajectory uses actual 358-date reference results. ChatGPT (OpenAI) assisted with the schematic layout and plotting code.

### 4.3. Extension to larger networks and partial outages

Represent the network by a graph with one vertex per member and a capacitated undirected edge for each tie. In Eq. (21), Q sums the available transfer capacity of the edges crossing the boundary of A during I, irrespective of the network topology. When only part of the network loses grid access, let b̄ denote the hour-specific upper bound on purchased power (zero for disconnected members); replace N in Eqs. (23) and (24) by

$$
N_{AIs}' = N_{AIs} - \sum_{i \in A,t \in I}\bar{b}_{ist}\Delta t\tag{27}
$$

Here Δt is one hour. If gas inputs are capped at a constant fraction λ of installed rating through I, multiply the CHP and boiler contributions in Eqs. (23) and (24) by λ. Internal electricity transfers cancel and retained boundary and grid imports remain upper bounds, so the proof of Proposition 2 is unchanged. For varying hourly availability the corresponding hour-wise upper bounds can be summed. Any nonempty family of subsets yields a valid, potentially weaker lower bound; a complete minimax check of every candidate date is still required. Equal member budgets are fixed at 2/3 kWh in the scale study, so the pooled allowance grows as 2n/3 kWh.

### 4.4. Energy-balance-guided C&CG

With equal shares $e=\varepsilon/n$, the admissible capacities satisfy $M_d(K)\le e$ on every candidate date. We set $M_d(K)=+\infty$ when physical recourse is infeasible. The restricted master omits some of these conditions. The interval bound provides valid inequalities for the omitted dates.

For each subset $A$ and scenario $s$, express the deficits in Eqs. (23) and (24) as affine functions $a_{js}-b_{js}^{\top}K$, with $j$ indexing the interval and deficit type. Include zero as a further choice. Their maximum $L_{As}(K)$ is convex and piecewise affine. Conditional CVaR maximizes $\sum_s\theta_s L_{As}(K)$ over $0\le\theta_s\le w_s/(1-\alpha)$ and $\sum_s\theta_s=1$ \[37,38\]. For any admissible weights and one choice of expression per scenario, the following inequality is necessary for service.

$$
\sum_s \theta_s (a_{js} - b_{js}^{\top}K) \leq |A|e.\tag{28}
$$

Each chosen expression lies below the scenario maximum. The weighted sum is bounded by CVaR, which in turn is bounded by $|A|M_d(K)$ by Proposition 2. Choosing the maximizing expressions and tail weights at the current investment makes the left side of Eq. (28) attain the subset bound. A value above $|A|e$ separates that investment from all feasible capacities.

In the primal implementation, a certified failing date contributes its complete scenario-specific columns and constraints \[32\]. The block captures the dispatch structure represented by multiple capacity-space inequalities. The analytical oracle provides a fast test for identifying a violated block, while the exact separator handles cases in which flow and intertemporal restrictions tighten the recourse. Supplement S1 describes the corresponding dual-cut implementation and diagnostic comparisons.

**Algorithm 1. Energy-balance-guided C&CG (finite candidate set)**

Input: anchor block and objective; candidate set; service allowance; selected subset family and availability profiles; feasibility tolerance; fixed exact-separation order. Output: optimal finite-set capacity and objective, or infeasibility.

1. Initialize the active set to empty; precompute the interval net-demand statistics for every candidate and subset.
2. Solve the restricted capacity master. If it is infeasible, report infeasibility. Evaluate the analytical bound at the capacity solution on all unenforced candidates.
3. If an analytical violation exceeds tolerance, insert the candidate with the largest positive excess and return to step 2.
4. Otherwise solve the exact separators in the specified order. If any recourse is infeasible or exceeds its budget, insert that candidate and return to step 2.
5. If every unenforced candidate passes exact verification, return the incumbent and the restricted-master objective. Repeat the dispatch checks independently for verification. Report these audit solves separately.

For $m$ retained nonempty subsets, $T$ time slots and $n_s$ outage scenarios, direct interval enumeration uses at most $O(m n_s T^2)$ interval expressions per candidate; prefix sums make energy summation within an interval constant-time once its coefficients are formed. In the daily model, all intervals with the same duration and subset share the capacity coefficients. Retaining only the largest constant for each duration reduces the capacity-dependent bound evaluation to $O(mST)$ affine deficit evaluations plus tail-weight sorting. This preprocessing is separate from master reconstruction and exact LP solution. In the feeder formulation, varying fuel availability can change interval coefficients, so direct evaluation may retain the quadratic time dependence. Using all subsets would be exponential in network size; the feeder uses the whole network, zones and outage-induced connected components instead. Any such family is valid by Proposition 2. With $D_c$ finite candidates, no more than $D_c$ blocks can be inserted and there are at most $D_c+1$ master solves; the number of exact checks can still grow with candidate order. The proof establishes finite termination, not a polynomial bound on the work of solving all masters. The numerical comparison reports block counts and exact calls separately for this reason.

### 4.5. Event-block transfer across temporal resolutions

The three-hour feeder model provides both a candidate-discovery stage and a lower bound for hourly investment. Consider the linear feeder model in Section 5.1.4, with outage and fuel availability constant within each group of three hours and time-constant operating-cost coefficients within each group. Write $\bar f_j=(f_{3j}+f_{3j+1}+f_{3j+2})/3$ for the mean CHP input in group $j$. For any feasible hourly trajectory, average the power and squared-voltage variables within each group and retain storage states at the group boundaries. Averaging preserves the linear balances, ratings and voltage inequalities. Summing the original hourly storage equations gives the three-hour storage balance, and summing the unserved energy preserves the event budgets. For an hourly CHP ramp bound $R$, the triangle inequality gives 

$$
\begin{gathered}\left|\bar f_{j+1}-\bar f_j\right|\leq(1/3)\sum_{r=0}^{2}|f_{3j+3+r}-f_{3j+r}|\\ \leq3R.\end{gathered}
$$

The investment capacities and annualized linear operating objective are also preserved under the stated assumptions.

**Proposition 3 (resolution transfer).** Denote the optimal objective of the same finite-event feeder problem at three-hour and one-hour resolution by $J_3^\star$ and $J_1^\star$, respectively. Under the aggregation conditions above, $J_3^\star\leq J_1^\star$. If a restricted hourly master is initialized with the event indices selected by the three-hour solution, and a master-optimal capacity vector admits feasible hourly recourse on the complete candidate set, that vector is optimal for the full hourly problem within solver tolerance.

Proof. The averaging construction maps every hourly feasible plan to a coarse feasible plan with the same objective, giving the first inequality. The restricted hourly master omits only recourse constraints, so its optimum bounds the full hourly optimum from below. Complete hourly recourse feasibility makes the restricted-master solution feasible for the full problem, giving the matching upper bound. An infeasible event can be appended as a full hourly block and the master reoptimized. Each event is appended at most once; the finite-candidate termination argument in Section 4.4 therefore applies. ∎

The implementation transfers only event indices. All investment variables and the normal-operation block are reoptimized at hourly resolution, and every candidate is checked using its original hourly profiles. A coarse certificate is not a certificate of hourly dispatch feasibility. The averaging argument depends on slot-aligned availability, the linear network model and time-constant cost coefficients; nonlinear AC constraints or intra-slot switching require a different aggregation analysis.

## 5. Case study

### 5.1. Case study design

#### 5.1.1. Public profiles, synthetic loads, and outages

Hourly electricity demand, solar generation, and onshore wind generation come from the 2020-10-06 release of Open Power System Data (OPSD) \[40,41\]. Members 1 through 3 receive profiles for the Germany--Luxembourg bidding zone, Spain, and France. Nine factors scale the 1 October 2019 profiles to mean electricity demands of 6, 7, and 8 kW, solar peaks of 9, 7, and 5 kW, and wind peaks of 2, 2.5, and 3 kW. The same factors apply throughout. Fig. S21a shows demand and renewable availability on the anchor day. The observations supply the temporal patterns. Demand levels, tie-line ratings, and heat demand are specified for the synthetic network.

$$
\begin{gathered}H_{it}^{0} = 4.8 + 0.6(i - 1) + 1.6e^{- ((t - 7)/3)^{2}} \\ \quad + 1.2e^{- ((t - 20)/3)^{2}}\end{gathered}\tag{29}
$$

Here i begins at one and t takes UTC hours 0–23. The baseline heat profile repeats daily. The scenario assumptions are listed in Table 2: the demand multiplier applies to electricity and heat; demand and renewable multipliers apply throughout the day, whereas the grid and tie failures occur only during the listed hours. The scenario probabilities are prescribed.

Table 2a. Daily joint scenarios and unconditional probabilities.

| **Scenario** | **Probability** | **Hours, UTC** | **PV/wind** | **Load** | **Links** |
|:-----------------|----------:|:-------------|---------:|---------:|:-----------|
| Normal | 0.940 | None | 1.00 | 1.00 | Available |
| Short | 0.030 | 18--19 | 0.85 | 1.00 | Available |
| Intermediate | 0.020 | 17--20 | 0.55 | 1.05 | Available |
| Compound | 0.006 | 16--21 | 0.25 | 1.10 | Available |
| Compound with isolation | 0.004 | 16--21 | 0.25 | 1.10 | Down |

The hour endpoints are inclusive. Conditional weights for the four outage scenarios are 1/2, 1/3, 1/10, and 1/15.

Each member can install up to 45 kW of CHP fuel input, 25 kW of boiler fuel input, 12 kW of heat-pump electrical input and 40 kWh of each storage type. The daily benchmark uses capacity cost coefficients of 1.80, 0.35 and 0.60 CU/kW and 1.00 and 0.30 CU/kWh, respectively. Grid energy costs 0.75 CU/kWh at 08–16 UTC, 1.00 at 17–21 UTC and 0.45 otherwise. Supplement S2 records the original economic assumptions. CU is a numerical benchmark, whereas the feeder investment is valued in USD.

#### 5.1.2. Time windows, comparisons, and solution

Each comparison fixes one investment decision before changing how the operator uses it. In the daily model, the anchor date of 1 October 2019 determines the cost weights, reserve requirement and emissions constraint. The other 358 historical dates impose outage service requirements. Adding a date can change the capacity needed to meet those requirements without changing the valuation of ordinary operation. The resulting cost units (CU) compare designs on the same anchor. They have no conversion into annual feeder expenditure.

The planning window extends from 1 November 2018 to 31 October 2019. The subsequent window runs from 1 November 2019 to 31 August 2020. After removal of incomplete or negative records, the two windows contain 359 and 302 complete UTC days, respectively. The same quality rule applies to all three regional demand series \[40,41\]. We flag an observation only if it exceeds twice each immediately adjacent hourly observation and the three hours are consecutive. Replacing a flagged value with the mean of its neighbours retains the date. The untouched series is evaluated separately.

We solve the aggregate and local dispatch problems independently after fixing each investment. In the daily comparison, local risk is conditional CVaR across the four outage states in Table 2a. In the feeder comparison it is critical energy not served (ENS) in each constructed event. All policies face the same physical dispatch alternatives within each benchmark. To compare the distribution of ENS in a particular feeder event, we first minimize the largest graded ratio and then minimize total critical ENS within 10⁻⁷ of that ratio. The second objective resolves some dispatch ties. The feasibility verdict depends on the first objective alone.

D denotes the anchor-only design; P adds the October peak; E and H impose electrical and coupled analytical bounds; F and Y use October or annual screening plus exact separation. Peak2 and Net2 add two dates by peak or stressed net-demand ranking. G enforces 80% gas availability in the full checks. Supplement S10 lists all design constraints.

The sparse linear model reproduces five original CVXPY/CLARABEL objectives within 1.76 × 10⁻⁵ CU, the reference member-constrained anchor value of 278.34332345 CU and two sets of 30 fixed-capacity risks within 5 × 10⁻⁸ kWh. The original repeated benchmarks use SciPy 1.18.1/HiGHS, one solver thread and primal/dual feasibility tolerances of 10⁻⁸; service exceedances use 10⁻⁶ kWh tolerance.

The additional sensitivity calculations used SciPy 1.18.0 with HiGHS. For ratios we allow a numerical margin of 5 × 10⁻⁶. ChatGPT (OpenAI) assisted with implementation and plotting scripts. All reported quantities were computed from the model solutions. The accompanying archive includes the input arrays, checks and recorded outputs.

#### 5.1.3. Decomposition benchmarks

The primary controls share identical anchor objective, service constraints, capacity bounds and candidate sets. Sequential C&CG inserts the first violating full recourse block in chronological order. Ranked C&CG applies the same separator in descending prespecified aggregate stressed net demand (0.66L − 0.25R over hours 16--21). Energy-balance-guided C&CG inserts the maximally violated bound-certified date before exact separation; when no bound violates, it uses chronological exact separation. All three execute a complete exact terminating pass and undergo a separate independent final minimax audit. The direct and batched dual-cut experiments are reported in Supplement S1.

Matched three- and five-member cases use 24 monthly medoid/extreme candidates; the full reference uses 358 non-anchor days. The three serial repetitions use one solver thread and alternating method order. Wall times include master assembly, screening and exact separation, excluding the independent final audit. Supplement S19 describes the selection and topology.

#### 5.1.4. Voltage-constrained feeder and consecutive-event investment

The feeder model uses the topology and spot loads of the IEEE 123-node system \[42–44\]. After contracting regulator aliases and removing three unloaded open terminals, the radial equivalent contains 123 buses and 122 branches. Eighty-five buses carry 3,490 kW of rated load. We select eight hubs sequentially using graph distance weighted by the square root of the candidate bus load. Assignment to the nearest hub gives zone ratings of 1,205, 755, 370, 180, 280, 140, 380 and 180 kW in placement order.

The branch voltage equation follows the radial branch-flow formulation \[45\], with equivalent series impedances derived from the feeder data in \[46\]. The model bounds voltage magnitudes between 0.95 and 1.05 p.u. and limits the sum of forward active flow, reverse active flow and absolute reactive flow to the branch rating. Directional losses are 0.008 times line length in thousands of feet, with a separate transformer coefficient of 0.0127. The assumed branch limit is 1,500 kVA per listed phase and 150 kVA for the transformer. CHP input may change by up to half its nameplate rating per hour.

The normalized electrical profile s and renewable profile w use training-window maxima. At a bus with rated load P, normal demand is Ps and renewable availability is 0.40Pw. The critical share is 60%. Zone heat demand is its rated load times s times a seasonal coefficient that varies from 0.25 to 0.45. In each 72-hour window the coefficient is evaluated at its starting day of year D. The same demand multiplier applies to electricity and heat during the interruption.

$$
H_{jt}=P^{\mathrm{rated}}_j s_t\left[0.35+0.10\cos\left(2\pi(D-15)/365.25\right)\right].
$$

Table 2b. Constructed feeder disturbances within a 72-hour window.

| Event type | Grid outage, hours from start | Fuel available | Electric and heat demand | Renewable output limit | Inter-zone tie |
|---|---|---|---|---|---|
| 1 | 18 to 48 (30 h) | 85% | ×1.10 | ×0.35 | In service |
| 2 | 12 to 60 (48 h) | 70% | ×1.20 | ×0.20 | In service |
| 3 | 24 to 60 (36 h) | 60% | ×1.15 | ×0.25 | One tie open |

The outage intervals in Table 2b include the starting hour and exclude the ending hour. Type 3 opens the first branch crossing a zone boundary in the prescribed feeder traversal. We select 100 equally spaced indices from 1,000 window–type pairs. A separate duration experiment starts at hour 3 and holds the type 3 multipliers and tie outage fixed for 36, 48, 60 or 66 hours. Its 48-hour case therefore differs from the type 2 investment event. The historical duration of load shedding during the February 2021 Texas cold-weather emergency \[54\] motivates the range. All profiles and contingencies in this comparison belong to the feeder benchmark.

The feeder objective adds annualized equipment charges to the cost of one normal 72-hour window multiplied by 365/3. All policies use the same normal window, selected from the middle of a ranking based on demand less 40% of renewable production under disturbance type 2. The emergency blocks restrict capacity through operational feasibility. The annual proxy gives no occurrence weights to those blocks.

The CHP installation benchmark of USD 2,900 per kW of electrical output is quoted in 2013 dollars in EPA Table 2-4 \[47\]. At 35% electrical efficiency, the corresponding charge is USD 1,015 per kW of fuel input. The two-hour battery pack and inverter prices of USD 215/kWh and USD 97.50/kW are in 2022 dollars \[48\]. Electricity and gas use 2024 commercial prices of USD 0.1275/kWh and USD 10.07 per thousand cubic feet \[49,50\]. The baseline uses these source values directly. It therefore measures the effect of changing service policy under fixed benchmark coefficients. Absolute totals combine price vintages.

For a common-year check, the US annual all-items CPI-U values for 2013, 2022 and 2024 are 232.957, 292.655 and 313.689, respectively \[55\]. Multiplying each quoted capital cost by the ratio of the 2024 index to the source-year index gives USD 3,905.00/kW of CHP electrical output, USD 230.45/kWh for the pack and USD 104.51/kW for the inverter. This calculation isolates the price-year adjustment. We also reoptimize a restricted set of events at the adjusted prices (Supplement S29).

For the reported benchmark we assume USD 110/kWh for battery balance of system, USD 110/kW for boiler input, USD 400/kW for heat-pump input and USD 45/kWh for thermal storage. The inverter contribution per kWh of storage is its unit price multiplied by 1.67 and the power-to-energy ratio of 0.5 h⁻¹. Battery wear is charged on both charging and discharging throughput \[51\] using 4,000 equivalent cycles at 80% depth of discharge. The resulting charge is USD 0.03359/kWh. The assumed CHP, boiler, heat-pump, battery and thermal-store lives are 20, 20, 15, 12 and 20 years. Annual fixed operating charges are 2.5%, 1.5%, 2%, 1.5% and 1% of capital cost, respectively, with a 6% discount rate.

Feeder screening aggregates the electric and thermal balances over the whole feeder, each zone and outage-induced connected components. Omitting losses, voltage and ramping gives necessary delivery bounds; certified violations generate full recourse blocks as in Section 4.4 (Supplement S19).

Hourly POOL and PROP refinement initializes the two coarse binding event blocks and reoptimizes using the full hourly profiles. The complete 100-event hourly audit checks physical feasibility and service; a separate pooled LP and normalized minimax LP diagnose local failures. Table 6 refers exclusively to the three-hour comparison.

#### 5.1.5. Evaluation protocol and matched service investment

The initial 1,000-event audit uses an active-power model. The voltage-constrained investment problem uses 100 events. To check the resulting POOL and GRAD portfolios, we draw three disjoint sets of 30 events from the remaining 900, with ten events per disturbance type in each draw (Supplement S18). The underlying weather windows can overlap. We calculate detection rates only for portfolios with at least one infeasible event.

#### 5.1.6. Controlled comparison of service allocations

The four investment policies share a total allowance of 2 kWh in the daily benchmark and 0.72 h × 3,490 kW = 2,512.8 kWh per feeder event. POOL limits aggregate loss. EQ divides the allowance equally. PROP assigns shares proportional to reference critical demand. GRAD multiplies that demand by 0.50, 0.75 or 1.00 in order of decreasing priority before normalizing the shares. A smaller multiplier allows less unserved energy per unit of reference demand. We repeat the three multipliers in hub-placement order. They describe hypothetical planning priorities.

Each portfolio is first checked against the policy under which it was built. We then freeze all capacity decisions and apply the same priority-weighted (GRAD) limits to every portfolio. This second comparison measures how much protection the different investments can deliver under a common operating rule. The Net2 and Y comparison uses equal local limits and changes the choice of historical dates. Its failure count addresses a different decision.

For the daily benchmark reference critical demand is 60% of the largest training load at each member. In the feeder it is 60% of each zone rating. We use the 0.72-hour coefficient to hold aggregate ENS fixed across allocation rules. It defines a constructed stress budget.

Priority sensitivity uses nine assignments on $(g,(1+g)/2,1)$ with $g$ from 0.10 to 1.00 and a fixed total allowance. Each portfolio is reoptimized over 358 candidates and replayed on 302 dates under native and common reference budgets. Probability sensitivity halves or doubles the compound-state mass at fixed 6% total outage probability, preserving the shorter-state proportions. The original and reoptimized designs are tested under perturbed probabilities. The duration and scale protocols are specified in Supplements S25–S26.

We also vary the total daily allowance from 1 to 3 kWh while holding the graded shares fixed. For the feeder we reprice the installed portfolios over four seasonal windows, then test heat and capital charges in restricted investment problems (Supplements S27–S29). The balanced AC diagnostic in Supplement S30 evaluates dispatch consistency separately from linear feasibility.

### 5.2. Results and analysis

#### 5.2.1. Collective and local feasibility

At the anchor, outages account for 6% of the probability mass. The worst 10% of outage outcomes therefore occupy 0.6% of all states, corresponding to an unconditional confidence level of 99.4%. Using 90% in both formulations changes the events that contribute to the tail. In the uncalibrated case the anchor solution has a conditional pooled risk of 5.3013 kWh. With calibrated member limits the value is 2 kWh. In all seven probability-weight checks, the intact state contributes zero critical loss (Supplement S20).

Tail calibration leaves the spatial allocation unresolved. At the anchor, one optimum under a pooled limit of 2 kWh assigns 0.9501 kWh of risk to the most exposed member. This exceeds the equal share of 0.667 kWh. An alternative schedule could in principle serve that member at the expense of another. We therefore base all counts of masked failures on the independent minimum in Eq. (9), which allows that exchange wherever it is physically feasible.

The interval test can miss periods that require an internally consistent sequence of storage and transfer decisions. For design F it identifies 101 of 102 infeasible days (Fig. 4a). On 18 December 2019 the relaxed estimate of 0.6423 kWh lies below the equal allowance, but a feasible state trajectory requires at least 0.9100 kWh of worst-member risk. The same distinction is more pronounced on the feeder. In three portfolios with failures, the test detects 2 of 4, 7 of 18 and 3 of 16 infeasible events. Exact separation determines the final verdict in every case.

![Figure 4](v11_assets/Figure_06.png)

Fig. 4. Analytical lower bound versus exact risk for design F (a); monthly member-infeasible days over November 2019--August 2020 (b).

#### 5.2.2. Locating scarcity in space and time

Tables 3 and 4 compare where the nine portfolios allocate capacity and how often the resulting service limits are exceeded. The anchor-only design D fails on 157 later days. The October design F reduces that count to 102, with most remaining failures in winter.

Table 3. Anchor-day objective and installed capacities of the historical designs (design key below table).

| **Design** | **J (CU)** | **CHP (kW)** | **Boiler (kW)** | **HP (kW)** | **Battery (kWh)** | **Heat store (kWh)** |
|:---------|------------:|---------:|---------:|---------:|---------:|---------:|
| D          |   278.3433 |  34.922 |      4.879 |  7.000 |       3.779 |          0.000 |
| P          |   280.3850 |  39.160 |      2.663 |  6.858 |       3.071 |          0.899 |
| E          |   281.2430 |  39.992 |      0.000 |  7.000 |       4.146 |          0.000 |
| H          |   281.8070 |  40.022 |      2.486 |  6.944 |       4.078 |          0.337 |
| F          |   282.3076 |  40.535 |      2.402 |  6.887 |       4.147 |          0.679 |
| Peak2      |   297.1611 |  49.734 |      1.746 |  6.944 |       5.072 |          0.337 |
| Net2       |   298.8308 |  50.989 |      1.463 |  6.902 |       4.547 |          0.589 |
| Y          |   300.4590 |  52.153 |      1.002 |  6.960 |       4.386 |          0.238 |
| G          |   323.6406 |  65.119 |      1.296 |  7.000 |       4.557 |          0.000 |

CHP, GB and HP are input ratings (kW); storage ratings are in kWh. Design key: D, anchor only; P, October peak; E/H, electrical/coupled bounds; F, October screened and exact; Peak2/Net2, two annual peak/net-demand dates; Y, annual screened and exact; G, annual 80%-gas recourse. These nine historical design names are independent of the four service policies POOL, EQ, PROP and GRAD.

Table 4. Pooled and member feasibility over the 302 quality-controlled test dates

| **Design** | **Mean A (kWh)** | **A above budget (days)** | **M above budget (days)** | **A passes, M fails (days)** | **Max. M (kWh)** |
|:---|---:|---:|---:|---:|---:|
| D | 6.6121 | 142 | 157 | 15 | 15.1563 |
| P | 3.3945 | 105 | 119 | 14 | 11.4234 |
| E | 3.6748 | 102 | 127 | 25 | 11.0920 |
| H | 2.5677 | 90 | 106 | 16 | 10.2085 |
| F | 2.2466 | 86 | 102 | 16 | 9.7406 |
| Peak2 | 0.0712 | 2 | 13 | 11 | 1.8540 |
| Net2 | 0.0396 | 0 | 10 | 10 | 1.3163 |
| Y | 0.0032 | 0 | 0 | 0 | 0.2028 |
| G | 0.0000 | 0 | 0 | 0 | 0.0000 |

A and M are in kWh. Exceedance thresholds are 2 and 2/3 kWh, respectively, with a 10⁻⁶ kWh tolerance. The fifth column counts member shortfalls under matched constraints.

The year-based design Y and the stressed net-demand design Net2 each add two dates to the anchor. Both satisfy the pooled allowance on all 302 later days. With the capacity installed by Net2, the operator cannot satisfy all three equal member limits on ten of those days. Y meets them on every day at an additional anchor cost of 1.6283 CU (0.54%). The largest minimum worst-member risk declines from 1.3163 to 0.2028 kWh (Tables 3 and 4).

The ten failures share a physical cause. During the compound outage the tie to member 2 is unavailable. In the interval shown in Fig. 5, even a favourable allowance for stored energy and imports leaves a deficit of 1.957 kWh. Its contribution to tail risk is 1.304 kWh, close to the 1.316 kWh found by full dispatch. The deficit arises inside the disconnected area, so spare capacity at a neighbouring hub has little bearing on the worst hours.

We test this interpretation by adding 1.053 kW of CHP fuel-input capacity to Net2 at one site at a time (Fig. 6a). The addition at member 2 removes all ten failures and lowers maximum member risk to 0.1826 kWh. Either alternative location leaves all ten failures and a maximum of 1.3163 kWh. The three resulting anchor objectives span 300.6120–300.6787 CU. The striking difference in service at essentially the same expenditure is attributable to where the extra capacity remains connected.

The siting advantage also depends on fuel delivery (Fig. 6b). A 20% reduction in available gas input during outages raises the failure count for Y from zero to 128 of 302 days. Design G, sized with this reduction in force, satisfies the same limits throughout the replay. Its installed CHP input rises from 52.153 to 65.119 kW and its anchor objective rises by 7.72% relative to Y. An interruption to gas supply reduces electrical production and recovered heat together. With no inter-hub heat transfers, the requirement to replace lost heat constrains the electricity available for critical loads \[53\].

![Figure 5](v9_assets/Figure_07.png)

Fig. 5. Ten pooled-feasible/member-infeasible dates for Net2 and matched Y risks (a); cumulative critical net demand and local supply upper bound for member 2 on 22 January 2020 (b).

![Figure 6](v11_assets/Figure_08.png)

Fig. 6. Equal CHP increments at alternative sites (a); member-infeasible days at rated gas availability and with 20% fuel derating (b).

The quality screen flags one observation in the later window. At 17:00 UTC on 7 July 2020 the French series reports 158,000 MW, between readings of 49,768 and 46,325 MW. The neighbouring-hour mean is 48,046.5 MW. The final RTE series gives 49,353 MW for the same hour \[52\]. The original reading accounts for the single failure of Y in the uncorrected replay. The corrected replay retains all 302 dates and leaves the training data and installed portfolios unchanged. Supplement S15 reports both versions.

#### 5.2.3. Selecting binding recourse periods

For the 358 candidate dates, chronological column-and-constraint generation (C&CG) adds 27 dispatch blocks and requires 1,222 exact checks. Ranking dates before optimization reduces these counts to five and 391. Recomputing the energy deficit at each investment selects 24 January and 15 January directly. The resulting two-block master reaches the same objective of 300.4590 CU after 358 exact checks (Table 5 and Fig. 7). Against the ranked control, the saving is three blocks and 33 checks. Most of the checks that remain are needed to verify the final capacities.

Table 5. Matched C&CG results, three serial repetitions per case.

| **Members / dates** | **Method** | **Exact calls** | **Blocks** | **Objective (CU)** | **Median seconds (range)** |
|:---------|:------------------|--------:|------:|----------:|---------------:|
| 3 / 24 | Sequential C&CG | 42 | 5 | 299.0962 | 2.20 (2.17--2.26) |
| 3 / 24 | Ranked C&CG | 30 | 2 | 299.0962 | 0.91 (0.89--0.95) |
| 3 / 24 | Energy-balance-guided C&CG | 24 | 2 | 299.0962 | 0.83 (0.81--0.83) |
| 5 / 24 | Sequential C&CG | 36 | 4 | 476.0182 | 4.46 (4.44--4.58) |
| 5 / 24 | Ranked C&CG | 25 | 1 | 476.0182 | 1.42 (1.40--1.42) |
| 5 / 24 | Energy-balance-guided C&CG | 24 | 1 | 476.0182 | 1.45 (1.39--1.52) |
| 3 / 358 | Sequential C&CG | 1222 | 27 | 300.4590 | 88.78 (88.15--93.82) |
| 3 / 358 | Ranked C&CG | 391 | 5 | 300.4590 | 7.04 (6.91--8.60) |
| 3 / 358 | Energy-balance-guided C&CG | 358 | 2 | 300.4590 | 5.70 (5.53--5.93) |

Exact calls exclude the independent final audit. Each run attains maximum audited M = 2/3 kWh to the stated tolerance. All final costs agree within 10⁻⁵ CU.

The benefit depends on the date order. Median time over three serial runs falls from 7.04 to 5.70 s in the 358-date comparison. In the five-member, 24-date case, ranking already finds the one required block. Screening saves a single check and increases median time from 1.42 to 1.45 s. On the ten-member radial system with 72 candidates, the ranked and guided methods reach 968.1613 CU with 72 and 70 calls. Removing one block reduces the final master from 62,522 to 48,128 variables. The direct deterministic-equivalent controls on 10- and 20-member constructed networks cover 24 candidate dates (Supplement S17).

![Figure 7](v9_assets/Figure_09.png)

Fig. 7. Exact separation, master block counts and controlled timings. (a) The 358-date restricted-master trajectory. (b--c) Matched 24-date and 358-date call counts. (d) Three serial repetitions of the 358-date controls (median and full range).

#### 5.2.4. Feeder deliverability and storage chronology

Both methods select the same two events out of 100 and attain an annual objective of USD 2,829,037 (Fig. 8 and Table 6). Ranked C&CG requires 103 exact separations and energy-balance-guided C&CG requires 98. The normal-operation block determines operating cost, subject to the capacity requirements of the extreme events.

Table 6. Three-hour investment under load-proportional limits (PROP), with original benchmark prices.

| **Method** | **Exact calls** | **Blocks** | **Variables** | **Rows** | **Annual USD** |
|:---------------|:--------|-------:|-----------:|-----------:|--------------:|
| Ranked C&CG | 103             |          2 |        77,944 |   63,312 |   2,829,036.84 |
| Energy-balance-guided C&CG | 98              |          2 |        77,944 |   63,312 |   2,829,036.84 |

The load-proportional plan (PROP) for the three-hour model installs 10,093.7 kW of CHP fuel-input capacity. The electrical and thermal outputs at full input are approximately 3.53 MW and 4.54 MW. With 60% of the fuel rating available, the corresponding ceilings fall to 2.12 MW and 2.73 MW before accounting for location and branch limits. Comparing the full fuel-input rating directly with the feeder's 3.49 MW of electrical demand would overstate the available generation.

![Figure 8](v9_assets/Figure_10.png)

Fig. 8. Feeder-derived event-constrained planning. (a) 123-bus topology and eight energy hubs; (b) matched investment convergence; (c) exact separation and selected blocks; (d) voltage distribution in exact feasible audits; (e) critical ENS across prescribed storage levels in the 36-hour joint interruption; (f) missed infeasibility across fixed portfolios.

Both three-hour methods retain events 23 and 19 (Table 6). The three-hour portfolio passes 99 of the 100 hourly dispatch checks. The exception is event 19, which starts on 9 January 2019. At hour 57, zone 8 requires 91.894 kW of heat while its fuel-limited CHP can supply 91.419 kW. The zone has no alternative heat source. The three-hour mean suppresses the short peak, and relaxing the electrical service limits cannot remedy it. Reoptimizing the two hourly event blocks raises zone 8 CHP input from 338.590 to 340.347 kW. Total CHP input rises by just 0.57 kW because other zones release capacity. The revised PROP investment passes all 100 hourly checks at an annual objective of USD 2,829,102.44.

The four hourly investment solutions install no storage at the baseline charges. In a separate three-hour investment run, halving the annual battery capacity charge while retaining the throughput penalty brings 1,365.8 kWh of batteries into the solution. CHP input falls by 470.8 kW. Relative equipment charges therefore affect the choice between local conversion and stored electricity.

Figure 9 compares two ways of operating the same installed storage over the 36-hour outage. Each controlled portfolio retains 85% of the pilot CHP rating, 0.4 kW/kW of boiler input and 0.5 kWh/kW of heat storage; battery capacity varies over 0, 1, 2 and 4 kWh per kW rated demand.

With 4 kWh of battery energy per kW of rated load, the requirement to return to half charge at each midnight leaves 11.38 MWh of critical ENS during the controlled 36-hour interruption. Retaining the initial and final conditions alone reduces ENS to 5.18 MWh, a 54.5% decrease. Without a battery both schedules yield 15.10 MWh. The operating benefit depends on the ability to carry energy through midnight and does not imply that the base-price investment would install that battery.

![Figure 9](v9_assets/Figure_11.png)

Fig. 9. Hourly storage carryover for the controlled 36-hour joint interruption (hours 24–59). (a,b) Recorded aggregate battery SOC with intermediate midnight equality constraints or linked states; shading indicates interruption. (c) Critical ENS over four installed battery ratings; (d) paired relative reduction. The non-battery capacity specification and dispatch objective remain identical.

**Matched pooled and load-proportional member-level (PROP) investment at two resolutions.** At three-hour resolution the pooled-only optimum costs USD 2,828,916.75 per year and the member-level optimum USD 2,829,036.84, a difference of USD 120.09 (0.0042%). Exact minimax dispatch identifies one member-infeasible event under pooled-only investment and none under member-level investment, although both designs satisfy all aggregate budgets.

The hourly restricted master for PROP has 233,752 variables and 189,888 rows. Its objective is USD 65.60 above the coarse optimum. Both selected events transfer to the hourly master. The 100-event audit establishes the hourly optimum under Proposition 3 (Fig. 10).

![Figure 10](v9_assets/Figure_12.png)

Fig. 10. Matched feeder investment and hourly feasibility refinement. (a) Annual objective premium of member-level over pooled-only service at each time resolution; (b) member-minus-pooled CHP input capacities by zone; (c) hourly and three-hour average heat demand in zone 8 for event 19, with the CHP heat limits of the coarse and hourly member designs (orange markers indicate positive deficits); (d) number of events violating simultaneous member service or physical feasibility under the stated design and replay resolution, out of 100.

#### 5.2.5. Priority allocation and investment trade-offs

We first ask whether an operator could repair the outcome of pooled planning simply by changing the dispatch rule. The POOL portfolio meets the aggregate limit on all 302 later dates. On eight dates, minimizing the worst fraction of a graded allowance still leaves at least one member above its limit. The maximum optimized ratio is 1.976. Holding POOL capacity and the graded shares fixed, uniform relaxation would require a total allowance of approximately 3.95 kWh instead of 2 kWh to accommodate the entire replay. This is the amount of flexibility implicit in accepting the pooled investment under those shares.

Table 7. Installed capacity and common graded-service outcomes at the original benchmark prices.

| Policy | Daily CU | CHP kW | Battery kWh | Max. ratio | Masked days | Feeder USD/yr | CHP kW | Max. ratio | Masked events |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| POOL | 298.5067 | 51.140 | 3.966 | 1.976 | 8 | 2,829,001.60 | 10,093.38 | 1.191 | 1 |
| EQ | 300.4590 | 52.153 | 4.386 | 0.676 | 0 | 2,829,691.21 | 10,099.43 | 3.200 | 2 |
| PROP | 300.4279 | 52.191 | 4.354 | 0.092 | 0 | 2,829,102.44 | 10,094.26 | 1.320 | 1 |
| GRAD | 300.4209 | 52.303 | 4.191 | 0.007 | 0 | 2,829,187.14 | 10,095.01 | 1.000 | 0 |

Note: Daily outcomes refer to the 302 quality-controlled dates; feeder outcomes refer to the 100 investment events. All hourly feeder portfolios install zero storage and satisfy their native constraints. The ratios are maximum optimal common graded allowance ratios; for GRAD in the feeder, event 19 attains one and all events pass.

The daily objective rises by 0.641% from POOL to GRAD (Table 7). EQ costs slightly more than GRAD even though it allows more loss per unit of critical demand at the smallest member (Fig. 11a). The reason lies in the fixed total. Relaxing the limit at that member imposes tighter limits elsewhere, where meeting them can require more investment.

All three locally constrained designs pass the same 302-date test. Their headroom differs. The maximum ratios are 0.676 for EQ, 0.092 for PROP and 0.007 for GRAD. In the 359-date planning window, the corresponding numbers of failures under the common graded test are four, three and zero. The later window alone would therefore give little reason to favour GRAD over the two simpler local policies. The planning-window and feeder results identify where the priorities begin to matter.

![Figure 11](v12_assets/Figure_14.png)

Fig. 11. Matched service policy comparison in the three-member system. (a) Per-unit-reference-demand allowances, (b) investment objective above the pooled optimum, (c) masked failures under common graded allowances, (d) maximum optimal common graded allowance ratio over the quality-controlled 302 dates. POOL: pooled; EQ: equal; PROP: load-proportional; GRAD: graded. Training includes the anchor (359 dates).

On the feeder, the four policies meet their own limits in all 100 investment events. Applying the same graded limits after investment gives a different ordering (Table 7). EQ has the highest annual objective and fails in two events. PROP and POOL each fail in one. GRAD meets every graded limit, with event 19 exactly binding. The benchmark annual objective of GRAD exceeds that of POOL by USD 185.54, or 0.00656%, and falls USD 504.07 below EQ.

Zone 4 illustrates the source of the difference. The equal allocation gives each of eight zones 314.10 kWh. Zone 4 has 180 kW of rated demand and a high priority, so the graded rule assigns it 98.17 kWh. The ratio of 3.20 follows from those assignments. The dispatch result is that EQ reaches the larger allowance during event 19, even after the operator minimizes the worst graded ratio. Under the common two-stage dispatch criterion, zone 4 loses 116.96 kWh with POOL, 129.60 kWh with PROP and 98.17 kWh with GRAD. Relative to PROP, GRAD shifts 47.83, 7.91 and 18.77 kW of CHP input into high-priority zones 1, 4 and 7 (Fig. 12).

![Figure 12](v12_assets/Figure_15.png)

Fig. 12. Eight-zone hourly feeder comparison of service allocations. (a) Local service allowances normalized by zone reference critical demand, (b) CHP input rating changes relative to pooled investment, (c) annual objective premium relative to POOL, (d) exact count of failed events under the common graded standard, (e) high-priority zones' ENS and graded allowances in event 19, (f) zone 4 cumulative ENS during that event, from lexicographic common minimax/total-ENS redispatch. Each policy is certified on its own 100-event investment set before the common-budget replay.

The separate duration experiment (Supplement S25) shows when this redistribution ceases to be sufficient. At 48 hours every portfolio passes the pooled test. GRAD alone satisfies the local limits, with an optimized ratio of 0.975 compared with 1.219 for POOL. At 60 and 66 hours every portfolio fails even the pooled test. Among the 90 held-out constructed events (Supplement S18), POOL and GRAD fail the same single event through aggregate scarcity. Neither has a masked local failure. The distinction between the policies is therefore clearest when the surviving network can serve enough load in aggregate but cannot deliver that service where it is required.

**Value of avoided local loss.** In event 19, GRAD supplies 18.7906 kWh more critical energy in zone 4 than POOL under the specified dispatch criterion. If that local gain alone were used to justify the annual premium, the break-even incremental value per kWh would be 185.54/(18.7906 f), where f is an assumed number of equivalent events per year. This gives USD 9.87/kWh for one event per year and USD 49.37/kWh for one event every five years. A system-wide appraisal would also value changes in other zones and avoid counting the same lost service twice. Supplement S24 shows the sensitivity to both inputs. The tighter solver checks in Supplement S16 reproduce the annual objectives within USD 7.45 × 10⁻⁹.

#### 5.2.6. Sensitivity to service limits, economic inputs and network losses

With the graded shares fixed, increasing the daily allowance from 1 to 3 kWh lowers the objective from 302.0951 to 299.0781 CU. All five portfolios meet the common 2 kWh allocation on all 302 later dates. The largest fraction of any common allowance used rises from less than 0.001 to 0.465 (Supplement S27). Failure counts alone hide this loss of margin. Halving or doubling the conditional probability of the compound outages gives objectives of 297.1074 and 303.2561 CU at the original allowance. Both designs pass all 302 dates under the respective probability vectors (Supplement S15).

In the three-hour PROP master containing events 19 and 23, varying heat demand by ±50% changes total CHP input by less than 0.5 kW relative to the base case. The rating at hub 1, however, ranges from 3,400.01 to 3,579.76 kW. Changing the annual CHP charge by ±30% leaves total capacity unchanged. All four perturbations retain a CHP-only portfolio in this restricted test (Supplement S28).

Re-evaluating the four fixed hourly plans over seasonal normal windows lowers all annual objectives by about USD 138.42 and preserves the ranking. Repricing CHP in 2024 dollars raises the GRAD premium over POOL from USD 185.54 to USD 249.84 with capacities held fixed. When we combine seasonal weights and common-year prices and reoptimize the three-hour model for events 19 and 23, the GRAD premium is USD 206.99 per year. This last comparison covers the two retained events (Supplement S29).

The feeder LP can send power in both directions on a branch. Two dispatches with the same local losses can therefore have very different line losses. We therefore minimize gross transfers after fixing the optimal service ratio and total critical ENS to numerical tolerance. In a balanced AC replay of three events for POOL and GRAD, this tie-break reduces the largest active balancing adjustment from 358.98 to 10.85 kW. In event 19, the POOL replay exceeds the voltage limits in 203 bus-hours, with a maximum deviation of 0.000034 p.u. Scheduling within 0.951–1.049 p.u. keeps the replay within 0.95–1.05 p.u. for both portfolios in event 19. The minimum graded ratios remain 1.191 for POOL and 1.000 for GRAD. The reference buses still absorb active-power corrections of up to 7.80 and 9.08 kW, respectively. The check thus measures voltage consistency conditional on that adjustment (Supplement S30).

### 5.3. Discussion

#### 5.3.1. Local commitments and capacity placement

The portfolio comparison separates two interventions available to a planner. The first changes how much loss each area can tolerate. The second changes how much supply can reach that area. The two interventions interact because an allowance may be exhausted during a few hours when imports are unavailable. The Net2 siting experiment identifies the physical cause by holding the capacity increment fixed. The four-policy comparison then asks how an investment model responds when the total permitted loss is held fixed.

The practical test is to give the system operator the best possible chance to meet the local commitments with the proposed investment. Where a feasible redispatch exists, the operator can examine how to implement it. An infeasible redispatch with an adequate aggregate budget directs attention to the affected area, its ties and the local conversion limits during the binding hours. Once aggregate service also fails, redistributing the allowance alone cannot deliver the stipulated system target. The 48- and 60-hour stress tests illustrate this transition for a single profile. The transition time will depend on fuel access, load and the configuration of the surviving network.

A service authority would need to specify tolerable energy loss using information about local critical demand, on-site backup and restoration requirements. Across nine priority assignments the objective varies by about 0.004%. As the first priority multiplier decreases from 1.00 to 0.10, battery capacity at member 1 increases from 0.901 to 1.478 kWh. The largest common ratio reaches zero at multipliers of 0.25 and 0.35 before increasing to 0.066 at 0.10. Tightening one area's share releases allowance elsewhere, so the margin under the original standard need not improve monotonically. The two nondominated sampled allocations in Fig. S22 describe these nine choices. They cannot determine a community's preferred standard.

#### 5.3.2. When screening reduces the investment problem

The capacity-dependent ranking has most scope to reduce the master when the order of scarcity changes as equipment is added. When a fixed ranking already identifies the binding periods, exact verification dominates the number of calls. The five-method comparison in Supplement S22 and the enlarged networks in Supplements S17 and S26 report the alternatives separately. The active-power pilot in Supplement S9 detects 36 of 41 failures. The voltage-constrained tests in Supplement S12 expose additional delivery restrictions.

#### 5.3.3. Evidence and scope

The daily experiment uses regional load shapes and prescribed outage probabilities. Its replay counts measure performance on a fixed sequence of dates. The feeder experiment combines published topology with constructed demand, priority and contingency assumptions. The common-allowance test is exact within the stated linear recourse model and its full-information dispatch. A field application would require phase-specific power flow, discrete controls, protection coordination and information on the fuel and stored energy actually available at the onset of an outage.

Annual operating expenditure is represented by a single normal block. In the baseline solution, recovered heat can be discarded and normal grid and gas prices are constant. These assumptions affect the relative value of CHP and storage. The price adjustment and battery-cost experiment measure different effects. Repricing a fixed investment changes its accounting cost. Reoptimizing after a battery-price change can alter the technology mix itself. A utility investment appraisal would require seasonal operating weights, site-specific costs and actual interruption records.

## 6. Conclusion

A system-wide service limit can be met even when no dispatch satisfies all local commitments. In the three-microgrid replay, eight failures of the pooled investment persist after optimal redispatch. In the separate siting experiment, the same CHP increment eliminates all ten failures of the net-demand design only when installed inside the affected area.

On the feeder, giving every zone the same energy allowance leaves a small high-priority zone exposed. At the benchmark prices the priority-weighted plan costs less than the equal-allocation plan and meets the graded limits throughout the 100-event investment set. Both plans fail the same additional event in the 90-event replay because aggregate supply falls short. Together these results identify the decision for which local planning is most useful. Where total supply remains adequate, planners should check which loads remain connected to usable capacity. Where the total allowance is already exceeded, maintaining service also requires additional deliverable energy.

Energy-balance screening reduces the number of dispatch blocks needed to identify the investment. The final dispatch checks remain necessary, particularly when voltage limits or storage trajectories bind. The next step is to test the resulting capacity locations against metered critical loads and observed fuel and network outages.

### Data and code availability

The accompanying research archive contains processed regional profiles, feeder inputs, candidate indices, investment decisions, dispatch records and analysis scripts. Supplement S15 documents the load correction and the replay of the original series. Supplements S16–S18 cover numerical precision, direct optimization and held-out feeder events. Supplements S21–S26 document the local valuation, decomposition controls, priority sweep, duration tests and network extension. Source data are identified in \[40–44,46–50,52\]. Supplements S27–S30 contain the budget, technology, seasonal and power-flow checks.

### Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During preparation of this manuscript, the author used ChatGPT (OpenAI) to assist with drafting and revising the text, developing and debugging optimization and audit code, and preparing schematic diagrams and plotting scripts. Numerical results were obtained from the optimization and dispatch calculations described in Section 5.1. The scripts generate quantitative plots from the recorded model outputs.

## References

\[1\] Panteli M, Mancarella P. Influence of extreme weather and climate change on the resilience of power systems: Impacts and possible mitigation strategies. Electric Power Systems Research 2015;127:259--270. https://doi.org/10.1016/j.epsr.2015.06.012

\[2\] Panteli M, Mancarella P, Trakas DN, Kyriakides E, Hatziargyriou N. Metrics and quantification of operational and infrastructure resilience in power systems. IEEE Transactions on Power Systems. 2017, 32(6), 4732–4742. https://doi.org/10.1109/TPWRS.2017.2664141

\[3\] Li Z, Shahidehpour M, Aminifar F, Alabdulwahab A, Al-Turki Y. Networked microgrids for enhancing the power system resilience. Proceedings of the IEEE. 2017, 105(7), 1289–1310. https://doi.org/10.1109/JPROC.2017.2685558

\[4\] Hirsch A, Parag Y, Guerrero J. Microgrids: A review of technologies, key drivers, and outstanding issues. Renewable and Sustainable Energy Reviews 2018;90:402-411. https://doi.org/10.1016/j.rser.2018.03.040

\[5\] Mashayekh S, Stadler M, Cardoso G, Heleno M. A mixed integer linear programming approach for optimal DER portfolio, sizing, and placement in multi-energy microgrids. Applied Energy 2017;187:154-168. https://doi.org/10.1016/j.apenergy.2016.11.020

\[6\] Mashayekh S, Stadler M, Cardoso G, Heleno M, Madathil SC, Nagarajan H, Bent R, Mueller-Stoffels M, Lu X, Wang J. Security-Constrained Design of Isolated Multi-Energy Microgrids. IEEE Transactions on Power Systems 2018;33(3):2452-2462. https://doi.org/10.1109/tpwrs.2017.2748060

\[7\] Wang Z, Hou H, Zhao B, Zhang L, Shi Y, Xie C. Risk-averse stochastic capacity planning and P2P trading collaborative optimization for multi-energy microgrids considering carbon emission limitations: An asymmetric Nash bargaining approach. Applied Energy 2024;357:122505. https://doi.org/10.1016/j.apenergy.2023.122505

\[8\] Xu Z, Chen Y, Sang L, Qiu H, Wu Z, Ye H. Resilience-oriented planning for microgrid clusters considering P2P energy trading and extreme events. Applied Energy 2025;388:125560. https://doi.org/10.1016/j.apenergy.2025.125560

\[9\] Li T, Guo X. Optimal hydrogen-assisted resilient schedule of networked multi-energy microgrids under flexible responsive load and risk analysis. Energy 2026;345:139938. https://doi.org/10.1016/j.energy.2026.139938

\[10\] Ezzati F, Dong ZS, Lim G, Jiao J. Resilient microgrid planning for socially vulnerable communities. Applied Energy 2026;410:127434. https://doi.org/10.1016/j.apenergy.2026.127434

\[11\] Zhou Y, Zamzam AS, Bernstein A. Networked microgrid topology reconfiguration to promote fairness in proactive load shedding. Electric Power Systems Research 2026;253:112557. https://doi.org/10.1016/j.epsr.2025.112557

\[12\] Shen F, Wu Q, Zhao J, Wei W, Hatziargyriou ND, Liu F. Distributed Risk-Limiting Load Restoration in Unbalanced Distribution Systems With Networked Microgrids. IEEE Transactions on Smart Grid 2020;11(6):4574-4586. https://doi.org/10.1109/tsg.2020.2995099

\[13\] Gholami A, Shekari T, Grijalva S. Proactive Management of Microgrids for Resiliency Enhancement: An Adaptive Robust Approach. IEEE Transactions on Sustainable Energy 2019;10(1):470-480. https://doi.org/10.1109/tste.2017.2740433

\[14\] Nelson J, Johnson NG, Fahy K, Hansen TA. Statistical development of microgrid resilience during islanding operations. Applied Energy 2020;279:115724. https://doi.org/10.1016/j.apenergy.2020.115724

\[15\] Mokhtari A, Heydari Tafreshi AM. Operation of Microgrids Under Uncertainty With Critical Loads. IET Generation, Transmission & Distribution 2026;20(1):e70237. https://doi.org/10.1049/gtd2.70237

\[16\] Cai S, Xie Y, Wu Q, Zhang M, Jin X, Xiang Z. Distributionally robust microgrid formation approach for service restoration under random contingency. IEEE Transactions on Smart Grid 2021;12:4926--4937. https://doi.org/10.1109/TSG.2021.3095485

\[17\] Pecenak ZK, Stadler M, Mathiesen P, Fahy K, Kleissl J. Robust design of microgrids using a hybrid minimum investment optimization. Applied Energy 2020;276:115400. https://doi.org/10.1016/j.apenergy.2020.115400

\[18\] Teichgraeber H, Küpper LE, Brandt AR. Designing reliable future energy systems by iteratively including extreme periods in time-series aggregation. Applied Energy 2021;304:117696. https://doi.org/10.1016/j.apenergy.2021.117696

\[19\] Hilbers AP, Brayshaw DJ, Gandy A. Reducing climate risk in energy system planning: A posteriori time series aggregation for models with storage. Applied Energy 2023;334:120624. https://doi.org/10.1016/j.apenergy.2022.120624

\[20\] Brown PR, Cole WJ, Mai T. An interregional optimization approach for time series aggregation in continent-scale electricity system models. Energy 2025;324:135830. https://doi.org/10.1016/j.energy.2025.135830

\[21\] Teichgraeber H, Brandt AR. Clustering methods to find representative periods for the optimization of energy systems: An initial framework and comparison. Applied Energy 2019;239:1283--1293. https://doi.org/10.1016/j.apenergy.2019.02.012

\[22\] Kotzur L, Markewitz P, Robinius M, Stolten D. Impact of different time series aggregation methods on optimal energy system design. Renewable Energy 2018;117:474--487. https://doi.org/10.1016/j.renene.2017.10.017

\[23\] Kotzur L, Markewitz P, Robinius M, Stolten D. Time series aggregation for energy system design: Modeling seasonal storage. Applied Energy 2018;213:123--135. https://doi.org/10.1016/j.apenergy.2018.01.023

\[24\] Benders JF. Partitioning procedures for solving mixed-variables programming problems. Numerische Mathematik 1962;4:238--252.

\[25\] Geoffrion AM. Generalized Benders decomposition. Journal of Optimization Theory and Applications 1972;10:237--260. https://doi.org/10.1007/BF00941148

\[26\] Rahmaniani R, Crainic TG, Gendreau M, Rei W. The Benders decomposition algorithm: A literature review. European Journal of Operational Research 2017;259:801--817. https://doi.org/10.1016/j.ejor.2016.12.005

\[27\] Van Slyke RM, Wets R. L-shaped linear programs with applications to optimal control and stochastic programming. SIAM Journal on Applied Mathematics 1969;17:638--663. https://doi.org/10.1137/0117061

\[28\] Birge JR, Louveaux FV. A multicut algorithm for two-stage stochastic linear programs. European Journal of Operational Research 1988;34:384--392. https://doi.org/10.1016/0377-2217(88)90159-2

\[29\] Magnanti TL, Wong RT. Accelerating Benders decomposition: Algorithmic enhancement and model selection criteria. Operations Research 1981;29:464--484.

\[30\] Hooker JN, Ottosson G. Logic-based Benders decomposition. Mathematical Programming 2003;96:33--60. https://doi.org/10.1007/s10107-003-0375-9

\[31\] Codato G, Fischetti M. Combinatorial Benders’ cuts for mixed-integer linear programming. Operations Research. 2006, 54(4), 756–766. https://doi.org/10.1287/opre.1060.0286

\[32\] Zeng B, Zhao L. Solving two-stage robust optimization problems using a column-and-constraint generation method. Operations Research Letters 2013;41:457--461. https://doi.org/10.1016/j.orl.2013.05.003

\[33\] Masternak C, Meunier S, Brisset S, Reinbold V. Microgrid sizing and energy management using Benders decomposition algorithm. Sustainable Energy, Grids and Networks 2024;38:101314. https://doi.org/10.1016/j.segan.2024.101314

\[34\] Pereira MVF, Pinto LMVG. Stochastic optimization of a multireservoir hydroelectric system: A decomposition approach. Water Resources Research 1985;21:779--792. https://doi.org/10.1029/WR021i006p00779

\[35\] Constante-Flores GE, Conejo AJ. Security-constrained unit commitment: A decomposition approach embodying Kron reduction. European Journal of Operational Research 2024;319:427--441. https://doi.org/10.1016/j.ejor.2023.06.013

\[36\] Jabr RA. Robust transmission network expansion planning with uncertain renewable generation and loads. IEEE Transactions on Power Systems 2013;28:4558--4567. https://doi.org/10.1109/TPWRS.2013.2267058

\[37\] Rockafellar RT, Uryasev S. Optimization of conditional value-at-risk. The Journal of Risk 2000;2(3):21-41. https://doi.org/10.21314/jor.2000.038

\[38\] Rockafellar R, Uryasev S. Conditional value-at-risk for general loss distributions. Journal of Banking & Finance 2002;26(7):1443-1471. https://doi.org/10.1016/s0378-4266(02)00271-6

\[39\] Artzner P, Delbaen F, Eber J, Heath D. Coherent Measures of Risk. Mathematical Finance 1999;9(3):203-228. https://doi.org/10.1111/1467-9965.00068

\[40\] Wiese F, Schlecht I, Bunke W, Gerbaulet C, Hirth L, Jahn M, Kunz F, Lorenz C, Mühlenpfordt J, Reimann J, Schill W. Open Power System Data -- Frictionless data for electricity system modelling. Applied Energy 2019;236:401-409. https://doi.org/10.1016/j.apenergy.2018.11.097

\[41\] OPEN POWER SYSTEM DATA. Data package time series, version 2020-10-06. 2020. https://doi.org/10.25832/time_series/2020-10-06

\[42\] Kersting WH. Radial distribution test feeders. IEEE Power Engineering Society Winter Meeting 2001;2:908--912. https://doi.org/10.1109/PESW.2001.916993

\[43\] EPRI. OpenDSS examples, documentation and IEEE distribution test cases. https://opendss.epri.com/ExamplesDocsandTestCases.html (accessed 17 December 2026).

\[44\] Mostafa HAAM. Zonal Energy Management and Optimization System (ZEMOS) for Smart Grid Applications. PhD thesis, University of Waterloo, 2014, Appendix B, Tables B.1--B.3. https://central.bac-lac.gc.ca/.item?app=Library&id=TC-OWTU-8634&oclc_number=892200163&op=pdf

\[45\] Baran ME, Wu FF. Optimal sizing of capacitors placed on a radial distribution system. IEEE Transactions on Power Delivery 1989;4(1):735--743. https://doi.org/10.1109/61.19266

\[46\] Coelho FCR. Alocação de geração distribuída em sistemas de distribuição de energia elétrica via metaheurística empírica discreta. PhD thesis, Universidade Federal de Juiz de Fora, 2018, IEEE 123-node test-feeder impedances appendix. https://repositorio.ufjf.br/jspui/bitstream/ufjf/6506/1/franciscocarlosrodriguescoelho.pdf

\[47\] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, Table 2-4, 100-kW plant (2013 USD). https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

\[48\] National Renewable Energy Laboratory (now National Laboratory of the Rockies). Annual Technology Baseline 2024b: Commercial Battery Storage, Table 1 (2022 USD). https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage (accessed 17 December 2026).

\[49\] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average (12.75 cents/kWh). https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html (accessed 17 December 2026).

\[50\] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/NG_SUM_LSUM_A_EPG0_PCS_DMCF_A.htm

\[51\] Cardoso G, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur L. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059-1069. https://doi.org/10.1016/j.apenergy.2018.09.185

\[52\] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

\[53\] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011--8023 (in Chinese). https://doi.org/10.13334/j.0258-8013.pcsee.240835

\[54\] Federal Energy Regulatory Commission, North American Electric Reliability Corporation and Regional Entities. The February 2021 Cold Weather Outages in Texas and the South Central United States. Final report; November 2021. https://www.ferc.gov/sites/default/files/2021-11/Cold%20Weather%20Report_%20November%202021.pdf

\[55\] US Bureau of Labor Statistics. Historical Consumer Price Index for All Urban Consumers (CPI-U). US city average, all items, annual averages, 1982–84 = 100. December 2024. https://www.bls.gov/cpi/tables/supplemental-files/historical-cpi-u-202412.pdf
