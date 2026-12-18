# Resilience planning for critical-service areas in interconnected multi-energy microgrids

Yuankai Zhang

School of Engineering Science, University of Chinese Academy of Sciences, Beijing, China

## Highlights

- Collective energy adequacy can conceal local critical-load failures.
- Equal budgeting permits 3.20 times a high-priority zone's graded allowance.
- Local planning removes eight masked failures in a quality-controlled replay.
- Fuel derating increases subsequent failing dates from zero to 128.
- Energy-balance screening selects recourse blocks under exact verification.

## Abstract

Regional multi-energy microgrids can meet an aggregate resilience target while an essential-service area remains inadequately supplied. The spatial mismatch arises when network interruptions and fuel availability limit the electricity and heat that can reach particular critical loads. This study formulates local service constraints using outage-conditioned conditional value-at-risk (CVaR), allocates a fixed total allowance by critical demand and priority, and develops energy-balance screening for column-and-constraint generation (C&CG). Among 302 quality-controlled dates outside the training window, pooled planning has eight masked local failures; equal, load-proportional and graded planning eliminate them. A 20% fuel derating increases failures of the year-based portfolio from zero to 128, illustrating the joint role of heat and electricity conversion. A balanced-equivalent IEEE 123-node feeder combines voltage restrictions, network losses and 72-hour linked storage. In a 36-hour joint interruption the equal-budget portfolio permits 314.10 kWh of critical energy not served in a high-priority zone, 3.20 times its graded allowance of 98.17 kWh. Graded investment satisfies all 100 training events at an annual objective USD 185.54 above the pooled optimum. On the 358-date graded problem, energy-balance-guided C&CG selects three blocks and requires 355 exact checks, compared with five and 376 for ranked C&CG. Priority and probability perturbations investigate the sensitivity of the installed portfolio. These results establish a link between geographically differentiated service requirements, fuel continuity and the spatial configuration of resilient conversion and storage resources in the modeled cases.

**Keywords:** Multi-energy microgrids; critical-load resilience; graded service; conditional value-at-risk; energy-balance screening; distribution networks

## Nomenclature

**Abbreviations:** CHP — combined heat and power; COP — coefficient of performance; C&CG — column-and-constraint generation; CU — benchmark cost unit; CVaR — conditional value-at-risk; ENS — energy not served; GB — gas boiler; HP — heat pump; IES — integrated energy system; LP — linear program; OPSD — Open Power System Data; PV — photovoltaics; SOC — state of charge; TES — thermal energy storage; UTC — Coordinated Universal Time.

**Indices and sets:** $i,j$, members or nodes (in the feeder model); $d$, date; $s$, joint scenario; $t$, hour or dispatch slot; $D$, outage-scenario set; $\mathcal T$, candidate-date set; $A$, nonempty subset of members; $I$, contiguous time interval; $I_s$, outage-hour set; $n$, number of members; $h$, interval duration (h).

**Risk and service:** $P_i^c$, reference critical power (kW); $\gamma_i$, relative loss allowance multiplier; $\widehat M_d,\widehat A_d,\widehat B_d$, budget-normalized risk and screening metrics;  $\pi_s$, unconditional scenario probability; $p$, total outage probability; $w_s$, conditional scenario weight; $\alpha,\beta$, conditional and calibrated unconditional CVaR confidence; $\varepsilon,\varepsilon_i$, total and member critical-energy allowances (kWh); $e$, equal member allowance (kWh); $U_{is},U_s$, member and pooled critical ENS (kWh); $R_\alpha$, CVaR operator; $M_d(K)$, exact minimum worst-member risk; $A_d(K)$, exact minimum pooled risk; $B_d(K)$, lower bound on member risk; $\theta_s$, tail-envelope weight.

**Capacity and operation:** $K$, investment capacity vector; $K_f,K_g,K_p$, CHP, boiler and heat-pump input ratings (kW); $K_e,K_h$, electrical and thermal storage ratings (kWh); $f,g,h$, CHP fuel, boiler fuel and heat-pump electrical input (kW); $L,H$, electricity and heat demand (kW); $r,\bar r$, utilized and available renewable power (kW); $b,\bar b$, purchased power and its availability limit (kW); $q_{ij},q_i$, bilateral transfer and net import (kW); $c,u,S$, charging power, discharge power and SOC; $B$, installed storage energy rating; $\ell^c,\ell^o$, critical and ordinary load curtailment (kW); $z$, heat rejection (kW) or CVaR threshold in Eq. (2); $b^R$, battery reserve (kW); $\tau$, reserve duration (h); $\lambda$, fuel availability fraction; $\Delta t$, time step (h).

**Screening and economics:** $N_{AIs}$, net critical demand (kWh); $Q_{AIs}$, boundary import upper bound (kWh); $E_{AIs},T_{AIs}$, electrical and coupled deficit (kWh); $Z_{As},L_{As}$, maximum scenario interval deficit; $B_j(h)$, storage contribution upper bound; $C_{is}$, scenario cost; $J$, objective; $c^{cap}$, unit capacity charge; $c_t^b$, grid energy tariff; $V$, throughput. In the feeder, $P,Q$ denote active and reactive power, $v$ squared per-unit voltage, and $r_{ij},x_{ij}$ equivalent impedances.

## 1. Introduction

Hospitals, emergency coordination centres and other essential-service facilities depend on the availability of energy at their own locations. An interconnected microgrid network may have adequate generating capacity in total and still fail to supply a particular service area during an outage. A damaged tie or reduced gas access changes which resources can physically reach the load. With local combined heat and power (CHP), mandatory heat demand can further restrict the electricity that is available to critical users. Resilience metrics characterize the duration and depth of service loss \[1,2\], but a single aggregate limit can conceal the geographical allocation of that loss. Regional planning therefore requires decisions about where to install resilient resources and which local service standards they must satisfy. The facilities listed here motivate the application to critical-service areas; the modeled priorities are hypothetical area-level service standards.

The practical quantity of interest is not simply how much energy is missing, but where that energy is missing and whether the loss breaches the agreed service standard for that location. The feeder experiment illustrates the distinction: a small high-priority zone can be allocated the same absolute allowance as a much larger zone while its relative loss is far greater. The analysis below evaluates that mismatch using a common dispatch criterion and matched investment problems.

Networked microgrids can strengthen power-system resilience \[3\], using diverse distributed resources and operating arrangements \[4\]. Multi-energy design optimizes resource portfolios, sizes and placement \[5\], including security-constrained isolated systems \[6\]. Risk-averse capacity planning with peer-to-peer trading \[7\], resilience-oriented cluster planning under extreme events \[8\], and resilient hydrogen-assisted scheduling \[9\] cover different investment and operating decisions. Physical coupling is central: CHP produces electricity and heat from the same fuel, heat pumps consume electricity, and electrical and thermal stores move energy in time. Interconnection permits resource sharing during normal operation; a compound disturbance changes the available topology. Additional capacity at one hub may consequently be ineffective at another. We study this question using a common planning objective rather than strategic allocation of trading revenues, so the service consequences of different capacity locations and selected periods can be compared under identical economics.

Planning for socially vulnerable communities \[10\] and network reconfiguration for fair load shedding \[11\] motivate attention to who receives service. Risk-limiting restoration \[12\], adaptive robust preparation \[13\], islanding statistics \[14\], critical-load operation under uncertainty \[15\], and distributionally robust microgrid formation \[16\] address uncertain disruptions from different decision stages. Here we distinguish a bound on the risk of summed losses from simultaneous limits on members' risks. Even under identical scenarios and confidence, the feasible investment sets need not coincide. The pooled metric describes aggregate consequences; member constraints require that a shared dispatch can protect each member. Conditional value-at-risk (CVaR) accounts for the magnitude of tail loss. Calibration of its probability space is also important: if the normal state has zero loss, the worst 10% of outcomes conditional on a 6% outage probability occupies 0.6% of the unconditional distribution. We treat the probabilities as prescribed, separating calibration from their estimation.

Representative periods reduce operational model size \[17,18,19,20,21,22\]. Clustering emphasizes similarity in inputs, whereas iterative enrichment selects conditions that a candidate design cannot accommodate \[18,19\]. Linking storage states retains chronological flexibility \[23\]. For interconnected energy hubs, the largest aggregate peak need not be the binding service event. Renewable scarcity, heating demand and tie availability interact with the placement of capacity. Ranking by stressed net demand is useful but independent of the installed design: a date limiting a small local CHP plant may be unimportant after investment. We use energy balance over contiguous hours and member subsets to identify resource scarcity at the current capacity vector, complementary to representative-day cost approximation and fixed chronological selection.

Benders decomposition separates investment and dispatch with cuts \[24–27\]; multicut, Pareto-oriented, logic-based and combinatorial variants change how recourse information is returned to the master \[28–31\]. C&CG introduces complete violated recourse blocks \[32\]. Applications of decomposition include microgrid sizing, hydroelectric planning, security-constrained commitment and transmission investment \[33–36\]. Energy-balance inequalities fit within this established framework: they identify violations before solving full dispatch and can be used as valid capacity-space cuts or to select complete blocks. Exact separation is needed when relaxed balances pass but the operational trajectory is infeasible. A prespecified net-demand ranking is a particularly relevant comparator because it may already locate binding events at little additional cost. Table 1 positions the relevant studies; a dash indicates an attribute not established here, rather than absence.

**Table 1. Comparison with representative studies**

| Reference | System / energy scope | Service or planning focus | Risk / uncertainty | Solution approach | Local service distinction |
|:---|:---|:---|:---|:---|:---|
| \[1,2\] | Electric power system | Resilience metrics | Extreme weather | Metrics | — |
| \[5,6\] | Multi-energy microgrids | DER sizing, placement; security | — | MILP \[5\] | — |
| \[7\] | Multi-energy microgrids / P2P | Capacity and trading | Risk-averse stochastic | Nash bargaining | — |
| \[8,9\] | Microgrid clusters / multi-energy networks | Resilience planning or scheduling | Extreme events; risk | — | — |
| \[10,11\] | Microgrid / microgrid network | Vulnerability; fair load shedding | — | Planning / reconfiguration | Fairness or vulnerable groups |
| \[12,16\] | Distribution systems / networked microgrids | Service restoration | Risk-limiting / DRO | Distributed restoration / formation | — |
| \[18,19,23\] | Energy-system planning | Reliability, climate, storage chronology | Time-series uncertainty | Extreme-period / time-series aggregation | — |
| \[32,33\] | Robust optimization / microgrid sizing | Recourse / capacity | Robust \[32\] | C&CG / Benders | — |
| This work | Daily multi-energy network; 123-bus feeder, 8 zones | Critical ENS limits; location and time of shortfall | Conditional CVaR; deterministic stress budgets | Energy-balance-guided C&CG and exact dispatch | Matched pooled, equal, load-proportional, and graded service |

The contribution is a service-resolved planning formulation and a physical mechanism for locating the recourse that enforces it. We evaluate these at two scales (Fig. 1). The historical daily layer retains a prescribed probability model to investigate risk calibration and the gap between pooled and member feasibility. The consecutive-event layer uses a 123-bus feeder-derived network to examine the same local-service question under voltage, reactive-power, loss and linked-storage restrictions. Because the constructed events have no calibrated occurrence probabilities, that layer uses a deterministic energy budget, not artificial probability weights. Three specific contributions follow.

(1) **Spatial critical-load service formulation.** We assign a fixed total allowance according to reference critical demand and relative priority, distinguish minimum pooled risk from minimum worst-member risk under one physical recourse set, and calibrate outage-conditioned CVaR. After quality control of the 302 later dates, two physics-selected planning dates remove ten masked failures compared with net-demand selection. In the four-policy comparison, the pooled portfolio leaves eight masked failures; equal, proportional and graded service constraints remove them. The separate priority experiment determines how much of the service distinction is attributable to the relative allowance rather than its total.

