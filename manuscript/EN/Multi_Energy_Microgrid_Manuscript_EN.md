# Resilience planning of networked multi-energy microgrids with member-specific service constraints

Yuankai Zhang

School of Engineering Science, University of Chinese Academy of Sciences, Beijing, China

## Abstract

When a tie line fails, spare generating capacity elsewhere in a microgrid network may no longer be able to supply a local shortage. This paper formulates planning constraints on the outage-conditioned critical-load risk of individual members and derives an energy-balance test for selecting the periods that govern capacity requirements. In a 302-day retrospective comparison, selecting two periods by the proposed test removes ten days on which the pooled budget is feasible but individual budgets cannot be met, at a 0.54% increase in the benchmark objective. For 358 historical candidates, the analytical test reduces the number of recourse blocks from five to two and exact dispatch checks from 391 to 358 relative to pre-ranked column-and-constraint generation (C&CG). The planning model is also tested on an IEEE 123-node feeder-derived network with voltage limits, reactive balance, losses and linked storage states. The two methods attain the same annual objective of USD 2.829 million over 100 constructed 72-hour events at three-hour resolution. Hourly dispatch experiments show how storage carryover across midnight reduces critical energy shortages during a 36-hour joint interruption.

**Keywords:** Networked multi-energy microgrids; resilience planning; conditional value-at-risk; energy-balance feasibility cuts; column-and-constraint generation; voltage-constrained distribution networks

## 1. Introduction

An interconnected microgrid network can have adequate generation in total and still be unable to supply a particular member during an outage. A failed tie line may cut that member off from spare generation; its combined heat and power (CHP) unit may then have to meet electrical and heating requirements at the same time. Resilience therefore depends on the duration and depth of service loss, as well as on where the shortage occurs \[1,2\]. Capacity that is well placed for normal operation need not be well placed for an interruption.

Networked microgrids can provide distributed resources during extreme events \[3\]. Multi-energy planning studies optimize equipment and schedules jointly \[4,5,6\], including risk-sensitive trading, carbon restrictions and extreme events \[7,8,9\]. Work on vulnerable communities and equitable load shedding \[10,11\] raises a related question for capacity investment: whether a single dispatch can meet the service requirement of every member. A constraint on total critical-load risk cannot answer that question by itself, because a large loss in one member can be offset by smaller losses elsewhere.

Outage duration, location and correlated component failures are important in emergency preparation and restoration \[12,13,14,15,16\]. We consider a prescribed scenario distribution in the historical study. The interpretation of the service constraint also depends on the probability space: when the outage probability is 6%, the worst 10% of outage outcomes occupies 0.6% of the unconditional distribution. A confidence level quoted without specifying that distribution can thus imply a different level of preparedness.

Temporal aggregation and extreme-period enrichment reduce operational representations \[17,18,19,20,21,22\], while linking storage states retains interperiod flexibility \[23\]. Benders decomposition separates investment from recourse \[24,25,26,27\]; multicut, Pareto-oriented, logic-based and combinatorial variants offer alternative ways to construct cuts \[28,29,30,31\]. Column-and-constraint generation (C&CG) instead adds a recourse block \[32,33\], and decomposition has been applied to energy-system planning \[33,34,35,36\]. The issue here is which outage periods deserve those blocks. An energy balance over an isolated member or group can sometimes show that a candidate design falls short before its full dispatch problem is solved.

We formulate an outage-conditioned risk limit for each member and show how it relates to a pooled limit. An analytical lower bound based on electrical and thermal energy balance is then used to select periods in C&CG. The case studies examine the effect of this selection on service and computation, including location-specific capacity changes and comparisons with chronological and pre-ranked C&CG. An IEEE 123-node feeder-derived model extends the capacity problem to voltage-constrained operation over consecutive days; the constructed event set is assessed through a deterministic zone-level energy budget.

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

## 3. Capacity and dispatch model

### 3.1. Electricity and heat

Each member can install CHP and gas boilers, heat pumps, batteries and thermal storage. The conversion capacities are measured on the input side, and storage capacities by stored energy. Renewable availability is prescribed. In the daily reference network, members exchange electricity through lossless links and balance heat locally (Fig. 1).

![Figure 1](markdown_v6_assets/main/media/Figure_01.png)

Fig. 1. Networked integrated energy systems and outage-dependent connectivity. (a) Reference three-member electricity-sharing network; the equipment pictograms are illustrative, not site-specific installations. (b) Member-level energy hub with distinct electricity, gas and heat pathways, CHP/boiler conversion efficiencies, heat-pump COP, storage and critical/ordinary loads. (c) Grid and tie availability for the reference and augmented outage scenarios. Crossed indicators and dashed red ties denote unavailable connections.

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

## 4. Screening dates by energy balance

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

### 4.2. Date selection and stopping rule

Figure 2 summarizes interval-guided block selection, exact separation and finite-set certification.

![Figure 2](markdown_v6_assets/main/media/Figure_02.png)

Fig. 2. Physics-informed date screening and verification. (a) Anchor-day data and outage-conditioned risk calibration; (b) energy-deficit calculation over a member subset and contiguous interval; (c) restricted master, bound-guided block insertion and exact separation. The plotted two-block trajectory uses actual 358-date reference results.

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

### 4.4. Interval-guided feasibility separation

Let e = ε/n denote the common allowance. For fixed capacity vector K, let M_d(K) be the value of the exact minimax dispatch problem on date d, with value +∞ if hard recourse is empty. The capacity projection of the service constraints is the set of all K for which M_d(K) ≤ e for every candidate. A restricted investment master under either Benders or C&CG is a relaxation of this projection. The following construction gives a family of valid inequalities directly from the physical model.

For any selected subset A and scenario s, write the electricity-only and coupled interval deficits as affine expressions a_j − b_jᵀK, indexed by interval and deficit type j, including the zero expression. Their maximum L_As(K) is convex and piecewise affine. Conditional CVaR admits the risk-envelope representation max over θ of Σ_s θ_s L_As(K), where 0 ≤ θ_s ≤ w_s/(1−α) and Σ_s θ_s = 1. This follows by assigning the tail probability mass to the largest losses, including a fractional mass at a tied quantile \[37,38\]. For any fixed choice of one interval expression per scenario and a feasible θ, the following inequality is a necessary service condition:

$$
\sum_s \theta_s (a_{js} - b_{js}^{\top}K) \leq |A|e. \tag{24}
$$

The inequality is global: each affine expression is bounded by the maximum over intervals, and each admissible tail weight vector yields a value no larger than CVaR. Proposition 2 places the resulting bound below \|A\|M_d(K). Selecting maximizing intervals and optimal tail weights at an incumbent K̄ makes Eq. (24) attain the analytical bound. The selected facet gives an explicit separating inequality whenever that bound exceeds the allowance.

In the primal implementation, a certified failing date contributes its complete scenario-specific columns and constraints \[32\]. The block captures the dispatch structure represented by multiple capacity-space inequalities. The analytical oracle provides a fast test for identifying a violated block, while the exact separator handles cases in which flow and intertemporal restrictions tighten the recourse. Supplement S1 describes the corresponding dual-cut implementation and diagnostic comparisons.

Each exact or analytical cut in the dual formulation preserves feasible capacities. The primal block formulation adds a candidate at most once: its dispatch constraints prevent another violation of the same block at a feasible master solution. With exact master optimization, checking every unenforced date gives finite-set feasibility, and a feasible incumbent attaining the master lower bound supplies the optimality certificate within solver tolerance. Supplement S1 describes the dual implementation. The comparative experiments in Section 6 examine how period ordering and constraint strength affect the number of blocks and exact checks.

## 5. Case study

### 5.1. Public profiles, synthetic loads, and outages

Hourly electricity demand, solar generation, and onshore wind generation come from the 2020-10-06 release of Open Power System Data (OPSD) \[40,41\]. Members 1 through 3 receive profiles for the Germany--Luxembourg bidding zone, Spain, and France. Nine factors scale the 1 October 2019 profiles to mean electricity demands of 6, 7, and 8 kW, solar peaks of 9, 7, and 5 kW, and wind peaks of 2, 2.5, and 3 kW. The same factors apply throughout. Fig. 3a shows demand and renewable availability on the anchor day. The observations supply the temporal patterns. Demand levels, tie-line ratings, and heat demand are specified for the synthetic network.

$$
H_{it}^{0} = 4.8 + 0.6(i - 1) + 1.6e^{- ((t - 7)/3)^{2}} + 1.2e^{- ((t - 20)/3)^{2}} \tag{25}
$$

Here i begins at one and t takes UTC hours 0–23. The baseline heat profile repeats daily. The scenario assumptions are listed in Table 1: the demand multiplier applies to electricity and heat; demand and renewable multipliers apply throughout the day, whereas the grid and tie failures occur only during the listed hours. The scenario probabilities are prescribed.

**Table 1. Joint scenarios and unconditional probabilities**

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

The historical window, 1 November 2018 to 31 October 2019, contains 359 complete UTC days including the anchor. The subsequent window, 1 November 2019 to 31 August 2020, contains 302. A negative or missing hourly observation in any of the nine fields excludes the whole day (six historical and three subsequent days). All planning dates are selected from the historical window. The year-wide retrospective comparison followed the initial October replay.

**Table 2. Sizing experiments**

| **ID** | **Candidates** | **Additional requirements** |
|:---------|:-------------|:------------------------------------------------|
| D | None | Anchor day only |
| P | October | Add 23 October, the day with the highest aggregate load peak |
| E / H | October | Impose all electrical or coupled bounds, respectively, without full recourse blocks |
| F | October | Select dates using Eq. (22) and check every candidate |
| Peak2 | Year | Add the two highest aggregate peak-load dates |
| Net2 | Year | Add the two dates with the largest stressed net demand over hours 16--21 |
| Y | Year | Select dates using Eq. (22) and check every candidate |
| G | Year | Require recourse at 80% gas input capability on every date, including the anchor, using full checks in every round |

Net demand sums 0.66 times base electricity demand less 0.25 times renewable availability from hours 16 to 21. G retains the rated anchor-day objective and separately checks the anchor and candidate dates under derating.

At fixed capacity, we independently minimize pooled and worst-member risk for each date. Both optimizations use the same four outage scenarios, physical constraints, and information. Configured reserve is available for dispatch. A separate five-scenario replay minimizes expected operating cost, removes the risk and reserve requirements, and sets the expected emissions limit at 1,000/3 kg per member. Its pooled risk is denoted by R. The main feasibility measures in Table 4 are minimum pooled risk A and minimum worst-member risk M. Budget tests use a tolerance of 10⁻⁶ kWh.

The sparse linear model reproduces five original CVXPY/CLARABEL objectives within 1.76 × 10⁻⁵ CU, the reference member-constrained anchor value of 278.34332345 CU and two sets of 30 fixed-capacity risks within 5 × 10⁻⁸ kWh. Clean repeated benchmarks use SciPy 1.18.1/HiGHS, one solver thread and primal/dual feasibility tolerances of 10⁻⁸; service exceedances use 10⁻⁶ kWh tolerance.

### 5.3. Decomposition benchmarks

The primary controls share identical anchor objective, service constraints, capacity bounds and candidate sets. Sequential C&CG inserts the first violating full recourse block in chronological order. Ranked C&CG applies the same separator in descending prespecified aggregate stressed net demand (0.66L − 0.25R over hours 16--21). Interval-guided C&CG inserts the maximally violated bound-certified date before exact separation; when no bound violates, it uses chronological exact separation. All three execute a complete exact terminating pass and undergo a separate independent final minimax audit. The direct and batched dual-cut experiments are reported in Supplement S1.