(2) **Energy-balance screening within C&CG.** A contiguous-interval deficit over a member subset, normalized by its combined service allowance, gives a necessary capacity inequality; a certified violation selects a full recourse block. With 358 candidates, the number of added blocks decreases from 27 to two and exact solves from 1,222 to 358 relative to chronological C&CG, compared with five blocks and 391 solves under prespecified ranking. The procedure maintains the full-set exact stopping condition.

(3) **Spatial investment under consecutive disturbances.** A 123-node feeder-derived model couples hourly voltage and reactive balance, line losses, fuel availability and linked storage with capacity decisions. Under a 36-hour joint interruption, equal budgeting permits 314.10 kWh of loss in a zone whose graded allowance is 98.17 kWh; the graded optimum meets all 100 modeled investment events. Controlled storage replays and coarse-to-hourly refinement separate energy availability in time from electrical deliverability in space.

![Figure 1](v10_assets/Figure_01.png)

Fig. 1. Critical-load protection and the two model scales. (a) Hypothetical essential-service areas with interrupted electricity delivery; (b) deterministic normalized ENS geometry illustrating a pooled pass and simultaneous local failure; (c) original anchor-day aggregate critical demand and renewable availability in the daily tier; (d) original IEEE 123-node balanced-equivalent feeder topology, with colour-coded zones and square hub markers (schematic tree embedding). The two model scales address the same local-service question under different scenario interpretations.

Section 2 develops the outage-conditioned service measures. Section 3 describes the capacity and dispatch model and its operating assumptions. Section 4 derives the energy-balance screening inequalities and the recourse-block algorithm. Section 5 specifies data, scenario design, baselines and evaluation metrics. Sections 6 and 7 present and interpret the results, including sensitivity to fuel and storage assumptions; Section 8 concludes.

## 2. Critical-load risk and member service constraints

### 2.1. Outage-conditioned risk

Let i, d, s and t index members, dates, joint scenarios and hours. An outage scenario belongs to D if grid access is lost for at least one hour. We use unconditional probabilities π, outage probability p and conditional weights w. Critical energy not served U includes all hours of a scenario day, including any unmet load outside the interrupted hours. The time step is one hour. We suppress the date index where unambiguous.

$$
p = \sum_{s \in D}\pi_{s},\quad w_{s} = \pi_{s}/p,\quad U_{is} = \sum_{t}\ell_{ist}^{c}\Delta t,\quad U_{s} = \sum_{i}U_{is} \tag{1}
$$

For a nonnegative loss vector X, upper-tail CVaR is the average loss over the worst probability mass 1−α. The expression below handles discrete losses by taking the required fraction of the mass at a quantile \[37,38\]. A nonnegative threshold suffices here.

$$
R_{\alpha}(X;w) = \min_{z \geq 0}\left\{ z + \frac{\sum_{s}w_{s}(X_{s} - z)_{+}}{1 - \alpha} \right\} \tag{2}
$$

**Proposition 1.** Suppose p is positive and the loss is zero outside D. An outage-conditioned confidence level α has the following unconditional equivalent.

$$
\beta = 1 - p(1 - \alpha),\quad\quad R_{\beta}(X;\pi) = R_{\alpha}(X;w) \tag{3}
$$

At a fixed confidence level, a second relation holds when the outage probability is no larger than the tail mass.

$$
R_{\alpha}(X;\pi) = \frac{p}{1 - \alpha}\, E(X \mid D),\quad\quad p \leq 1 - \alpha \tag{4}
$$

**Proof.** At any nonnegative threshold, the unconditional expected excess equals p times the conditional expected excess. Substituting 1−β = p(1−α) into Eq. (2) makes the two minimization objectives equal for every threshold. For Eq. (4), every positive outcome fits within the unconditional tail and zero losses fill any remaining probability mass.

When the zero-normal-loss condition holds over the feasible domain, the calibrated constraints have identical feasible sets. Normal-scenario losses are recorded in the anchor-day experiments to check this premise at the reported solutions.

### 2.2. A common dispatch for all members

The total service allowance ε is divided equally among n members (n = 3 in the reference system). Monotonicity, positive homogeneity and subadditivity apply under the same conditional distribution \[39\]. Local budgets therefore imply a collective upper bound; in Eq. (5) the reference example uses n = 3.

$$
R_{\alpha}\left( \sum_{i}U_{i};w \right) \leq \sum_{i}R_{\alpha}(U_{i};w) \leq \sum_{i}\varepsilon_{i} = \varepsilon \tag{5}
$$

The converse need not hold. Fix capacities K and let the daily recourse set include the joint dispatch of every outage scenario (four in the reference distribution). Define the smallest attainable worst-member risk as

$$
M_{d}(K) = \min_{x \in X_{d}(K)}\max_{i}R_{\alpha}(U_{i}(x);w) \tag{6a}
$$

For empty recourse, M is infinite. With equal budgets, all members can be served within their allowances exactly when M ≤ ε/n (ε/3 for the reference system). A shared upper bound on the member CVaRs, with a separate threshold and excess vector for each member, couples the members through a common feasible dispatch. For positive unequal allowances, the same test can be expressed by minimizing the maximum ratio of risk to allowance.

Minimizing the pooled loss risk over exactly the same recourse set gives the collective feasibility measure.

$$
A_{d}(K) = \min_{x \in X_{d}(K)}R_{\alpha}\left( \sum_{i}U_{i}(x);w \right) \tag{6b}
$$

Equation (5) implies that M ≤ ε/n entails A ≤ ε; for the reference n = 3. When A ≤ ε and M \> ε/n, a dispatch can satisfy the pooled budget, but every dispatch violates at least one member budget. Both minima are infinite if the recourse set is empty.

### 2.3. Service allowances for areas of different priority

The equal-budget case makes it possible to isolate the effect of member-level service constraints. In a regional network, however, an area containing an essential facility may require a stricter service standard per unit of critical demand than other areas. Let $P_i^c>0$ be a fixed reference value of critical electrical load and $\gamma_i>0$ a relative loss allowance multiplier, with smaller $\gamma_i$ indicating a stricter standard. A fixed total allowance can be distributed as

$$
\varepsilon_i=\varepsilon\frac{\gamma_iP_i^c}{\sum_j\gamma_j P_j^c}.
\tag{6c}
$$

Thus $\varepsilon_i/P_i^c$ is proportional to $\gamma_i$. The allocation depends on the reference load and the stated service standard, not on the installed capacities. The equal and load-proportional allocations isolate the roles of critical-load scale and priority.

For unequal positive budgets, retain the physical recourse set and define the normalized joint risk

$$
\widehat M_d(K;\boldsymbol\varepsilon)=\min_{x\in X_d(K)}\max_i\frac{R_\alpha(U_i(x);w)}{\varepsilon_i},\qquad
\widehat A_d(K)=A_d(K)/\varepsilon .
\tag{6d}
$$

By Eq. (5), for every common feasible dispatch, its pooled risk divided by the total allowance is bounded above by its largest local risk-to-allowance ratio. Taking the respective minima gives $\widehat A_d\le\widehat M_d$. We define a masked local service failure by $\widehat A_d\le1<\widehat M_d$. This is a conflict between service obligations, not an inference from any particular pooled dispatch. If physical recourse is empty, both quantities are infinite and the event is classified as physically infeasible. For the deterministic feeder events, the same argument applies directly to sums of critical ENS.

## 3. Capacity and dispatch model

### 3.1. Electricity and heat

Each member can install CHP and gas boilers, heat pumps, batteries and thermal storage. The conversion capacities are measured on the input side, and storage capacities by stored energy. Renewable availability is prescribed. In the daily reference network, members exchange electricity through lossless links and balance heat locally (Fig. 2).

![Figure 2](v9_assets/Figure_02.png)

Fig. 2. Networked integrated energy systems and outage-dependent connectivity. (a) Reference three-member electricity-sharing network; the equipment pictograms are illustrative, not site-specific installations. (b) Member-level energy hub with distinct electricity, gas and heat pathways, CHP/boiler conversion efficiencies, heat-pump COP, storage and critical/ordinary loads. (c) Grid and tie availability for the reference and augmented outage scenarios. Crossed indicators and dashed red ties denote unavailable connections.

Let f and g denote CHP and boiler gas inputs, h heat pump electricity, r renewable utilization, b grid purchases and q net imports. The electricity and heat demands are L and H. Storage charging and discharging are c and u, and z is heat rejection. The two curtailment variables refer to critical and ordinary load. Power is in kW.

$$
0.35f + r + b + u_{e} + q + \ell^{c} + \ell^{o} = L + h + c_{e} \tag{7}
$$

$$
0.45f + 0.9g + 3h + u_{h} = H + c_{h} + z \tag{8}
$$

$$
f \leq \lambda K_{f},\quad g \leq \lambda K_{g},\quad h \leq K_{p},\quad b \leq 20a,\quad r \leq \bar{r} \tag{9}
$$

$$
q_{i} = \sum_{j \neq i}q_{ij},\quad\quad q_{ij} = - q_{ji},\quad\quad|q_{ij}| \leq 4b_{ij} \tag{10}
$$

All physical variables except signed exchanges are nonnegative; curtailment cannot exceed the corresponding electricity demand. Grid and tie availability determine which connections can carry power, and λ is the available fraction of rated gas input (1 or 0.8 in the reference experiments). Equation (8) imposes heat balance as a hard constraint. A feasible emergency dispatch must therefore meet heat demand as well as the critical-load allowance. The daily model uses lossless active-power transfers; the feeder model in Section 5.4 resolves losses, ramping and voltages.

### 3.2. Storage and reserve

Both storage devices have end-of-hour state S and installed energy rating B. Charge and discharge efficiencies are each 0.95 and the corresponding power limits are 0.5B per hour. The matched daily reference comparison imposes 50% initial and terminal charge. The consecutive-event model links 72 hourly states with 50% charge at the initial and final boundaries; a daily-checkpoint control adds the identical 50% condition at intermediate midnights. The latter is a restriction of the linked model's feasible set.

$$
S_{t} = S_{t - 1} + 0.95c_{t}\Delta t - u_{t}\Delta t/0.95,\quad 0.2B \leq S_{t} \leq B \tag{11}
$$

$$
0 \leq c_{t},u_{t} \leq 0.5B,\quad\quad S_{- 1} = S_{23} = 0.5B \tag{12}
$$

On the anchor date, upward headroom must cover 10% of critical demand. Battery reserve is bounded by unused discharge power and by end-of-hour energy for a sustained response of τ = 1 h. Available CHP headroom supplies the balance.

$$
0 \leq b^{R} \leq 0.5B_{e} - u_{e},\quad\quad\tau b^{R} \leq 0.95(S_{e} - 0.2B_{e}) \tag{13}
$$

$$
0.35(K_{f} - f) + b^{R} \geq 0.1 \times 0.6L \tag{14}
$$

The reserve inequalities apply to the scheduled anchor-day operating point. In emergency dispatch, the reserved capacity is available for service; frequency dynamics are outside this static reserve model.

### 3.3. Cost and historical constraints

The anchor date is 1 October 2019. The vector cᶜᵃᵖ contains capacity charges per unit. Scenario cost C includes the same capacity charge in every scenario, so the charge enters the weighted objective once. The cost term combines the mean and the sum of member cost CVaRs under the unconditional distribution \[7\]. V is total storage throughput and the superscript b identifies the grid tariff.

$$
C_{is} = (c^{cap})^{\top}K_{i} + \sum_{t}\left\lbrack 0.32(f + g) + c_{t}^{b}b + 30\ell^{c} + 2\ell^{o} + 0.015V + 0.01z \right\rbrack\Delta t \tag{15}
$$

$$
J = \sum_{i}\left\lbrack 0.98\sum_{s}\pi_{s}C_{is} + 0.02R_{0.9}(C_{i};\pi) \right\rbrack \tag{16}
$$

$$
\min_{K,x_{0}}J\quad s.t.\quad(K,x_{0}) \in \mathcal{F}_{0},\quad M_{d}(K) \leq \varepsilon/3\quad(d \in \mathcal{T}) \tag{17}
$$