Matched cases use 24 prespecified candidates (one actual day closest to the standardized monthly feature centroid and one day of highest stressed net demand per month; the anchor is excluded) for the three-member complete network and five-member radial topology. The latter uses a 4 kW tie rating and deterministic replicated regional shapes with modest sinusoidal perturbations. The full reference test includes 358 non-anchor days. Each method is repeated three times in fresh serial processes with one solver thread, alternating order across repetitions. Wall time includes master construction and solution, screening and exact separation; the separate audit is excluded and logged independently. Reported times are medians and ranges.

### 5.4. Voltage-constrained feeder and consecutive-event investment

The second tier uses the published IEEE 123-node feeder topology \[42,43\] and phase-specific spot-load ratings reproduced by Mostafa \[44\]. Contracting regulator aliases and removing three no-load open-tie terminal stubs gives 123 buses and 122 branches. The 85 loaded buses represent 3,490 kW of rated load. Normalized regional OPSD observations scale the published bus loads and renewable shapes; heat demand and local renewable installation are constructed profiles. Eight hubs are selected using rated-load-weighted farthest-site placement, allocating each bus to its closest hub.

Each hub contains the five capacity options in Section 3 and local heat balance; each bus has electrical and reactive balance and critical/ordinary curtailment. Active sends in either direction incur nonnegative linear loss fractions ℓ = 0.008 times the line length in kft (0.0127 for the transformer). Branch ratings are assumed to be 1,500 kVA per listed phase and 150 kVA for the transformer. A conservative linear apparent-flow envelope \|Q\| + P⁺ + P⁻ ≤ rating imposes simultaneous P/Q capacity. CHP fuel ramps are bounded by 50% of rating per hour.

For an energized branch i--j with signed active send P = P⁺ − P⁻ and signed reactive flow Q, a balanced-equivalent linear voltage equation is imposed: v_i − v_j = 2(r_ij P + x_ij Q), where v is squared per-unit voltage and 0.95² ≤ v ≤ 1.05² \[45\]. Equivalent impedances use the published impedance matrices \[46\], averaging self-minus-mutual terms for multiphase codes and scaling by line length and phase count (4.16 kV base); transformer parameters are 1.27% resistance and 2.72% reactance on its own rating. Closed switches have zero modeled impedance. Reactive demand follows each spot-load Q/P ratio; the substation and CHP hubs provide reactive support bounded at 0.60 kvar per kW available grid power and 0.50 kvar per kW available CHP electrical nameplate. One voltage reference is fixed in each energized component, at the substation or a designated island hub. Existing capacitor banks at buses 83, 88, 90 and 92 provide relaxed controllable compensation of 600, 50, 50 and 50 kvar. The four documented regulator locations are represented by continuous squared-voltage offsets in ±0.20, approximating a ±10% tap range; detailed phase coupling, discrete taps, commitment and protection are outside the balanced approximation.

Each event spans 72 contiguous hours with the linked storage states of Section 3.2. The three constructed stress types impose 30, 48 and 36 h joint grid-and-tie interruptions, with corresponding fuel availability fractions of 0.85, 0.70 and 0.60, demand multipliers of 1.10, 1.20 and 1.15, and renewable multipliers of 0.35, 0.20 and 0.25 during interruption. The interrupted link is a prescribed inter-zone boundary. The constructed event set has no estimated occurrence probabilities, so service is specified by a deterministic critical-energy allowance of 0.72 h times rated zone demand for each zone and event. Heat balance is enforced in every zone.

The candidate pool contains 1,000 historical contiguous-window/type pairs. A reproducible, equally spaced set of 100 indices is selected for joint investment. In this experiment, three consecutive hourly powers are averaged in each three-hour slot to preserve energy, with outage transitions on slot boundaries. Storage balance, throughput costs and critical energy are integrated over the slot; the ramp bound is scaled to three hours. The controlled storage sweep instead uses all 72 hourly steps. The investment objective adds the annual equipment cost to normal operating cost in one median 72-hour block, weighted by 365/3. Event blocks enforce service without probabilistic weights. Both C&CG methods optimize the same 100 events and economic block. Ranked C&CG orders events by precomputed aggregate critical net demand plus heat/COP. The interval method first inserts the largest normalized positive bound violation and uses ranked exact separation when needed; both skip already enforced blocks in the exact separation.

The annual equipment charge combines capital recovery at 6% and fixed O&M. Conversion costs use the EPA CHP 100-kW plant benchmark (2,900 USD/kW electricity output multiplied by 0.35 to obtain an input rating) \[47\]. NREL ATB 2024b provides the 2-hour battery pack cost of 215 USD/kWh and inverter cost of 97.5 USD/kW, with inverter-to-storage ratio 1.67 \[48\]. Installed battery cost adds an assumed 110 USD/kWh balance-of-system component; boiler, heat pump and thermal store input costs are assumed to be 110, 400 USD/kW and 45 USD/kWh. Electricity and gas use EIA 2024 commercial averages of 0.1275 USD/kWh and 10.07 USD per thousand cubic feet (assumed 1,036 Btu/cf) \[49,50\].

Battery cycling wear is represented by a throughput penalty of 215/(2 × 0.8 × 4,000) = 0.03359 USD/kWh \[51\]. Thermal throughput costs 0.003 USD/kWh, and the critical and ordinary energy shortfall penalties are 10 and 0.5 USD/kWh. The CHP, boiler, heat pump, battery and thermal store lifetimes are 20, 20, 15, 12 and 20 years; fixed O&M fractions are 2.5%, 1.5%, 2%, 1.5% and 1%, respectively.

The feeder screening test applies to the whole feeder, each zone and each connected component left by a branch failure. For a group G, its service allowance is the sum of the budgets of the zones it intersects; fuel availability scales CHP and boiler contributions by hour. Summing nodal electric balances cancels internal flows except for nonnegative losses. Dropping these losses, voltage and ramp constraints gives an upper bound on deliverable electricity from grid imports, boundary sends, local conversion and storage. Dividing heat balance by COP gives the coupled deficit, and a thermal-only balance tests mandatory heating. The largest positive electrical or coupled interval deficit must lie below the group's service allowance, and the thermal-only deficit must vanish. These are necessary conditions for exact voltage-constrained recourse. The capture rate depends on the installed portfolio. Each certified violation can be removed by introducing its full recourse block; the finite-set termination argument is the same as in Section 4.4. The four portfolios are assessed by exact three-hour dispatch on the sampled events.

## 6. Results

### 6.1. Risk calibration and the distribution of service

With 6% outage probability, the unconditional confidence level corresponding to the conditional 90% tail is 99.4%. At the anchor, no risk constraint, uncalibrated all-scenario 90% CVaR and conditional mean each give an objective of 278.0545 CU and conditional pooled risk of 5.3013 kWh. The outage-conditioned member budget reduces pooled risk to 2 kWh with an additional 0.2888 CU, and the calibrated unconditional constraint gives the same solution value. At 2% outage probability, the uncalibrated 90% formulation admits 29.6184 kWh on the conditional scale (Fig. 3). Critical loss is zero in the intact scenario at all seven tested probability-weight solutions.

Even with the correct probability calibration, the pooled service constraint permits unequal protection. A pooled allowance of 2 kWh admits an optimal allocation with a worst-member risk of 0.9501 kWh, above the equal share of 2/3 kWh. Individual budgets change the objective from 278.3248 to 278.3433 CU. The small change in capacity cost can therefore matter for where service is delivered. The common-dispatch minimax test determines whether all individual budgets can be met, independently of which pooled-optimal dispatch is selected.

![Figure 3](markdown_v6_assets/main/media/Figure_03.png)

Fig. 3. Anchor-day electrical profiles (a) and pooled risk under the three risk standards (b); gray shading marks the six-hour compound outage.

### 6.2. Physical localization by interval energy balance

The energy-balance bound identifies 102 of design F's 103 infeasible days (Fig. 4). The remaining day, 18 December 2019, gives a relaxed value of 0.6423 kWh and an exact value of 0.9100 kWh. The lower bound allows favorable starting energy and boundary supply simultaneously; enforcing a consistent trajectory and network dispatch reveals the additional shortage. The bound identifies clear physical deficits first, and exact dispatch resolves the remaining dates.

![Figure 4](markdown_v6_assets/main/media/Figure_04.png)

Fig. 4. Analytical lower bound versus exact risk for design F (a); monthly member-infeasible days over November 2019--August 2020 (b).

### 6.3. Service at the same number of planning dates

Extending the one-day design D to October design F raises the anchor objective by 1.42%. Subsequent violations fall from 157 to 103, but 102 of these occur between November and March. The year-based design Y has one subsequent failing day. The system-peak and net-demand controls (Peak2 and Net2), each using two extra dates, have 14 and 11 subsequent failures and 16 and five historical failures, respectively. Winter conditions combine heat demand with local generation scarcity and tie unavailability, features that an aggregate peak cannot distinguish by itself.

Table 3. Anchor-day objective and total installed capacities

| **Design** | **J (CU)** | **CHP** | **Boiler** | **HP** | **Battery** | **Heat store** |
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

Table 4. Pooled and member feasibility across 302 test days

| **Design** | **Mean A** | **A above budget** | **M above budget** | **A passes, M fails** | **Max. M** |
|:---------|----------:|------------:|------------:|---------------:|---------:|
| D | 6.6518 | 143 | 157 | 14 | 15.1563 |
| P | 3.4279 | 106 | 120 | 14 | 11.4234 |
| E | 3.7063 | 103 | 127 | 24 | 11.0920 |
| H | 2.5987 | 91 | 107 | 16 | 10.2085 |
| F | 2.2771 | 87 | 103 | 16 | 9.7406 |
| Peak2 | 0.0912 | 3 | 14 | 11 | 4.7919 |
| Net2 | 0.0595 | 1 | 11 | 10 | 4.8190 |
| Y | 0.0228 | 1 | 1 | 0 | 4.8395 |
| G | 0.0113 | 1 | 1 | 0 | 3.4096 |

A and M are in kWh. Exceedance thresholds are 2 and 2/3 kWh, respectively, with a 10⁻⁶ kWh tolerance. The fifth column counts member shortfalls under matched constraints.

With the same two added planning dates, Net2 and Y isolate the effect of date selection. On the 302 test days, the economically dispatched pooled risk R and minimum pooled risk A agree within 10⁻⁸ kWh for all portfolios. Net2 meets the pooled budget on ten days when the member budgets are jointly infeasible. Y eliminates these ten discrepancies at an anchor cost increment of 1.6283 CU (0.54%). Both have one above-pool-budget day; maximum member risk is 4.8395 kWh for Y and 4.8190 kWh for Net2. The principal improvement is in the frequency of local service violations.

### 6.4. Location of capacity and member shortfalls

The service shortfall concentrates in the disconnected member. All ten Net2 pooled-feasible/member-infeasible days have their active interval bound at member 2 during the compound tie-loss event. On 22 January 2020, its net critical demand during hours 16--21 is 33.171 kWh. The local CHP and battery can supply no more than 30.318 and 0.896 kWh respectively, even in the favorable interval relaxation. The resulting 1.957 kWh physical deficit contributes 1.304 kWh after scenario-tail weighting, close to the exact 1.316 kWh member risk. Design Y's risk is 0.106 kWh on the same date (Fig. 5). This explains why reserve electricity elsewhere cannot repair the loss when boundary imports are unavailable.

The location of a capacity addition confirms the role of the interrupted tie. Adding 1.053 kW of CHP fuel input at member 2 cuts Net2 failures from 11 to one, whereas adding the same capacity at member 1 or 3 leaves all 11 failures. The anchor objectives for the three locations are 300.6120, 300.6243 and 300.6787 CU. Member 3's addition instead lowers maximum member risk to 4.5732 kWh. Thus the preferred location depends on whether the priority is service frequency or the largest shortfall.