The anchor-day constraints cover five scenarios, member risk and reserve requirements, and an expected emissions cap of 350/3 kg per member. The gas and purchased-electricity emission factors are 0.202 and 0.92 kg/kWh, respectively. Additional dates enforce the four outage-scenario service constraints without an emissions cap. Keeping the anchor-day objective unchanged permits a comparison of the cost of different service requirements on a common numerical benchmark (CU). Annual investment and operating costs are evaluated in the separate feeder case.

### 3.4. Modeling assumptions and operating boundaries

The dispatch is modeled as a continuous optimization of hourly power and energy. Capacity decisions are common to all planning periods; scenario dispatch adapts to the realized availability of the grid, ties, renewable power and fuel. The daily investment experiment intentionally uses the anchor cost and a separate set of service-only blocks. Thus the addition of dates changes the feasible capacities, while keeping the objective and economic weights identical across comparison strategies. The daily heat profile and outage multipliers are constructed assumptions, and the service certificate applies to those profiles and the prescribed risk distribution. Feeder investment instead uses an annualized normal-operation cost proxy.

A member's critical demand is a specified fraction of its electrical load, ordinary load can be curtailed separately, and heat demand is a hard balance. Electricity can cross available ties; heat cannot be transferred between hubs. The daily model represents tie flows as lossless active power, whereas the feeder accounts for linear directional losses, reactive balance, continuous voltage control and ramp limits. Neither formulation commits discrete units or simulates frequency response or protection. CHP output and recovered heat are linked to fuel availability, so an outage with fuel derating can constrain heating and generation jointly. The models share the same one-way storage efficiencies and energy bounds; the consecutive-event model explicitly carries storage states through intermediate days. Within the deterministic event pool each event has its own initial and terminal boundary state, rather than chaining unrelated historical events into an invented sequence.

The exact recourse checks allow full knowledge of the realized event and its hourly profiles. This information structure provides a consistent benchmark for comparing installed portfolios. In practice, state of charge and operating headroom at outage onset depend on forecast accuracy, preparation decisions and market schedules. The preparation experiment in Supplement S4 freezes pre-outage actions under two tariffs and therefore addresses one aspect of this distinction.

## 4. Energy-balance screening and C&CG

### 4.1. Lower bounds from electricity and heat balance

Consider a nonempty subset A of members and a contiguous interval I of h hours within outage s. Capacities in this section are sums over A. Let Q be the maximum energy that can enter A across available boundary links during I. Internal transfers cancel. N is critical demand net of renewable availability and this bound on imports. For either store, B with a duration argument bounds its net energy contribution.

$$
N_{AIs} = \sum_{i \in A,t \in I}(0.6L_{ist} - {\bar{r}}_{ist})\Delta t - Q_{AIs} \tag{18}
$$

$$
B_{j}(h) = \min(0.5h,0.76)K_{j},\quad\quad j \in \{ e,h\} \tag{19}
$$

The storage contribution can be bounded independently in two complementary ways. Summing the state equation, net discharge over the interval is the decrease in stored energy multiplied by discharge efficiency, less the energy dissipated by charging and discharging. Because the feasible state ranges from 20% to 100% of the installed rating, the greatest deliverable energy from that state decrease is 0.95 × 0.8B = 0.76B. Independently, the maximum discharge power is 0.5B per hour, so a contiguous interval lasting h hours can receive no more than 0.5hB. The smaller of the two limits is valid regardless of charging inside the interval or the location of midnight. This explains the distinction between short-duration power scarcity and longer-duration energy scarcity.

Dropping ordinary load and heat pump consumption gives an electricity-only deficit E. Substituting the heat balance divided by the heat pump coefficient of performance gives the coupled deficit T. H with subset and interval indices denotes cumulative heat demand. These expressions assume full equipment availability.

$$
E_{AIs} = N_{AIs} - 0.35hK_{f} - B_{e}(h) \tag{20}
$$

$$
T_{AIs} = N_{AIs} + H_{AIs}/3 - 0.50hK_{f} - 0.30hK_{g} - B_{e}(h) - B_{h}(h)/3 \tag{21}
$$

Each unit of CHP fuel produces 0.35 units of electricity and 0.45 units of recovered heat. At a heat-pump COP of three, the heat can displace at most 0.15 units of electricity, resulting in the coupled coefficient of 0.50. Heat rejection and alternative heating equipment affect the attainable credit. Hence the electrical and coupled bounds capture different restrictions on service. Taking the maximum over intervals avoids double counting energy shortfalls.

$$
Z_{As} = \max_{I \subseteq I_{s}}\{ 0,E_{AIs},T_{AIs}\},\quad\quad B_{d}(K) = \max_{A \neq \varnothing}\frac{R_{\alpha}(Z_{A};w)}{|A|} \tag{22}
$$

Proposition 2 (necessary interval condition). The daily lower bound B in Eq. (22) cannot exceed the minimum feasible worst-member risk M in Eq. (6a).

**Proof.** For any feasible dispatch, critical demand served in the interval cannot exceed available local electricity, net storage output and boundary imports after mandatory heating electricity is deducted. Equations (20) and (21) each bound the subset\'s unserved energy from below. Nonnegative losses outside the interval preserve the inequalities for daily energy. Thus the sum of individual losses dominates Z scenario by scenario. Monotonicity and subadditivity bound the CVaR of Z by the sum of member CVaRs. Dividing by subset size bounds the result by the largest member CVaR for this dispatch. Taking the maximum over subsets and then the minimum over feasible dispatches proves the claim.

For unequal allowances, use the original scenario-wise subset deficit $Z_{As}$ in Eq. (22), but normalize its CVaR by the combined allowance of the affected subset:

$$
\widehat B_d(K;\boldsymbol\varepsilon)
=\max_{A\ne\varnothing}\frac{R_\alpha(Z_A;w)}{\sum_{i\in A}\varepsilon_i}.
\tag{22a}
$$

By the pointwise energy bound, CVaR monotonicity and subadditivity,
$R_\alpha(Z_A;w)\le \sum_{i\in A}R_\alpha(U_i;w)
\le (\sum_{i\in A}\varepsilon_i)\max_i R_\alpha(U_i;w)/\varepsilon_i$.
Taking the maximum over subsets and the minimum over the common recourse proves $\widehat B_d\le\widehat M_d$. A value above one selects a certified violating block; a passing test proceeds to exact separation. The same generalization applies to the deterministic feeder work, with the combined allowance of the zones intersecting the tested bus subset. With equal allowances this is the original bound in normalized units. In the pooled-only control the whole-system deficit is the relevant necessary test. The restricted-master and finite-set termination arguments are unchanged.

### 4.2. Date selection and stopping rule

Figure 3 summarizes energy-balance-guided block selection, exact separation and finite-set certification.

![Figure 3](v9_assets/Figure_03.png)

Fig. 3. Energy-balance screening and verification. (a) Anchor-day data and outage-conditioned risk calibration; (b) energy-deficit calculation over a member subset and contiguous interval; (c) restricted master, bound-guided block insertion and exact separation. The plotted two-block trajectory uses actual 358-date reference results.

**Step 1.** Solve the master problem for the anchor date and any previously selected dates. For each selected date, introduce a full 24-hour recourse block for all four outage scenarios, sharing only capacities across dates. Evaluate Eq. (22) on the candidate set. There are seven nonempty subsets in this three-member system. For a given duration and subset, capacity coefficients are constant across intervals, so only the largest right-hand side for each deficit needs to be retained.

Step 2. If the largest interval bound exceeds the member allowance by more than 10⁻⁶ kWh, introduce its recourse block and resolve the master. Otherwise evaluate Eq. (6a) in the prescribed candidate order, inserting a block at the first exact violation. The final pass checks every candidate; a hard-infeasible recourse problem is also a violated block.

**Step 3.** Stop when the complete check passes. The restricted master gives a lower bound on the full objective. Its incumbent capacities then admit a feasible dispatch for every date and attain that bound. Under independent daily recourse, exact optimization and consistent screening and enforcement domains, this establishes optimality on the finite set up to tolerance. Every unsuccessful iteration adds a new date. Infeasibility of a restricted master implies infeasibility of the full problem.

The import and storage bounds relax network and intertemporal restrictions. A positive exceedance proves infeasibility for that date; a passing bound is a necessary, not sufficient, condition for feasible dispatch. Using fewer subsets reduces enumeration work while retaining validity. The final exact check supplies the missing dispatch information.

### 4.3. Extension to larger networks and partial outages

Represent the network by a graph with one vertex per member and a capacitated undirected edge for each tie. In Eq. (18), Q sums the available transfer capacity of the edges crossing the boundary of A during I, irrespective of the network topology. When only part of the network loses grid access, let b̄ denote the hour-specific upper bound on purchased power (zero for disconnected members); replace N in Eqs. (20) and (21) by

$$
N_{AIs}' = N_{AIs} - \sum_{i \in A,t \in I}\bar{b}_{ist}\Delta t \tag{23}
$$

Here Δt is one hour. If gas inputs are capped at a constant fraction λ of installed rating through I, multiply the CHP and boiler contributions in Eqs. (20) and (21) by λ. Internal electricity transfers cancel and retained boundary and grid imports remain upper bounds, so the proof of Proposition 2 is unchanged. For varying hourly availability the corresponding hour-wise upper bounds can be summed. Any nonempty family of subsets yields a valid, potentially weaker lower bound; a complete minimax check of every candidate date is still required. Equal member budgets are fixed at 2/3 kWh in the scale study, so the pooled allowance grows as 2n/3 kWh.

### 4.4. Energy-balance-guided C&CG

Let e = ε/n denote the common allowance. For fixed capacity vector K, let M_d(K) be the value of the exact minimax dispatch problem on date d, with value +∞ if hard recourse is empty. The capacity projection of the service constraints is the set of all K for which M_d(K) ≤ e for every candidate. A restricted investment master under either Benders or C&CG is a relaxation of this projection. The following construction gives a family of valid inequalities directly from the physical model.

For any selected subset A and scenario s, write the electricity-only and coupled interval deficits as affine expressions a_j − b_jᵀK, indexed by interval and deficit type j, including the zero expression. Their maximum L_As(K) is convex and piecewise affine. Conditional CVaR admits the risk-envelope representation max over θ of Σ_s θ_s L_As(K), where 0 ≤ θ_s ≤ w_s/(1−α) and Σ_s θ_s = 1. This follows by assigning the tail probability mass to the largest losses, including a fractional mass at a tied quantile \[37,38\]. For any fixed choice of one interval expression per scenario and a feasible θ, the following inequality is a necessary service condition:

$$
\sum_s \theta_s (a_{js} - b_{js}^{\top}K) \leq |A|e. \tag{24}
$$

The inequality is global: each affine expression is bounded by the maximum over intervals, and each admissible tail weight vector yields a value no larger than CVaR. Proposition 2 places the resulting bound below \|A\|M_d(K). Selecting maximizing intervals and optimal tail weights at an incumbent K̄ makes Eq. (24) attain the analytical bound. The selected facet gives an explicit separating inequality whenever that bound exceeds the allowance.

In the primal implementation, a certified failing date contributes its complete scenario-specific columns and constraints \[32\]. The block captures the dispatch structure represented by multiple capacity-space inequalities. The analytical oracle provides a fast test for identifying a violated block, while the exact separator handles cases in which flow and intertemporal restrictions tighten the recourse. Supplement S1 describes the corresponding dual-cut implementation and diagnostic comparisons.

Each exact or analytical cut in the dual formulation preserves feasible capacities. The primal block formulation adds a candidate at most once: its dispatch constraints prevent another violation of the same block at a feasible master solution. With exact master optimization, checking every unenforced date gives finite-set feasibility, and a feasible incumbent attaining the master lower bound supplies the optimality certificate within solver tolerance. Supplement S1 describes the dual implementation. The comparative experiments in Section 6 examine how period ordering and constraint strength affect the number of blocks and exact checks.

**Algorithm 1. Energy-balance-guided C&CG (finite candidate set)**