![Figure 5](markdown_v6_assets/main/media/Figure_05.png)

Fig. 5. Ten pooled-feasible/member-infeasible dates for Net2 and matched Y risks (a); cumulative critical net demand and local supply upper bound for member 2 on 22 January 2020 (b).

![Figure 6](markdown_v6_assets/main/media/Figure_06.png)

Fig. 6. Equal CHP increments at alternative sites (a); member-infeasible days at rated gas availability and with 20% fuel derating (b).

### 6.5. A discrepant load observation and fuel availability

Y's only violation occurs on 7 July 2020. At 17:00 UTC the OPSD series records French load of 158,000 MW. The adjacent readings are 49,768 and 46,325 MW. After applying the fixed scale and the six-hour outage multiplier, member 3's critical demand is 17.712 kW for that hour. Available renewables, CHP, and battery can contribute at most 0.772, 8.415, and 1.265 kW, respectively. With tie lines unavailable, the remaining shortfall is about 7.259 kWh. The scenario contributes about 4.840 kWh to the member's conditional risk bound.

The final RTE series records 49,353 and 49,063 MW at 17:00 and 17:30 UTC \[52\]. Substituting their mean (49,208 MW), or the adjacent-hour mean in OPSD (48,046.5 MW), gives M = 0 for Y on that day. The main table uses the original OPSD reading. The replay shows how sensitive the exceptional July violation is to that observation.

Fuel continuity has a larger effect on the daily design than the exceptional load observation. A 20% derating of gas input during the outage increases Y's violation count from one to 128, since both CHP electrical output and recovered heat decrease. Designing for the same derating increases CHP input from 52.153 to 65.119 kW and the anchor objective by 7.72%, leaving one failing test day. Removing all electrical sharing raises Y's maximum M from 4.840 to 7.259 kWh. The results point to fuel availability and on-site inventory as capacity-planning considerations during correlated interruptions \[53\]. Additional battery-price, seasonal and fuel sensitivities appear in the supplement.

Table 5. Days above the member budget and maximum M (kWh)

| **Operating condition**  |       **D** |       **F** |      **Y** |    **G** |
|:-------------------------|------------:|------------:|-----------:|---------:|
| Base case                | 157 / 15.16 |  103 / 9.74 |   1 / 4.84 | 1 / 3.41 |
| Pre-outage stores at 50% | 160 / 15.77 | 108 / 10.55 |   1 / 4.84 | 1 / 3.41 |
| No sharing all day       | 160 / 21.87 | 105 / 14.61 |   1 / 7.26 | 1 / 5.11 |
| Outage six hours earlier | 110 / 12.17 |   44 / 7.54 |   0 / 0.00 | 0 / 0.00 |
| Gas inputs derated 20%   | 302 / 22.84 | 264 / 18.33 | 128 / 7.70 | 1 / 4.81 |

Entries are member-infeasible days followed by maximum M in kWh. State locking applies to both stores. Coincident tie-line failures shift with the utility outage.

### 6.6. Effect of screening on recourse-block selection

Table 6 compares the three matched C&CG methods. The analytical test orders candidate periods by their physical deficit at the current design, rather than relying solely on a fixed historical ranking or chronological order.

Table 6. Matched C&CG results, three serial repetitions per case.

| **Members / dates** | **Method** | **Exact calls** | **Blocks** | **Objective (CU)** | **Median seconds (range)** |
|:---------|:------------------|--------:|------:|----------:|---------------:|
| 3 / 24 | Sequential C&CG | 42 | 5 | 299.0962 | 2.20 (2.17--2.26) |
| 3 / 24 | Ranked C&CG | 30 | 2 | 299.0962 | 0.91 (0.89--0.95) |
| 3 / 24 | Interval + blocks | 24 | 2 | 299.0962 | 0.83 (0.81--0.83) |
| 5 / 24 | Sequential C&CG | 36 | 4 | 476.0182 | 4.46 (4.44--4.58) |
| 5 / 24 | Ranked C&CG | 25 | 1 | 476.0182 | 1.42 (1.40--1.42) |
| 5 / 24 | Interval + blocks | 24 | 1 | 476.0182 | 1.45 (1.39--1.52) |
| 3 / 358 | Sequential C&CG | 1222 | 27 | 300.4590 | 88.78 (88.15--93.82) |
| 3 / 358 | Ranked C&CG | 391 | 5 | 300.4590 | 7.04 (6.91--8.60) |
| 3 / 358 | Interval + blocks | 358 | 2 | 300.4590 | 5.70 (5.53--5.93) |

Exact calls exclude the independent final audit. Each run attains maximum audited M = 2/3 kWh to the stated tolerance. All final costs agree within 10⁻⁵ CU.

![Figure 7](markdown_v6_assets/main/media/Figure_07.png)

Fig. 7. Exact separation, master block counts and controlled timings. (a) The 358-date restricted-master trajectory. (b--c) Matched 24-date and 358-date call counts. (d) Three serial repetitions of the 358-date controls (median and full range).

For the full set of 358 dates, sequential C&CG adds 27 blocks and invokes 1,222 exact separators. The analytical test selects 24 and 15 January and reaches the same objective, 300.4590 CU, with two blocks and 358 exact checks. Pre-ranked C&CG requires five blocks and 391 checks. The adaptive bound is especially useful when the fixed candidate order does not match the scarcity at the current capacity vector.

Median wall time over the three 358-date runs falls from 7.04 s (6.91–8.60 s) under ranked C&CG to 5.70 s (5.53–5.93 s) with analytical screening. The exact-check reductions relative to ranking are 20% for the three-member 24-date case, 4% for the five-member case and 8.4% for the 358-date case. The five-member median is slightly higher with screening (1.45 versus 1.42 s). The time saved depends on the number of avoided dispatch checks and the work of screening and reconstructing the master (Fig. 7).

### 6.7. Capacity investment and storage in the voltage-constrained feeder

With 100 constructed events, both methods attain an annual objective of USD 2,829,037. Each selects two event blocks; ranked C&CG requires 103 exact separations and the analytical test requires 98. Here the methods locate the same binding event blocks. The normal-operation block determines operating cost, subject to the capacity requirements of the extreme events.

Table 7. Matched 123-node voltage-constrained investment.

| **Method** | **Exact calls** | **Blocks** | **Variables** | **Rows** | **Annual USD** |
|:---------------|:--------|-------:|-----------:|-----------:|--------------:|
| Ranked     | 103             |          2 |        77,944 |   63,312 |   2,829,036.84 |
| Interval   | 98              |          2 |        77,944 |   63,312 |   2,829,036.84 |

The 100 constructed 72-hour events use 24 three-hour slots and the same hard service budgets. All unenforced events satisfy the exact dispatch checks at termination. Annual operating cost is the weighted normal-block proxy.

At the base cost coefficients, the optimum installs 10,093.7 kW of CHP fuel input and zero boiler, heat-pump, battery and thermal-storage capacity. CHP simultaneously produces power and recovered heat, displacing separate electrically driven heating and some of the need for energy storage. The relative equipment costs determine the selected mix.

Reducing the annualized battery capacity charge by half, with throughput wear and other costs unchanged, results in 1,365.8 kWh of battery capacity and 9,622.9 kW of CHP input. The annual objective under the modified coefficient is USD 2,812,698.96. Independent dispatch checks pass all 100 events, and the two retained binding blocks provide the investment lower bound. Storage replaces 470.8 kW of CHP input at the lower battery charge.

The effect of storage chronology is examined separately in the hourly model. Each controlled portfolio retains 85% of the pilot CHP rating, 0.4 kW/kW of boiler input and 0.5 kWh/kW of heat storage; battery capacity varies over 0, 1, 2 and 4 kWh per kW rated demand. Under the 36-hour joint interruption, critical energy not served (MWh) changes from 15.10 to 15.10, 14.17 to 12.62, 13.24 to 10.13 and 11.38 to 5.18, respectively, when intermediate midnight checkpoints are removed. A larger battery can carry more energy across midnight; the difference is zero without a battery and grows with installed energy. Both dispatch variants retain the voltage limits and regulator and capacitor controls.

![Figure 8](markdown_v6_assets/main/media/Figure_08.png)

Fig. 8. Feeder-derived event-constrained planning. (a) 123-bus topology and eight energy hubs; (b) matched investment convergence; (c) exact separation and selected blocks; (d) voltage distribution in exact feasible audits; (e) critical ENS across prescribed storage levels in the 36-hour joint interruption; (f) missed infeasibility across fixed portfolios.

In the earlier 1,000-event active-power audit of the pilot portfolio, exact dispatch identifies 41 failures. The whole-feeder bound detects 15 and the zone/connected-component extension with heat balance detects 36; missed failures decrease from 26 to five. In the voltage-constrained 100-event study, the four portfolios have distinct capture rates (Table 8). The joint optimum passes every exact check.

Table 8. Exact voltage-constrained three-hour audit across four portfolios.

| **Portfolio**    | **Events** | **Infeasible** | **Detected by bound** | **Missed** |
|:-------------------------|:---------|---------:|------------:|-----------:|
| Earlier pilot    | 100        |              4 |                     2 |          2 |
| 1 kWh/kW battery | 100        |             18 |                     7 |         11 |
| 2 kWh/kW battery | 100        |             16 |                     3 |         13 |
| Joint optimum    | 100        |              0 |                     0 |          0 |

The number of missed infeasible events measures how often the relaxed conditions leave a shortage to exact dispatch. Proposition 2 and the feeder extensions establish the validity of analytical rejection for the relevant recourse model.

## 7. Discussion and conclusions

The daily experiments show why a pooled critical-energy constraint can conceal a local supply problem. For the Net2 design, all ten pooled-feasible/member-infeasible days originate in the isolated member 2 during the compound tie-loss scenario. Adding 1.053 kW of CHP input at that member reduces the total number of member-infeasible days from 11 to one; the same addition elsewhere does not. Selecting two dates through the physical test (design Y) removes all ten pooled/member discrepancies at a 0.54% increase in anchor cost relative to Net2. Local protection depends both on the location of capacity and on the periods used to determine it.

Energy-balance screening helps select these periods. Over 358 candidates, the number of blocks declines from 27 to two relative to chronological C&CG and from five to two relative to ranked C&CG; exact checks fall from 391 to 358 against the ranked control. In the 123-node feeder-derived case, the two strategies reach the same investment objective with 103 and 98 checks. The hourly storage sweep shows a separate chronological mechanism: with 4 kWh/kW of battery capacity, allowing energy carryover reduces critical ENS from 11.38 to 5.18 MWh in the 36-hour joint interruption. The investment sensitivity also establishes that the base zero-storage solution changes when the annualized battery capacity charge decreases.

The service certificates apply to the modeled candidate sets. The daily and feeder cases use regional profiles and published equipment ratings, and the feeder case uses a balanced-equivalent linear voltage model, continuous equipment operation and a normal-operation cost proxy. Site-specific application calls for metered feeder profiles, phase-resolved power flow, local estimates of disruption and fuel availability, discrete equipment and protection modeling, and validated cost and degradation data. Hourly checks are needed to extend the three-hour investment certificate to intra-slot variations. These extensions would retain the member-level service question while refining the underlying dispatch model.

### Data and code availability

The replication archive contains the reference and feeder models, candidate indices, repeated benchmarks, exact and analytical separation scripts, optimized portfolios, multi-portfolio audits, hourly storage experiments and editable figures. Supplementary Material gives the dual-cut derivation, earlier full-scan and economic comparisons and additional stress tests.

### Declaration of generative AI assistance

Generative AI assisted with language editing, figure preparation, computational implementation and execution. The associated scripts, raw outputs and source data are supplied for independent verification. The author is responsible for reviewing the model, results and manuscript and for the disclosure required by the target journal.