Input: anchor block and objective; candidate set; service allowance; selected subset family and availability profiles; feasibility tolerance; fixed exact-separation order. Output: optimal finite-set capacity and objective, or infeasibility.

1. Initialize the active set to empty; precompute the interval net-demand statistics for every candidate and subset.
2. Solve the restricted capacity master. If it is infeasible, report infeasibility. Evaluate the analytical bound at the capacity solution on all unenforced candidates.
3. If an analytical violation exceeds tolerance, insert the candidate with the largest positive excess and return to step 2.
4. Otherwise solve the exact separators in the specified order. If any recourse is infeasible or exceeds its budget, insert that candidate and return to step 2.
5. If every unenforced candidate passes exact verification, return the incumbent and the restricted-master objective. An independent audit can repeat the exact checks for replication; it is not part of the reported separator counts.

For $m$ retained nonempty subsets, $T$ time slots and $S$ outage scenarios, direct interval enumeration uses at most $O(mST^2)$ interval expressions per candidate; prefix sums make energy summation within an interval constant-time once its coefficients are formed. In the daily model, all intervals with the same duration and subset share the capacity coefficients. Retaining only the largest constant for each duration reduces the capacity-dependent bound evaluation to $O(mST)$ affine deficit evaluations plus tail-weight sorting. This preprocessing is separate from master reconstruction and exact LP solution. In the feeder formulation, varying fuel availability can change interval coefficients, so direct evaluation may retain the quadratic time dependence. Using all subsets would be exponential in network size; the feeder uses the whole network, zones and outage-induced connected components instead. Any such family is valid by Proposition 2. With $D_c$ finite candidates, no more than $D_c$ blocks can be inserted and there are at most $D_c+1$ master solves; the number of exact checks can still grow with candidate order. The proof establishes finite termination, not a polynomial bound on the work of solving all masters. The numerical comparison reports block counts and exact calls separately for this reason.

### 4.5. Event-block transfer across temporal resolutions

The three-hour feeder model provides both a candidate-discovery stage and a lower bound for hourly investment. Consider the linear feeder model in Section 5.4, with outage and fuel availability constant within each group of three hours and time-constant operating-cost coefficients within each group. Write $\bar f_j=(f_{3j}+f_{3j+1}+f_{3j+2})/3$ for the mean CHP input in group $j$. For any feasible hourly trajectory, average the power and squared-voltage variables within each group and retain storage states at the group boundaries. Averaging preserves the linear balances, ratings and voltage inequalities. Summing the original hourly storage equations gives the three-hour storage balance, and summing the unserved energy preserves the event budgets. For an hourly CHP ramp bound $R$, the triangle inequality gives $\left|\bar f_{j+1}-\bar f_j\right|\leq(1/3)\sum_{r=0}^{2}|f_{3j+3+r}-f_{3j+r}|\leq3R$. The investment capacities and annualized linear operating objective are also preserved under the stated assumptions.

**Proposition 3 (resolution transfer).** Denote the optimal objective of the same finite-event feeder problem at three-hour and one-hour resolution by $J_3^\star$ and $J_1^\star$, respectively. Under the aggregation conditions above, $J_3^\star\leq J_1^\star$. If a restricted hourly master is initialized with the event indices selected by the three-hour solution, and a master-optimal capacity vector admits feasible hourly recourse on the complete candidate set, that vector is optimal for the full hourly problem within solver tolerance.

Proof. The averaging construction maps every hourly feasible plan to a coarse feasible plan with the same objective, giving the first inequality. The restricted hourly master omits only recourse constraints, so its optimum bounds the full hourly optimum from below. Complete hourly recourse feasibility makes the restricted-master solution feasible for the full problem, giving the matching upper bound. An infeasible event can be appended as a full hourly block and the master reoptimized. Each event is appended at most once; the finite-candidate termination argument in Section 4.4 therefore applies. ∎

The implementation transfers only event indices. All investment variables and the normal-operation block are reoptimized at hourly resolution, and every candidate is checked using its original hourly profiles. A coarse certificate is not a certificate of hourly dispatch feasibility. The averaging argument depends on slot-aligned availability, the linear network model and time-constant cost coefficients; nonlinear AC constraints or intra-slot switching require a different aggregation analysis.

## 5. Case study design

### 5.1. Public profiles, synthetic loads, and outages

Hourly electricity demand, solar generation, and onshore wind generation come from the 2020-10-06 release of Open Power System Data (OPSD) \[40,41\]. Members 1 through 3 receive profiles for the Germany--Luxembourg bidding zone, Spain, and France. Nine factors scale the 1 October 2019 profiles to mean electricity demands of 6, 7, and 8 kW, solar peaks of 9, 7, and 5 kW, and wind peaks of 2, 2.5, and 3 kW. The same factors apply throughout. Fig. 4a shows demand and renewable availability on the anchor day. The observations supply the temporal patterns. Demand levels, tie-line ratings, and heat demand are specified for the synthetic network.

$$
H_{it}^{0} = 4.8 + 0.6(i - 1) + 1.6e^{- ((t - 7)/3)^{2}} + 1.2e^{- ((t - 20)/3)^{2}} \tag{25}
$$

Here i begins at one and t takes UTC hours 0–23. The baseline heat profile repeats daily. The scenario assumptions are listed in Table 2: the demand multiplier applies to electricity and heat; demand and renewable multipliers apply throughout the day, whereas the grid and tie failures occur only during the listed hours. The scenario probabilities are prescribed.

**Table 2. Joint scenarios and unconditional probabilities**

| **Scenario** | **Probability** | **Hours, UTC** | **PV/wind** | **Load** | **Links** |
|:-----------------|----------:|:-------------|---------:|---------:|:-----------|
| Normal | 0.940 | None | 1.00 | 1.00 | Available |
| Short | 0.030 | 18--19 | 0.85 | 1.00 | Available |
| Intermediate | 0.020 | 17--20 | 0.55 | 1.05 | Available |
| Compound | 0.006 | 16--21 | 0.25 | 1.10 | Available |
| Compound with isolation | 0.004 | 16--21 | 0.25 | 1.10 | Down |

The hour endpoints are inclusive. Conditional weights for the four outage scenarios are 1/2, 1/3, 1/10, and 1/15.

Each member can install up to 45 kW of CHP fuel input, 25 kW of boiler fuel input, 12 kW of heat-pump electrical input and 40 kWh of each storage type. The daily benchmark uses capacity cost coefficients of 1.80, 0.35 and 0.60 CU/kW and 1.00 and 0.30 CU/kWh, respectively. Grid energy costs 0.75 CU/kWh at 08–16 UTC, 1.00 at 17–21 UTC and 0.45 otherwise. Supplement S2 records the original economic assumptions. CU is a numerical benchmark, whereas the feeder investment is valued in USD.

### 5.2. Time windows, comparisons, and solution

The historical window, 1 November 2018 to 31 October 2019, contains 359 complete UTC days including the anchor. The subsequent window, 1 November 2019 to 31 August 2020, contains 302. The original completeness filter excludes any day with a negative or missing hourly observation in the nine fields (six historical and three subsequent days). An additional deterministic isolated-spike screen is applied independently to all three load series: a reading must exceed twice both its immediately preceding and following contiguous hourly observations. One reading is flagged, in the subsequent window, and replaced by the mean of its two neighbors for the main replay. All dates are retained; the original data and original-data results remain archived. No historical planning observation is modified, so the investment training objectives and candidate dates are unchanged.

D denotes the anchor-only design; P adds the October peak; E and H impose electrical and coupled analytical bounds; F and Y use October or annual screening plus exact separation. Peak2 and Net2 add two dates by peak or stressed net-demand ranking. G enforces 80% gas availability in the full checks. Supplement S10 lists all design constraints.

At fixed capacity, we independently minimize pooled and worst-member risk for each date. Both optimizations use the same four outage scenarios, physical constraints, and information. Configured reserve is available for dispatch. A separate five-scenario replay minimizes expected operating cost, removes the risk and reserve requirements, and sets the expected emissions limit at 1,000/3 kg per member. Its pooled risk is denoted by R. The main feasibility measures in Table 4 are minimum pooled risk A and minimum worst-member risk M. Budget tests use a tolerance of 10⁻⁶ kWh.

The sparse linear model reproduces five original CVXPY/CLARABEL objectives within 1.76 × 10⁻⁵ CU, the reference member-constrained anchor value of 278.34332345 CU and two sets of 30 fixed-capacity risks within 5 × 10⁻⁸ kWh. Clean repeated benchmarks use SciPy 1.18.1/HiGHS, one solver thread and primal/dual feasibility tolerances of 10⁻⁸; service exceedances use 10⁻⁶ kWh tolerance.

The historical 358-candidate benchmark excludes the anchor, which is already included in the restricted master. The 302 subsequent days do not enter the candidate selection or objective. This separation is useful for distinguishing finite historical feasibility from later performance under the same prescribed disturbance model. It is not a comparison between statistically estimated outage frequencies; a failing date represents a candidate daily profile for which the modeled service requirement is impossible under the fixed capacities.

### 5.3. Decomposition benchmarks

The primary controls share identical anchor objective, service constraints, capacity bounds and candidate sets. Sequential C&CG inserts the first violating full recourse block in chronological order. Ranked C&CG applies the same separator in descending prespecified aggregate stressed net demand (0.66L − 0.25R over hours 16--21). Energy-balance-guided C&CG inserts the maximally violated bound-certified date before exact separation; when no bound violates, it uses chronological exact separation. All three execute a complete exact terminating pass and undergo a separate independent final minimax audit. The direct and batched dual-cut experiments are reported in Supplement S1.

Matched cases use 24 prespecified candidates (one actual day closest to the standardized monthly feature centroid and one day of highest stressed net demand per month; the anchor is excluded) for the three-member complete network and five-member radial topology. The latter uses a 4 kW tie rating and deterministic replicated regional shapes with modest sinusoidal perturbations. The full reference test includes 358 non-anchor days. Each method is repeated three times in fresh serial processes with one solver thread, alternating order across repetitions. Wall time includes master construction and solution, screening and exact separation; the separate audit is excluded and logged independently. Reported times are medians and ranges.

### 5.4. Voltage-constrained feeder and consecutive-event investment

The second tier uses the published IEEE 123-node feeder topology \[42,43\] and phase-specific spot-load ratings reproduced by Mostafa \[44\]. Contracting regulator aliases and removing three no-load open-tie terminal stubs gives 123 buses and 122 branches. The 85 loaded buses represent 3,490 kW of rated load. Normalized regional OPSD observations scale the published bus loads and renewable shapes; heat demand and local renewable installation are constructed profiles. Eight hubs are selected using rated-load-weighted farthest-site placement, allocating each bus to its closest hub.

Each hub contains the five capacity options in Section 3 and local heat balance; each bus has electrical and reactive balance and critical/ordinary curtailment. Active sends in either direction incur nonnegative linear loss fractions ℓ = 0.008 times the line length in kft (0.0127 for the transformer). Branch ratings are assumed to be 1,500 kVA per listed phase and 150 kVA for the transformer. A conservative linear apparent-flow envelope \|Q\| + P⁺ + P⁻ ≤ rating imposes simultaneous P/Q capacity. CHP fuel ramps are bounded by 50% of rating per hour.

For an energized branch i--j with signed active send P = P⁺ − P⁻ and signed reactive flow Q, a balanced-equivalent linear voltage equation is imposed: v_i − v_j = 2(r_ij P + x_ij Q), where v is squared per-unit voltage and 0.95² ≤ v ≤ 1.05² \[45\]. Equivalent impedances use the published impedance matrices \[46\], averaging self-minus-mutual terms for multiphase codes and scaling by line length and phase count (4.16 kV base); transformer parameters are 1.27% resistance and 2.72% reactance on its own rating. Closed switches have zero modeled impedance. Reactive demand follows each spot-load Q/P ratio; the substation and CHP hubs provide reactive support bounded at 0.60 kvar per kW available grid power and 0.50 kvar per kW available CHP electrical nameplate. One voltage reference is fixed in each energized component, at the substation or a designated island hub. Existing capacitor banks at buses 83, 88, 90 and 92 provide relaxed controllable compensation of 600, 50, 50 and 50 kvar. The four documented regulator locations are represented by continuous squared-voltage offsets in ±0.20, approximating a ±10% tap range; detailed phase coupling, discrete taps, commitment and protection are outside the balanced approximation.

Each event spans 72 contiguous hours with the linked storage states of Section 3.2. The three constructed stress types impose 30, 48 and 36 h joint grid-and-tie interruptions, with corresponding fuel availability fractions of 0.85, 0.70 and 0.60, demand multipliers of 1.10, 1.20 and 1.15, and renewable multipliers of 0.35, 0.20 and 0.25 during interruption. The interrupted link is a prescribed inter-zone boundary. The constructed event set has no estimated occurrence probabilities, so service is specified by a deterministic critical-energy allowance of 0.72 h times rated zone demand for each zone and event. Heat balance is enforced in every zone.

The candidate pool contains 1,000 historical contiguous-window/type pairs. A reproducible, equally spaced set of 100 indices is selected for joint investment. In this experiment, three consecutive hourly powers are averaged in each three-hour slot to preserve energy, with outage transitions on slot boundaries. Storage balance, throughput costs and critical energy are integrated over the slot; the ramp bound is scaled to three hours. The controlled storage sweep instead uses all 72 hourly steps. The investment objective adds the annual equipment cost to normal operating cost in one median 72-hour block, weighted by 365/3. Event blocks enforce service without probabilistic weights. Both C&CG methods optimize the same 100 events and economic block. Ranked C&CG orders events by precomputed aggregate critical net demand plus heat/COP. The energy-balance-guided method first inserts the largest normalized positive bound violation and uses ranked exact separation when needed; both skip already enforced blocks in the exact separation.

The annual equipment charge combines capital recovery at 6% and fixed O&M. Conversion costs use the EPA CHP 100-kW plant benchmark (2,900 USD/kW electricity output multiplied by 0.35 to obtain an input rating) \[47\]. NREL ATB 2024b provides the 2-hour battery pack cost of 215 USD/kWh and inverter cost of 97.5 USD/kW, with inverter-to-storage ratio 1.67 \[48\]. Installed battery cost adds an assumed 110 USD/kWh balance-of-system component; boiler, heat pump and thermal store input costs are assumed to be 110, 400 USD/kW and 45 USD/kWh. Electricity and gas use EIA 2024 commercial averages of 0.1275 USD/kWh and 10.07 USD per thousand cubic feet (assumed 1,036 Btu/cf) \[49,50\].

Battery cycling wear is represented by a throughput penalty of 215/(2 × 0.8 × 4,000) = 0.03359 USD/kWh \[51\]. Thermal throughput costs 0.003 USD/kWh, and the critical and ordinary energy shortfall penalties are 10 and 0.5 USD/kWh. The CHP, boiler, heat pump, battery and thermal store lifetimes are 20, 20, 15, 12 and 20 years; fixed O&M fractions are 2.5%, 1.5%, 2%, 1.5% and 1%, respectively.

The feeder screening test applies to the whole feeder, each zone and each connected component left by a branch failure. For a group G, its service allowance is the sum of the budgets of the zones it intersects; fuel availability scales CHP and boiler contributions by hour. Summing nodal electric balances cancels internal flows except for nonnegative losses. Dropping these losses, voltage and ramp constraints gives an upper bound on deliverable electricity from grid imports, boundary sends, local conversion and storage. Dividing heat balance by COP gives the coupled deficit, and a thermal-only balance tests mandatory heating. The largest positive electrical or coupled interval deficit must lie below the group's service allowance, and the thermal-only deficit must vanish. These are necessary conditions for exact voltage-constrained recourse. The capture rate depends on the installed portfolio. Each certified violation can be removed by introducing its full recourse block; the finite-set termination argument is the same as in Section 4.4. The four portfolios are assessed by exact three-hour dispatch on the sampled events.

The hourly investment refinement uses the two previously selected event identifiers to initialize the normal-operation block and event recourse blocks at one-hour resolution. Capacity decisions are reoptimized under the same economic coefficients, service budgets and 72-hour event definitions. The member-level and pooled-only problems are refined separately. HiGHS interior-point optimization solves the restricted masters, and a complete 100-event exact feasibility audit tests the original hourly profiles without crossover, checking the primal row and bound residuals. A member-feasible dispatch also satisfies the pooled budget by summation; if the member test fails for the pooled investment, a separate pooled LP and normalized minimax zone-risk LP are solved. Exact-call counts in Table 6 refer to the three-hour algorithm comparison, not the subsequent hourly audit.

### 5.5. Evaluation protocol and matched service investment

We report the minimum pooled risk (A), minimum worst-member risk (M), the number of days with each metric above its own allowance, and the number of pooled-pass/member-fail days. The latter is defined using the two separately optimized quantities; it does not depend on the choice of dispatch among multiple pooled optima. Maximum member risk measures severity, whereas the count measures the incidence of violating daily profiles in the retrospective set. The objective and the installed capacities give the economic and physical consequences of changing service or selecting another recourse block.

The feeder experiments use the same 100 candidate indices, normal-operation cost block and capacity bounds for the ranked and energy-balance-guided methods. A second matched investment comparison replaces the eight zone constraints, each allowing 0.72 h times rated zone load, with their sum as a single feeder-wide ENS budget. All other constraints and costs are preserved. The pooled-only problem is solved by ranked C&CG with a complete exact feasibility pass. The installed pooled and member-level portfolios are then audited on all 100 events by minimizing the maximum ratio of zone ENS to its own budget within the exact three-hour dispatch model. A ratio above one certifies that no common dispatch can meet every zone budget. The comparison isolates the effect of local requirements under the same topology and uncertainty set, independently of screening order. For both designs we keep the 100-event investment set fixed; these are in-sample service certificates rather than a separate probabilistic test.

The 1,000-event audit uses the earlier active-power pilot portfolio and a different physical model, and is reported as a separate diagnostic. The voltage-constrained audit of four fixed portfolios instead uses the 100-event sample and the three-hour discretization. Capture rate is the number of analytically rejected infeasible events divided by the number identified by exact dispatch, and is undefined for an entirely feasible portfolio. The controlled storage sweep is hourly and holds the non-storage rating prescription fixed while changing the battery rating and intermediate SOC constraints. These distinct experiments measure algorithmic screening, service allocation, chronology and investment sensitivity without conflating their denominators.

### 5.6. Controlled comparison of service allocations

Four planning policies have the same total critical energy allowance: P, one pooled limit; E, equal member budgets; L, budgets proportional to reference critical demand; and G, the graded allocation in Eq. (6c). For the three-member daily network, the reference critical power is 60% of the maximum observed load of each member in the training window. For the feeder it is 60% of the published zone spot-load rating, consistent with the critical-load fraction. The assigned relative allowance multipliers are 0.50, 0.75 and 1.00 in high, intermediate and standard-priority areas, respectively, repeating in the original hub-placement order in the eight-zone feeder. This is a prescribed hypothetical priority assignment, not facility-specific reliability data. No grades are chosen according to observed budget violations.

The daily planning problems use the original benchmark objective, anchor-day constraints and 358 non-anchor candidates. Each policy is optimized and independently checked on all 359 training dates including the anchor. All four portfolios are replayed on the quality-controlled 302 later dates with the same common G allowances and pooled criterion. When the exact common minimax ratio is no larger than one, pooled feasibility follows from Eq. (5); otherwise a separate pooled optimization determines whether the shortfall is masked. The risk of each zone in the same minimax dispatch is recorded in absolute energy units; the distribution of individual risks can vary among dispatches attaining the same minimax value. The ranked and energy-balance guided methods also solve the same daily G problem with the same prespecified rank used in exact separation.

The feeder comparison reuses the certified hourly pooled (P) and load-proportional (L) designs of Section 6.7. E and G use the same hourly model, economic block, capacity limits and 100-event pool. Both begin with the same two event identities used previously; additional blocks are inserted if a native budget check fails. Each design is certified against its own service requirements and reevaluated over all 100 events with the common G allowances. This comparison isolates service allocation rather than cold-start algorithm speed.

Sensitivity experiments change one factor at a time. Relative allowance multipliers for the three members are set to (0.25, 0.625, 1), (0.50, 0.75, 1) and (0.75, 0.875, 1), keeping the total allowance fixed. The conditional mass of both compound six-hour states is also halved or doubled, with the total outage probability held at 6% and the two shorter states retaining their relative proportions. Each perturbed model is reoptimized on all 358 candidates and compared with the fixed reference G investment on the same 302 quality-controlled test dates.

## 6. Results and analysis

### 6.1. Risk calibration and the distribution of service

With 6% outage probability, the unconditional confidence level corresponding to the conditional 90% tail is 99.4%. At the anchor, no risk constraint, uncalibrated all-scenario 90% CVaR and conditional mean each give an objective of 278.0545 CU and conditional pooled risk of 5.3013 kWh. The outage-conditioned member budget reduces pooled risk to 2 kWh with an additional 0.2888 CU, and the calibrated unconditional constraint gives the same solution value. At 2% outage probability, the uncalibrated 90% formulation admits 29.6184 kWh on the conditional scale (Fig. 4). Critical loss is zero in the intact scenario at all seven tested probability-weight solutions.

Even with the correct probability calibration, the pooled service constraint permits unequal protection. A pooled allowance of 2 kWh admits an optimal allocation with a worst-member risk of 0.9501 kWh, above the equal share of 2/3 kWh. Individual budgets change the objective from 278.3248 to 278.3433 CU. The small change in capacity cost can therefore matter for where service is delivered. The common-dispatch minimax test determines whether all individual budgets can be met, independently of which pooled-optimal dispatch is selected.

These two effects are logically separate. Converting the confidence level changes which scenario probability mass contributes to the risk functional; imposing local budgets changes the admissible allocation of loss within those scenarios. Under the pooled metric, two units of lost energy can be distributed unevenly across the three members without violating the sum limit. The member-level constraint prevents that trade-off but allows ordinary load, imports and local equipment to be scheduled jointly. The relevant test is therefore whether any schedule satisfies all budgets together, not whether a chosen pooled-optimal schedule happens to satisfy them. A feasible pooled solution is a useful lower-cost benchmark, not a substitute for the local allocation test.

![Figure 4](v9_assets/Figure_04.png)

Fig. 4. Anchor-day electrical profiles (a) and pooled risk under the three risk standards (b); gray shading marks the six-hour compound outage.

The daily counts in Fig. 5 give a second perspective on the distinction. The blue segment comprises days with a violated pooled limit and necessarily a violated member limit; the orange segment identifies the additional local failures. The maximum M plotted against benchmark objective is a separate severity metric. The figure uses the same retrospectively evaluated portfolios as Tables 3 and 4.

![Figure 5](v11_assets/Figure_05.png)

Fig. 5. Service frequency and severity over the quality-controlled 302-day retrospective window. (a) Pooled-budget and additional member-budget violations; (b) largest observed worst-member risk versus anchor objective. The horizontal line denotes the 2/3 kWh member budget.

### 6.2. Physical localization by interval energy balance

The energy-balance bound identifies 101 of design F's 102 infeasible days (Fig. 6). The remaining day, 18 December 2019, gives a relaxed value of 0.6423 kWh and an exact value of 0.9100 kWh. The lower bound allows favorable starting energy and boundary supply simultaneously; enforcing a consistent trajectory and network dispatch reveals the additional shortage. The bound identifies clear physical deficits first, and exact dispatch resolves the remaining dates.

The discrepancy on 18 December is instructive. The bound is formed by maximizing over intervals separately within each scenario, granting the largest admissible initial store contribution and boundary import for those intervals. This relaxation does not represent a particular sequence of charging, CHP operation and exchange choices. The exact recourse LP must choose one sequence for the entire day, including the energy used before and after the interruption. In the neighborhood of the service frontier, optimistic boundary and storage bounds can leave a positive gap between analytical and exact risk. Hence the screening statistic has a one-sided interpretation: large deficits can be acted upon directly, whereas borderline capacities require a trajectory-level check. The scatter in Fig. 6(a) illustrates both properties without attributing a false-rejection rate to a necessary inequality.