## References

\[1\] Panteli M, Mancarella P. Influence of extreme weather and climate change on the resilience of power systems: Impacts and possible mitigation strategies. Electric Power Systems Research 2015;127:259--270. doi.org/10.1016/j.epsr.2015.06.012

\[2\] Panteli M, Mancarella P, Trakas DN, Kyriakides E, Hatziargyriou N. Metrics and quantification of operational and infrastructure resilience in power systems. IEEE Transactions on Power Systems 2017. doi.org/10.1109/TPWRS.2017.2664141

\[3\] Li Z, Shahidehpour M, Aminifar F, Alabdulwahab A, Al-Turki Y. Networked microgrids for enhancing the power system resilience. Proceedings of the IEEE 2017;105(7). doi.org/10.1109/JPROC.2017.2685558

\[4\] Hirsch A, Parag Y, Guerrero J. Microgrids: A review of technologies, key drivers, and outstanding issues. Renewable and Sustainable Energy Reviews 2018;90:402-411. doi.org/10.1016/j.rser.2018.03.040

\[5\] Mashayekh S, Stadler M, Cardoso G, Heleno M. A mixed integer linear programming approach for optimal DER portfolio, sizing, and placement in multi-energy microgrids. Applied Energy 2017;187:154-168. doi.org/10.1016/j.apenergy.2016.11.020

\[6\] Mashayekh S, Stadler M, Cardoso G, Heleno M, Madathil SC, Nagarajan H, Bent R, Mueller-Stoffels M, Lu X, Wang J. Security-Constrained Design of Isolated Multi-Energy Microgrids. IEEE Transactions on Power Systems 2018;33(3):2452-2462. doi.org/10.1109/tpwrs.2017.2748060

\[7\] Wang Z, Hou H, Zhao B, Zhang L, Shi Y, Xie C. Risk-averse stochastic capacity planning and P2P trading collaborative optimization for multi-energy microgrids considering carbon emission limitations: An asymmetric Nash bargaining approach. Applied Energy 2024;357:122505. doi.org/10.1016/j.apenergy.2023.122505

\[8\] Xu Z, Chen Y, Sang L, Qiu H, Wu Z, Ye H. Resilience-oriented planning for microgrid clusters considering P2P energy trading and extreme events. Applied Energy 2025;388:125560. doi.org/10.1016/j.apenergy.2025.125560

\[9\] Li T, Guo X. Optimal hydrogen-assisted resilient schedule of networked multi-energy microgrids under flexible responsive load and risk analysis. Energy 2026;345:139938. doi.org/10.1016/j.energy.2026.139938

\[10\] Ezzati F, Dong ZS, Lim G, Jiao J. Resilient microgrid planning for socially vulnerable communities. Applied Energy 2026;410:127434. doi.org/10.1016/j.apenergy.2026.127434

\[11\] Zhou Y, Zamzam AS, Bernstein A. Networked microgrid topology reconfiguration to promote fairness in proactive load shedding. Electric Power Systems Research 2026;253:112557. doi.org/10.1016/j.epsr.2025.112557

\[12\] Shen F, Wu Q, Zhao J, Wei W, Hatziargyriou ND, Liu F. Distributed Risk-Limiting Load Restoration in Unbalanced Distribution Systems With Networked Microgrids. IEEE Transactions on Smart Grid 2020;11(6):4574-4586. doi.org/10.1109/tsg.2020.2995099

\[13\] Gholami A, Shekari T, Grijalva S. Proactive Management of Microgrids for Resiliency Enhancement: An Adaptive Robust Approach. IEEE Transactions on Sustainable Energy 2019;10(1):470-480. doi.org/10.1109/tste.2017.2740433

\[14\] Nelson J, Johnson NG, Fahy K, Hansen TA. Statistical development of microgrid resilience during islanding operations. Applied Energy 2020;279:115724. doi.org/10.1016/j.apenergy.2020.115724

\[15\] Mokhtari A, Heydari Tafreshi AM. Operation of Microgrids Under Uncertainty With Critical Loads. IET Generation, Transmission & Distribution 2026;20(1):e70237. doi.org/10.1049/gtd2.70237

\[16\] Cai S, Xie Y, Wu Q, Zhang M, Jin X, Xiang Z. Distributionally robust microgrid formation approach for service restoration under random contingency. IEEE Transactions on Smart Grid 2021;12:4926--4937. doi.org/10.1109/TSG.2021.3095485

\[17\] Pecenak ZK, Stadler M, Mathiesen P, Fahy K, Kleissl J. Robust design of microgrids using a hybrid minimum investment optimization. Applied Energy 2020;276:115400. doi.org/10.1016/j.apenergy.2020.115400

\[18\] Teichgraeber H, Küpper LE, Brandt AR. Designing reliable future energy systems by iteratively including extreme periods in time-series aggregation. Applied Energy 2021;304:117696. doi.org/10.1016/j.apenergy.2021.117696

\[19\] Hilbers AP, Brayshaw DJ, Gandy A. Reducing climate risk in energy system planning: A posteriori time series aggregation for models with storage. Applied Energy 2023;334:120624. doi.org/10.1016/j.apenergy.2022.120624

\[20\] Brown PR, Cole WJ, Mai T. An interregional optimization approach for time series aggregation in continent-scale electricity system models. Energy 2025;324:135830. doi.org/10.1016/j.energy.2025.135830

\[21\] Teichgraeber H, Brandt AR. Clustering methods to find representative periods for the optimization of energy systems: An initial framework and comparison. Applied Energy 2019;239:1283--1293. doi.org/10.1016/j.apenergy.2019.02.012

\[22\] Kotzur L, Markewitz P, Robinius M, Stolten D. Impact of different time series aggregation methods on optimal energy system design. Renewable Energy 2018;117:474--487. doi.org/10.1016/j.renene.2017.10.017