![Figure 6](v11_assets/Figure_06.png)

Fig. 6. Analytical lower bound versus exact risk for design F (a); monthly member-infeasible days over November 2019--August 2020 (b).

### 6.3. Service at the same number of planning dates

Extending anchor-only design D to October design F raises the anchor objective by 1.42%. After quality control, subsequent violations fall from 157 to 102, concentrated in the winter months. The year-based design Y passes every later date. The system-peak and net-demand controls (Peak2 and Net2), each using two additional dates, have 13 and 10 subsequent failures and 16 and five historical failures, respectively. Winter conditions combine heat demand, local generation scarcity and tie unavailability, features that an aggregate peak cannot distinguish by itself.

Table 3. Anchor-day objective and total installed capacities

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

CHP, GB, and HP are input ratings (kW). Battery and heat storage ratings are in kWh.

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

With the same two added planning dates, Net2 and Y isolate date selection. On the quality-controlled 302 dates, both pass the pooled budget. Net2 fails simultaneous member service on ten dates; Y passes all ten and every other date at an anchor increment of 1.6283 CU (0.54%). Maximum exact member risk falls from 1.3163 to 0.2028 kWh. The selected periods therefore influence both how often geographically concentrated deficits occur and their observed severity under the same service standard.

The two-date comparison controls the number of retained blocks. Net2 uses stressed aggregate net demand, explaining its improvement over peak selection, but it does not reflect local heat demand or a deficit exposed only by tie loss. A date with moderate aggregate net demand may determine capacity at a deficient site. The October-based design provides little information about winter combinations of demand and renewable availability; the annual search expands this physical coverage at the same block count. The original unfiltered series contained one isolated July spike; the quality-controlled analysis separates that observation from genuine winter scarcity (Section 6.5).

### 6.4. Location of capacity and member shortfalls

The service shortfall concentrates in the disconnected member. All ten Net2 pooled-feasible/member-infeasible days have their active interval bound at member 2 during the compound tie-loss event. On 22 January 2020, its net critical demand during hours 16--21 is 33.171 kWh. The local CHP and battery can supply no more than 30.318 and 0.896 kWh respectively, even in the favorable interval relaxation. The resulting 1.957 kWh physical deficit contributes 1.304 kWh after scenario-tail weighting, close to the exact 1.316 kWh member risk. Design Y's risk is 0.106 kWh on the same date (Fig. 7). This explains why reserve electricity elsewhere cannot repair the loss when boundary imports are unavailable.

The location of a capacity addition confirms the role of the interrupted tie. Adding 1.053 kW of CHP fuel input at member 2 removes all ten Net2 failures in the quality-controlled replay, whereas adding the same capacity at member 1 or 3 leaves all ten. The anchor objectives for the three locations are 300.6120, 300.6243 and 300.6787 CU. The maximum member risk is 0.1826 kWh for the addition at member 2 and 1.3163 kWh at either other location. A location-specific constraint changes which equipment is valuable even at identical added capacity.

With an open tie, capacity outside the isolated component cannot serve its deficit. Figure 7(b) identifies the shortage within member 2, and Fig. 8(a) tests the same investment at alternative sites. In the cleaned profiles the intervention at the deficient member improves both incidence and severity. The original unfiltered July spike involved a different member; its separate replay is documented in the supplement.

![Figure 7](v9_assets/Figure_07.png)

Fig. 7. Ten pooled-feasible/member-infeasible dates for Net2 and matched Y risks (a); cumulative critical net demand and local supply upper bound for member 2 on 22 January 2020 (b).

![Figure 8](v11_assets/Figure_08.png)

Fig. 8. Equal CHP increments at alternative sites (a); member-infeasible days at rated gas availability and with 20% fuel derating (b).

### 6.5. Quality-controlled load replay and fuel continuity

The isolated-spike screen identifies a single French load observation, 158,000 MW on 7 July 2020 at 17:00 UTC. Its adjacent observations are 49,768 and 46,325 MW. The original archive reports a comparison against the final RTE series \[52\] (49,353 and 49,063 MW at 17:00 and 17:30 UTC); the neighbor mean used in the new replay is 48,046.5 MW. In the input model this replaces 26.836 kW by 8.161 kW for member 3 at that hour. The original reading and the RTE-based alternative are retained as sensitivity checks. This quality rule is applied equally to all load profiles, and does not use any investment or service outcome.

Recomputing all 302 later dates for each of nine original portfolios and four service policies removes the exceptional Y failure; Table 4 shows the corrected results. The unfiltered case remains useful as an additional unusually high demand stress, but is reported separately from the quality-controlled retrospective performance. Neither the historical candidate set nor the feeder profiles (which originate entirely within the historical window) is affected.

Fuel availability changes the physical service frontier much more substantially. A 20% fuel-input derating under outage conditions increases Y's failing-date count from zero to 128 (Fig. 8b); the gas-constrained design G passes all 302 under the same derating. Planning for that derating raises total CHP input from 52.153 to 65.119 kW and the anchor objective by 7.72%. A reduction in fuel limits the CHP electrical output and recovered heat simultaneously; additional electric capacity elsewhere cannot replace heat in an affected hub. Dependable fuel supply, local conversion capacity and available stored energy must therefore be assessed jointly when setting critical-service standards \[53\]. Supplement S15 preserves the data-quality flag, original reading, complete corrected replays and site/fuel intervention results.

### 6.6. Effect of screening on recourse-block selection

Table 5 compares the three matched C&CG methods. The analytical test orders candidate periods by their physical deficit at the current design, rather than relying solely on a fixed historical ranking or chronological order.

Table 5. Matched C&CG results, three serial repetitions per case.

| **Members / dates** | **Method** | **Exact calls** | **Blocks** | **Objective (CU)** | **Median seconds (range)** |
|:---------|:------------------|--------:|------:|----------:|---------------:|
| 3 / 24 | Sequential C&CG | 42 | 5 | 299.0962 | 2.20 (2.17--2.26) |
| 3 / 24 | Ranked C&CG | 30 | 2 | 299.0962 | 0.91 (0.89--0.95) |
| 3 / 24 | Energy-balance + blocks | 24 | 2 | 299.0962 | 0.83 (0.81--0.83) |
| 5 / 24 | Sequential C&CG | 36 | 4 | 476.0182 | 4.46 (4.44--4.58) |
| 5 / 24 | Ranked C&CG | 25 | 1 | 476.0182 | 1.42 (1.40--1.42) |
| 5 / 24 | Energy-balance + blocks | 24 | 1 | 476.0182 | 1.45 (1.39--1.52) |
| 3 / 358 | Sequential C&CG | 1222 | 27 | 300.4590 | 88.78 (88.15--93.82) |
| 3 / 358 | Ranked C&CG | 391 | 5 | 300.4590 | 7.04 (6.91--8.60) |
| 3 / 358 | Energy-balance + blocks | 358 | 2 | 300.4590 | 5.70 (5.53--5.93) |

Exact calls exclude the independent final audit. Each run attains maximum audited M = 2/3 kWh to the stated tolerance. All final costs agree within 10⁻⁵ CU.

![Figure 9](v9_assets/Figure_09.png)

Fig. 9. Exact separation, master block counts and controlled timings. (a) The 358-date restricted-master trajectory. (b--c) Matched 24-date and 358-date call counts. (d) Three serial repetitions of the 358-date controls (median and full range).

For the full set of 358 dates, sequential C&CG adds 27 blocks and invokes 1,222 exact separators. The analytical test selects 24 and 15 January and reaches the same objective, 300.4590 CU, with two blocks and 358 exact checks. Pre-ranked C&CG requires five blocks and 391 checks. The adaptive bound is especially useful when the fixed candidate order does not match the scarcity at the current capacity vector.

Median wall time over the three 358-date runs falls from 7.04 s (6.91–8.60 s) under ranked C&CG to 5.70 s (5.53–5.93 s) with analytical screening. The exact-check reductions relative to ranking are 20% for the three-member 24-date case, 4% for the five-member case and 8.4% for the 358-date case. The five-member median is slightly higher with screening (1.45 versus 1.42 s). The time saved depends on the number of avoided dispatch checks and the work of screening and reconstructing the master (Fig. 9).

The restricted-master objective in Fig. 9(a) is nondecreasing because every inserted block restricts the feasible set. Chronological separation encounters many violated dates before discovering the final binding conditions. Ranking brings some forward, while screening at the current capacity directly selects 24 and 15 January. The remaining exact checks certify the resulting incumbent. In the five-member case, fixed ranking already finds the binding block; screening primarily saves separator calls, not master size.

### 6.7. Capacity investment and storage in the voltage-constrained feeder

With 100 constructed events, both methods attain an annual objective of USD 2,829,037. Each selects two event blocks; ranked C&CG requires 103 exact separations and the analytical test requires 98. Here the methods locate the same binding event blocks. The normal-operation block determines operating cost, subject to the capacity requirements of the extreme events.

Table 6. Matched 123-node voltage-constrained investment.

| **Method** | **Exact calls** | **Blocks** | **Variables** | **Rows** | **Annual USD** |
|:---------------|:--------|-------:|-----------:|-----------:|--------------:|
| Ranked     | 103             |          2 |        77,944 |   63,312 |   2,829,036.84 |
| Energy-balance-guided | 98              |          2 |        77,944 |   63,312 |   2,829,036.84 |

The 100 constructed 72-hour events use 24 three-hour slots and the same hard service budgets. All unenforced events satisfy the exact dispatch checks at termination. Annual operating cost is the weighted normal-block proxy.

At the base cost coefficients, the optimum installs 10,093.7 kW of CHP fuel input and zero boiler, heat-pump, battery and thermal-storage capacity. CHP simultaneously produces power and recovered heat, displacing separate electrically driven heating and some of the need for energy storage. The relative equipment costs determine the selected mix.

Reducing the annualized battery capacity charge by half, with throughput wear and other costs unchanged, results in 1,365.8 kWh of battery capacity and 9,622.9 kW of CHP input. The annual objective under the modified coefficient is USD 2,812,698.96. Independent dispatch checks pass all 100 events, and the two retained binding blocks provide the investment lower bound. Storage replaces 470.8 kW of CHP input at the lower battery charge.

The effect of storage chronology is examined separately in the hourly model. Each controlled portfolio retains 85% of the pilot CHP rating, 0.4 kW/kW of boiler input and 0.5 kWh/kW of heat storage; battery capacity varies over 0, 1, 2 and 4 kWh per kW rated demand. Under the 36-hour joint interruption, critical energy not served (MWh) changes from 15.10 to 15.10, 14.17 to 12.62, 13.24 to 10.13 and 11.38 to 5.18, respectively, when intermediate midnight checkpoints are removed. A larger battery can carry more energy across midnight; the difference is zero without a battery and grows with installed energy. Both dispatch variants retain the voltage limits and regulator and capacitor controls.

![Figure 10](v9_assets/Figure_10.png)

Fig. 10. Feeder-derived event-constrained planning. (a) 123-bus topology and eight energy hubs; (b) matched investment convergence; (c) exact separation and selected blocks; (d) voltage distribution in exact feasible audits; (e) critical ENS across prescribed storage levels in the 36-hour joint interruption; (f) missed infeasibility across fixed portfolios.

In the earlier 1,000-event active-power audit of the pilot portfolio, exact dispatch identifies 41 failures. The whole-feeder bound detects 15 and the zone/connected-component extension with heat balance detects 36; missed failures decrease from 26 to five. In the voltage-constrained 100-event study, the four portfolios have distinct capture rates (Supplement S12). The joint optimum passes every exact check.

The active-power pilot's enhanced bound detects 36 of 41 infeasible events (87.8%), while the three fixed voltage-constrained portfolios with failures have capture fractions 2/4, 7/18 and 3/16 (50.0%, 38.9% and 18.8%). They refer to different dispatch models and installed capacities. The lower capture in some voltage-constrained designs is consistent with an analytical relaxation that omits electrical delivery restrictions; a capacity vector that satisfies aggregate energy balance may still be unable to deliver it. These fractions are conditional on the particular fixed portfolios, while the validity of a rejection follows from the necessary conditions. A feasible optimized portfolio has no failures to capture.

Figure 11 isolates the chronology mechanism using the recorded hourly SOC and critical ENS. The midnight checkpoints require both stores to be at half charge during the event even if drawing down the store would support critical load. Linking states permits energy to be used at the hour of scarcity and restores the initial charge at the end of the same 72-hour window. The energy capacity determines how restrictive the checkpoint is. In the controlled 36-hour joint event, relaxing it gives a 23.5% reduction at 2 kWh/kW and a reduction of 54.5% at 4 kWh/kW. These are paired replays of prescribed portfolios, not optimized annual storage ratings or differences averaged over the candidate pool.

![Figure 11](v9_assets/Figure_11.png)

Fig. 11. Hourly storage carryover for the controlled 36-hour joint interruption (hours 24–59). (a,b) Recorded aggregate battery SOC with intermediate midnight equality constraints or linked states; shading indicates interruption. (c) Critical ENS over four installed battery ratings; (d) paired relative reduction. The non-battery capacity specification and dispatch objective remain identical.

**Matched pooled and member-level investment at two resolutions.** At three-hour resolution the pooled-only optimum costs USD 2,828,916.75 per year and the member-level optimum USD 2,829,036.84, a difference of USD 120.09 (0.0042%). Exact minimax dispatch identifies one member-infeasible event under pooled-only investment and none under member-level investment, although both designs satisfy all aggregate budgets. The greatest normalized zone risk under the pooled-only plan is 1.02981 on 9 January 2019 (stress type 3); the member-level maximum is 1.00000. The member constraints increase CHP input rating by only 1.05 kW in total while shifting generation to the constrained zones.

**Hourly capacity refinement.** The three-hour member-level design passes 99 of 100 exact hourly checks. In the remaining event (9 January 2019, stress type 3), zone 8 has no boiler, heat pump or thermal storage. At hour 57 (zero-based), the available fuel fraction of 0.60 enables at most 91.419 kW of recovered CHP heat, below the 91.894 kW required by the constructed heat profile. Four hours have a positive heat deficit, with a maximum of 0.474 kW. The hard heat balance alone proves this physical infeasibility, which persists even if the local ENS budgets are removed. Averaging over three hours conceals the peak (Fig. 12c).

Both hourly investment problems are initialized with the two coarse active event blocks (indices 23 and 19). The hourly member-level restricted master contains 233,752 variables and 189,888 constraint rows. It gives an objective of USD 2,829,102.44, an increase of USD 65.60 (0.00232%) over the three-hour member-level optimum. The new portfolio passes all 100 exact hourly recourse checks without adding another block, so Proposition 3 establishes the full hourly finite-set investment certificate. Zone 8 CHP input increases from 338.590 to 340.347 kW while zones 1 and 2 decrease by 2.46 and 1.12 kW. The total CHP input changes from 10,093.69 to 10,094.26 kW, primarily redistributing capacity to accommodate the intra-slot heat peak. The alternative four asset ratings remain zero at the base cost coefficients.

The hourly pooled-only investment also passes all 100 pooled checks, yielding a certified annual objective of USD 2,829,001.60. However, its design still violates local service on the 9 January event: minimizing the largest normalized zone-level ENS yields 1.00715, above the unit budget. Relative to the pooled-only plan, enforcing all local budgets raises the annual objective by USD 100.84 (0.00356%), and increases CHP input by 96.40 kW in zone 1 and 60.22 kW in zone 5, with reductions elsewhere. Both hourly designs supply the limiting heat requirement in zone 8, making this local-service discrepancy distinct from the thermal infeasibility of the coarse member design. Figure 12 contrasts the spatial allocation, service premium and thermal mechanism. The full numerical comparison and the three-hour risk upper tail are retained in Supplement S13. The coarse active set is sufficient here for fine-resolution investment; its runtime advantage over cold-start hourly C&CG requires a separately controlled benchmark.

![Figure 12](v9_assets/Figure_12.png)

Fig. 12. Matched feeder investment and hourly feasibility refinement. (a) Annual objective premium of member-level over pooled-only service at each time resolution; (b) member-minus-pooled CHP input capacities by zone; (c) hourly and three-hour average heat demand in zone 8 for event 19, with the CHP heat limits of the coarse and hourly member designs (orange markers indicate positive deficits); (d) number of events violating simultaneous member service or physical feasibility under the stated design and replay resolution, out of 100.

### 6.8. Sensitivity of installed capacity and service

**Priority intensity and probability weights.** Keeping the total allowance at 2 kWh and conditional confidence at 0.90, the three member multipliers are set to (0.25, 0.625, 1), (0.50, 0.75, 1) and (0.75, 0.875, 1). The high-priority allowances are 0.171, 0.300 and 0.401 kWh; the corresponding optimized objectives are 300.4249, 300.4209 and 300.4243 CU. Each optimized portfolio passes its own 302-date replay. To vary the scenario distribution while retaining the 6% total outage probability, the conditional probability mass of both six-hour compound states is halved or doubled, redistributing the remaining mass between the two shorter states in their original proportions. Reoptimization changes the objective from 297.1074 to 303.2561 CU (reference 300.4209 CU); both portfolios pass the later dates, with respective maximum optimal allowance ratios of 0.398 and 0.000. The fixed reference G portfolio also passes under all four perturbations, with maximum ratios between 0.0035 and 0.0106. The priority and probability experiments therefore probe how local service requirements change capacity decisions over the tested parameter range, rather than comparing only one priority assignment. Fig. 13(a–c) reports these results; Supplement S15 records the full vectors, investments and date-level audits.

**Conversion and storage substitution.** CHP contributes both electrical energy (0.35 kWh per unit of fuel) and recovered heat (0.45 kWh per unit), whereas battery discharge contributes only electricity; heat-pump substitution requires electric input. Under the adopted fuel price, CHP and annual battery charge, CHP can therefore relieve both constraints in a long interruption. This explains the zero-storage base feeder solution as an economic corner, rather than an imposed absence of storage. In the same 100-event three-hour feeder model, halving the annual battery charge changes installed electrical storage from 0 to 1,365.8 kWh and CHP input from 10,093.7 to 9,622.9 kW. The revised portfolio passes all 100 exact three-hour checks (Fig. 13d). The hourly controlled storage experiment (Fig. 11) then isolates the value of retaining charge across midnight, independently of this price-driven investment substitution. Fuel continuity (Fig. 8b) and storage economics act through different physical restrictions; a robust supply strategy must consider both. Earlier confidence, daily battery-price and representative-day investment sensitivities are retained in the supplement, with their original economic bases and original-data replay conventions identified.

![Figure 13](v11_assets/Figure_13.png)

Fig. 13. Controlled service and capacity sensitivities. (a) High-priority allowance and optimized anchor objective difference under three priority vectors; (b) objective under compound probability mass multipliers; (c) maximum optimal normalized service ratios for the fixed reference and reoptimized portfolios under each perturbed definition; (d) installed battery and CHP input capacity in the same 100-event three-hour feeder at full and half annual battery charge. The first three panels use quality-controlled 302-date replay.

### 6.9. From collective adequacy to priority-based service

In Sections 6.9–6.10, P/E/L/G denote service-budget policies rather than the earlier historical portfolio identifiers. The four policies give similar objective values but different service commitments. Compared with P (298.5067 CU), G costs 300.4209 CU, a 0.641% increase. The largest expenditure is E (300.4590 CU); L costs 300.4279 CU. Neither E nor L is a relaxation of G: tightening the standard of one area while redistributing the fixed allowance to others can change which resource becomes binding. This is evident in Fig. 14(a): an equal absolute allowance gives the small member 1 the most permissive standard per unit of reference critical load, while the graded allocation reverses this ordering.

In the training window, all four portfolios satisfy their native requirements. Under the common graded criterion, P, E, L and G have 7, 4, 3 and 0 masked local failures, respectively. In the quality-controlled subsequent window their corresponding counts are 8, 0, 0 and 0, and all four pass the pooled limit on all 302 dates. The maximum optimal graded allowance ratios are 1.976, 0.676, 0.092 and 0.007, respectively (Fig. 14d). The equal and load-proportional policies remove the same eight failures as the graded policy, but the magnitude of the common-service margin differs considerably. Unlike the loss allocated to any single member in a selected schedule, these optimal minimax ratios are independent of dispatch ties.

The spatial investment response explains this difference. From L to G, member 1 battery energy increases from 0.901 to 1.098 kWh and its CHP input from 12.658 to 12.769 kW. Placing additional electrical storage near the smaller high-priority load reduces reliance on boundary imports during its interruption; allocating a larger per-unit allowance to member 3 changes the competing constraints. The comparison identifies the effect of a specified differentiated service requirement rather than attributing importance to a new kind of equipment. The full date-level risk distributions and the original unfiltered replay are archived in Supplement S15.

For the graded 358-candidate planning problem, the energy-balance variant selects 3 blocks and performs 355 exact separation calls, versus 5 and 376 for ranked C&CG. Both reach 300.4209 CU. These counts exclude enforced blocks in the terminating pass; elapsed times are not compared with the earlier separately repeated timing experiments.

![Figure 14](v11_assets/Figure_14.png)

Fig. 14. Matched service policy comparison in the three-member system. (a) Per-unit-reference-demand allowances, (b) investment objective above the pooled optimum, (c) masked failures under common graded allowances, (d) maximum optimal common graded allowance ratio over the quality-controlled 302 dates. P: pooled; E: equal; L: load-proportional; G: graded. Training includes the anchor (359 dates).

### 6.10. Priority allocations in the hourly feeder

All four hourly investment designs meet their native constraints over the same 100 constructed events. The annual objectives of P, E, L and G are USD 2,829,001.60, 2,829,691.21, 2,829,102.44 and 2,829,187.14, respectively. The G portfolio increases the objective above the pooled optimum by USD 185.54/yr (0.00656%). The number of budget failures when all designs are tested under the same G standard is 1, 2, 1 and 0, respectively. Since each design satisfies its native budget and the budget totals coincide, every event for every design satisfies the collective standard. Any common graded failure is therefore a masked local failure. The graded design costs USD 504.07/yr less than the equal-budget design yet meets the prescribed local standard in both events that fail under E. This difference illustrates why identical absolute allowances are not inherently more protective of small essential-service zones.

The important areas in this constructed assignment are zones 1, 4 and 7. The corresponding changes in CHP fuel-input ratings from L to G are +47.83, +7.91, +18.77 kW (Fig. 15). The comparison traces the effect of local service standards to the location of dispatchable capacity rather than an aggregate supply increase alone. Equal absolute allowances imply very different service obligations per unit of zone load. Normalizing by reference critical demand separates this load-size effect from the relative priority effect. This is why the investment objective and failure counts have to be interpreted together with the allocation of allowances. Event 19, the limiting 36-hour type-3 interruption in the earlier pooled/member comparison, illustrates the physical implications. For the four installed portfolios, a lexicographic redispatch first minimizes the maximum G budget ratio, then minimizes total critical ENS at that optimum (within a numerical tolerance of 1e-7). The optimal ratios are 1.191, 3.200, 1.320 and 1.000. Zone 4, a small high-priority zone, has only 98.17 kWh of graded allowance; its ENS is 116.96, 314.10, 129.60 and 98.17 kWh across P, E, L and G. An equal absolute allowance of 314.10 kWh permits much greater loss in this area. The G design reduces its loss while other zones can use their respective allowances; the cumulative trajectory shows when the shortfall develops (Fig. 15e–f). This diagnostic measures a common dispatch, not an independent optimization for each zone. The event pool contains deterministic stress trajectories under the declared priority assignment and economic model.