\[23\] Kotzur L, Markewitz P, Robinius M, Stolten D. Time series aggregation for energy system design: Modeling seasonal storage. Applied Energy 2018;213:123--135. doi.org/10.1016/j.apenergy.2018.01.023

\[24\] Benders JF. Partitioning procedures for solving mixed-variables programming problems. Numerische Mathematik 1962;4:238--252.

\[25\] Geoffrion AM. Generalized Benders decomposition. Journal of Optimization Theory and Applications 1972;10:237--260. https://www.anderson.ucla.edu/faculty_pages/art.geoffrion/home/docs/GBD.pdf

\[26\] Rahmaniani R, Crainic TG, Gendreau M, Rei W. The Benders decomposition algorithm: A literature review. European Journal of Operational Research 2017;259:801--817. doi.org/10.1016/j.ejor.2016.12.005

\[27\] Van Slyke RM, Wets R. L-shaped linear programs with applications to optimal control and stochastic programming. SIAM Journal on Applied Mathematics 1969;17:638--663. doi.org/10.1137/0117061

\[28\] Birge JR, Louveaux FV. A multicut algorithm for two-stage stochastic linear programs. European Journal of Operational Research 1988;34:384--392. doi.org/10.1016/0377-2217(88)90159-2

\[29\] Magnanti TL, Wong RT. Accelerating Benders decomposition: Algorithmic enhancement and model selection criteria. Operations Research 1981;29:464--484.

\[30\] Hooker JN, Ottosson G. Logic-based Benders decomposition. Mathematical Programming 2003;96:33--60. doi.org/10.1007/s10107-003-0375-9

\[31\] Codato G, Fischetti M. Combinatorial Benders' cuts for mixed-integer linear programming. Operations Research 2006. doi.org/10.1287/opre.1060.0286

\[32\] Zeng B, Zhao L. Solving two-stage robust optimization problems using a column-and-constraint generation method. Operations Research Letters 2013;41:457--461. doi.org/10.1016/j.orl.2013.05.003

\[33\] Masternak C, Meunier S, Brisset S, Reinbold V. Microgrid sizing and energy management using Benders decomposition algorithm. Sustainable Energy, Grids and Networks 2024;38:101314. doi.org/10.1016/j.segan.2024.101314

\[34\] Pereira MVF, Pinto LMVG. Stochastic optimization of a multireservoir hydroelectric system: A decomposition approach. Water Resources Research 1985;21:779--792. doi.org/10.1029/WR021i006p00779

\[35\] Constante-Flores GE, Conejo AJ. Security-constrained unit commitment: A decomposition approach embodying Kron reduction. European Journal of Operational Research 2024;319:427--441. doi.org/10.1016/j.ejor.2023.06.013

\[36\] Jabr RA. Robust transmission network expansion planning with uncertain renewable generation and loads. IEEE Transactions on Power Systems 2013;28:4558--4567. doi.org/10.1109/TPWRS.2013.2267058

\[37\] Rockafellar RT, Uryasev S. Optimization of conditional value-at-risk. The Journal of Risk 2000;2(3):21-41. doi.org/10.21314/jor.2000.038

\[38\] Rockafellar R, Uryasev S. Conditional value-at-risk for general loss distributions. Journal of Banking & Finance 2002;26(7):1443-1471. doi.org/10.1016/s0378-4266(02)00271-6

\[39\] Artzner P, Delbaen F, Eber J, Heath D. Coherent Measures of Risk. Mathematical Finance 1999;9(3):203-228. doi.org/10.1111/1467-9965.00068

\[40\] Wiese F, Schlecht I, Bunke W, Gerbaulet C, Hirth L, Jahn M, Kunz F, Lorenz C, Mühlenpfordt J, Reimann J, Schill W. Open Power System Data -- Frictionless data for electricity system modelling. Applied Energy 2019;236:401-409. doi.org/10.1016/j.apenergy.2018.11.097

\[41\] OPEN POWER SYSTEM DATA. Data package time series, version 2020-10-06. 2020. doi.org/10.25832/time_series/2020-10-06

\[42\] Kersting WH. Radial distribution test feeders. IEEE Power Engineering Society Winter Meeting 2001;2:908--912. doi.org/10.1109/PESW.2001.916993

\[43\] EPRI. OpenDSS examples, documentation and IEEE distribution test cases. https://opendss.epri.com/ExamplesDocsandTestCases.html (accessed 17 December 2026).

\[44\] Mostafa HAAM. Zonal Energy Management and Optimization System (ZEMOS) for Smart Grid Applications. PhD thesis, University of Waterloo, 2014, Appendix B, Tables B.1--B.3. https://central.bac-lac.gc.ca/.item?app=Library&id=TC-OWTU-8634&oclc_number=892200163&op=pdf

\[45\] Baran ME, Wu FF. Optimal sizing of capacitors placed on a radial distribution system. IEEE Transactions on Power Delivery 1989;4(1):735--743. doi.org/10.1109/61.19266

\[46\] Coelho FCR. Alocação de geração distribuída em sistemas de distribuição de energia elétrica via metaheurística empírica discreta. PhD thesis, Universidade Federal de Juiz de Fora, 2018, IEEE 123-node test-feeder impedances appendix. https://repositorio.ufjf.br/jspui/bitstream/ufjf/6506/1/franciscocarlosrodriguescoelho.pdf

\[47\] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, reference 100-kW plant cost table. https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

\[48\] National Renewable Energy Laboratory (now National Laboratory of the Rockies). Annual Technology Baseline 2024b: Commercial Battery Storage, Table 1 (2022 USD). https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage (accessed 17 December 2026).

\[49\] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average (12.75 cents/kWh). https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html (accessed 17 December 2026).

\[50\] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/ng_sum_lsum_a_epg0_pcs_dmcf_a.htm

\[51\] Cardoso G, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur L. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059-1069. doi.org/10.1016/j.apenergy.2018.09.185

\[52\] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

\[53\] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011--8023 (in Chinese). doi.org/10.13334/j.0258-8013.pcsee.240835