**Numerical resolution of objective differences.** The hourly restricted masters for P, E, L, G are rebuilt with primal and dual feasibility tolerances of 10⁻⁹ and an interior-point optimality tolerance of 10⁻¹⁰. Dual objectives are reconstructed from the inequality, equality and finite-bound multipliers. Across the re-solved portfolios, the largest absolute primal–dual objective gap is USD 4.66e-10, the maximum deviation from the original objectives is USD 7.45e-09, and the largest primal and stationarity residuals are 2.62e-10 and 7.11e-14, respectively. The P–G difference of USD 185.54 is distinguishable at this numerical scale for the stated linear model and coefficients. This numerical comparison is distinct from sensitivity to the underlying economic assumptions. Supplement S16 details the diagnostics.

![Figure 15](v10_assets/Figure_15.png)

Fig. 15. Eight-zone hourly feeder comparison of service allocations. (a) Local service allowances normalized by zone reference critical demand, (b) CHP input rating changes relative to pooled investment, (c) annual objective premium relative to P, (d) exact count of failed events under the common graded standard, (e) high-priority zones' ENS and graded allowances in event 19, (f) zone 4 cumulative ENS during that event, from lexicographic common minimax/total-ENS redispatch. Each policy is certified on its own 100-event investment set before the common-budget replay.

**Held-out event sampling.** After excluding the original 100 investment events from the 1,000-event pool, three prespecified seeds (1101, 2202, 3303) draw disjoint sets of 30 events, ten per stress type. The installed hourly P and G portfolios are replayed against the common G allowances. Across the three samples, P has 1/0/0 local-standard failures and G has 1/0/0; the corresponding masked-failure counts are 0/0/0 and 0/0/0, with 0/0/0 and 0/0/0 physical failures. The common failed event (No. 233, 23 January 2019, type 3) has minimum pooled ENS of 2937.77 and 2932.70 kWh for P and G, respectively, both above 2512.80 kWh. Its optimal graded ratio decreases from 1.334 to 1.171. The audit examines different window–type combinations from those used for investment; overlapping calendar windows may share profiles and are not interpreted as independent observed disasters. Supplement S18 records every event and exact dispatch verdict.

## 7. Discussion

The primary planning decision is the allocation of protection, not the aggregate amount of loss that the system can tolerate. Equal absolute limits can give small essential-service areas a much weaker standard per unit of demand than larger areas. A graded allowance makes that asymmetry explicit and changes the capacity required near the relevant load. The corrected daily replay isolates this effect from a data artifact; the 123-node model shows its consequences when delivery is restricted by line flows and voltage. In the limiting feeder event, zone 4 incurs 314.10 kWh under equal budgeting versus its 98.17 kWh graded standard. Evaluating only the feeder total would conceal the difference.

### 7.1. Spatial service and the selection of planning periods

Interconnected capacity is not equivalent to aggregate capacity when interconnections are disrupted. The Net2 daily comparison localizes all ten pooled-pass/member-fail dates to member 2, and the equal CHP additions distinguish its role from that of other sites. The matched feeder investment similarly shows that local service constraints affect feasible investments under voltage and branch-flow restrictions. A small aggregate cost change can determine whether a specific location is adequately supplied.

A high system peak may be easy to accommodate if resources are well distributed. A smaller profile can require local investment when heating demand and tie failure coincide. The energy balance links the limiting date to import, fuel, generation and storage capacity; exact dispatch verifies their joint operation.

### 7.2. Conditions under which screening reduces computational work

The capacity-dependent selection rule is most useful when chronological generation traverses many inadequate dates or a fixed ranking misses scarcity at the changing capacity vector. Over 358 dates, the two-block master replaces 27 chronological blocks but only five ranked blocks. When ranking already identifies the scarce period, as in the five-member case, the additional screening work is comparable to the avoided separator cost.

Exact verification remains integral to C&CG. Capture fractions of 18.8–50.0% among the three infeasible voltage-constrained portfolios reflect where relaxed balances leave delivery and state constraints unresolved. More detailed necessary conditions could improve capture, at the expense of evaluating additional bounds. They should be compared with prespecified rankings or strong exact-cut selection, rather than with repeated brute-force scans.

**Scale extension and a direct optimization control.** Using the same monthly medoid/extreme-date selection rule, anchor objective, member budgets and radial construction, the larger replicated-profile networks are compared with ranked C&CG and the direct deterministic equivalent: 10 members: ranked/energy-balance exact calls 27/22, blocks 2/2, objectives 970.9183/970.9183 CU; direct deterministic equivalent objective 970.9183 CU with 364,796 variables versus 48,128 in the final screened master; 20 members: ranked/energy-balance exact calls 27/22, blocks 2/2, objectives 1972.0627/1972.0627 CU; direct deterministic equivalent objective 1972.0627 CU with 732,016 variables versus 96,568 in the final screened master. All reported designs satisfy the independent exact 24-candidate audit. For both sizes the energy-balance ordering reduces exact calls by 18.5%. The direct LP imposes every candidate recourse block without screening and serves as an independent optimization control. The new single runs are reported by dimensions, objective and exact calls, separately from the repeated serial timing benchmarks. Supplement S17 provides the complete records.

### 7.3. Engineering implications of chronology and fuel availability

At the modeled economic coefficients, CHP provides heat and electricity from the same fuel input and is selected without storage in the base feeder. Halving the battery charge induces a mixed CHP–battery solution in the same three-hour investment problem. The controlled hourly experiment shows why this substitution matters during long events: if stored electrical energy can cross midnight, it can be available at the hours when local generation and transmission are restricted. The total demand, physical delivery limits and fuel availability determine whether that stored energy can relieve the binding service requirement.

Fuel access constrains electrical production and recovered heat together. Dependable fuel supply, backup fuel and heat provision should therefore be assessed jointly with tie availability. The preparation experiment also distinguishes installed energy from accessible energy at outage onset.

The hourly refinement adds a second distinction to aggregate and local energy adequacy: delivery must also be feasible at the temporal scale of the physical restriction. Reoptimizing the eight hub portfolios at hourly resolution improves the heat margin at negligible cost under the assumed coefficients. The same two event blocks govern the coarse and fine masters, but their dispatch polyhedra differ. Consequently, event selection may be performed at coarse resolution while capacity certification retains fine-resolution trajectories. The matched pooled and local portfolios show that the location of supply remains important after the temporal infeasibility has been resolved.

### 7.4. Scope of evidence and further modeling

The daily risk model uses regional observations, constructed member heat profiles and prescribed probabilities. The feeder combines published topology and ratings with normalized regional profiles, constructed events and balanced-equivalent linear voltage restrictions. The annual cost uses a median normal block and source-based equipment benchmarks combined with stated assumptions. Detailed phase coupling, discrete commitment, tap and protection operation, site-specific weather, outage and fuel data, and full-year life-cycle economics remain important for engineering application. The event set represents deterministic service stresses, not estimated probabilities.

## 8. Conclusions

A regional adequacy target does not ensure simultaneous service of individual critical-load areas. This work couples graded local-service requirements with capacity investment and exact dispatch verification. The principal findings are:

(1) Selecting two historical scarcity dates instead of two net-demand-ranked dates removes ten masked failures from the quality-controlled 302-date retrospective set, at a 0.54% benchmark objective increment. A 20% fuel derating increases the year-based design's failing dates from zero to 128, demonstrating the significance of simultaneous heat and electricity conversion.

(2) A fixed-total graded allowance differentiates critical-service areas according to reference demand and priority. In the matched daily comparison, pooled planning has eight masked failures and the local-service policies have zero. The worst optimal graded ratio declines from 1.976 for pooled planning to 0.007 for graded planning. On the hourly 123-node feeder, a high-priority zone's critical loss under equal budgeting is 314.10 kWh, 3.20 times its graded allowance. Graded investment passes all 100 investment events at USD 185.54/yr above the pooled optimum.

(3) Contiguous-interval energy-balance inequalities select necessary recourse blocks before exact separation. For 358 candidates, chronological C&CG requires 27 blocks and 1,222 checks; energy-balance guidance requires two blocks and 358 checks, versus five and 391 for ranked C&CG. In the graded problem, the corresponding ranked-to-guided comparison is five to three blocks and 376 to 355 checks. All methods retain the full-set exact certificate.

(4) Chronological storage and local conversion have complementary roles. In the controlled 36-hour interruption, linking the battery SOC across midnight reduces critical ENS from 11.38 to 5.18 MWh with 4 kWh/kW installed storage. The priority, probability and storage charge sensitivities expose the dependence of local service margins and capacity allocation on the specified service and resource assumptions.

Future research should incorporate metered site-level critical-service demand, calibrated hazard and fuel models, phase-resolved feeder operation and multiyear operating economics.

### Data and code availability

The replication archive contains the reference and feeder models, candidate indices, repeated benchmarks, exact and analytical separation scripts, optimized portfolios, multi-portfolio audits, complete hourly rechecks and hourly investment experiments, hourly storage experiments and editable figures, including the quality-control log, complete corrected replays, sensitivity optimization, numerical diagnostics and larger-network benchmarks. Supplementary Material gives the dual-cut derivation, earlier full-scan and economic comparisons and additional stress tests.



## References

\[1\] Panteli M, Mancarella P. Influence of extreme weather and climate change on the resilience of power systems: Impacts and possible mitigation strategies. Electric Power Systems Research 2015;127:259--270. https://doi.org/10.1016/j.epsr.2015.06.012

\[2\] Panteli M, Mancarella P, Trakas DN, Kyriakides E, Hatziargyriou N. Metrics and quantification of operational and infrastructure resilience in power systems. IEEE Transactions on Power Systems 2017. https://doi.org/10.1109/TPWRS.2017.2664141

\[3\] Li Z, Shahidehpour M, Aminifar F, Alabdulwahab A, Al-Turki Y. Networked microgrids for enhancing the power system resilience. Proceedings of the IEEE 2017;105(7). https://doi.org/10.1109/JPROC.2017.2685558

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

\[25\] Geoffrion AM. Generalized Benders decomposition. Journal of Optimization Theory and Applications 1972;10:237--260. https://www.anderson.ucla.edu/faculty_pages/art.geoffrion/home/docs/GBD.pdf

\[26\] Rahmaniani R, Crainic TG, Gendreau M, Rei W. The Benders decomposition algorithm: A literature review. European Journal of Operational Research 2017;259:801--817. https://doi.org/10.1016/j.ejor.2016.12.005

\[27\] Van Slyke RM, Wets R. L-shaped linear programs with applications to optimal control and stochastic programming. SIAM Journal on Applied Mathematics 1969;17:638--663. https://doi.org/10.1137/0117061

\[28\] Birge JR, Louveaux FV. A multicut algorithm for two-stage stochastic linear programs. European Journal of Operational Research 1988;34:384--392. https://doi.org/10.1016/0377-2217(88)90159-2

\[29\] Magnanti TL, Wong RT. Accelerating Benders decomposition: Algorithmic enhancement and model selection criteria. Operations Research 1981;29:464--484.

\[30\] Hooker JN, Ottosson G. Logic-based Benders decomposition. Mathematical Programming 2003;96:33--60. https://doi.org/10.1007/s10107-003-0375-9

\[31\] Codato G, Fischetti M. Combinatorial Benders' cuts for mixed-integer linear programming. Operations Research 2006. https://doi.org/10.1287/opre.1060.0286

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

\[47\] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, reference 100-kW plant cost table. https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

\[48\] National Renewable Energy Laboratory (now National Laboratory of the Rockies). Annual Technology Baseline 2024b: Commercial Battery Storage, Table 1 (2022 USD). https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage (accessed 17 December 2026).

\[49\] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average (12.75 cents/kWh). https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html (accessed 17 December 2026).

\[50\] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/NG_SUM_LSUM_A_EPG0_PCS_DMCF_A.htm

\[51\] Cardoso G, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur L. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059-1069. https://doi.org/10.1016/j.apenergy.2018.09.185

\[52\] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

\[53\] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011--8023 (in Chinese). https://doi.org/10.13334/j.0258-8013.pcsee.240835
