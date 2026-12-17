# Member-level resilience planning of networked multi-energy microgrids by interval-guided constraint generation

Yuankai Zhang

School of Engineering Science, University of Chinese Academy of Sciences, Beijing, China

## Abstract

Collective service metrics may obscure local energy shortages in networked multi-energy microgrids. This study combines outage-conditioned member risk with a physics-informed interval oracle for column-and-constraint generation (C&CG). The oracle derives valid capacity inequalities from coupled electricity--heat balances, boundary transfers and storage energy, enabling insertion of a violated recourse block before exact separation. In a 302-day retrospective test, member-oriented planning eliminates ten pooled-feasible but locally infeasible days at a 0.54% benchmark objective increment. For 358 historical candidates, interval-guided C&CG attains the identical certified objective using two recourse blocks and 358 exact separator calls, compared with five blocks and 391 calls under pre-ranked C&CG. A 123-node feeder-derived extension incorporates reactive balance, linearized voltage limits, branch losses and linked 72-hour storage states. Matched three-hour-step investment optimization over 100 constructed events yields a common annual objective of 2.829 million USD with 103 and 98 exact separator calls for ranked and interval-guided generation, respectively. A multi-portfolio audit characterizes the variation in interval-bound detection. These findings connect local service requirements, physical scarcity and computational block selection within a finite-scenario planning framework.

**Keywords:** Networked multi-energy microgrids; resilience planning; conditional value-at-risk; energy-balance feasibility cuts; column-and-constraint generation; distribution network

## 1. Introduction

Reliability during conventional contingencies and resilience during prolonged extreme events are related but distinct design objectives. A resilience assessment must account for the depth and duration of service degradation, rather than only the occurrence of an interruption \[1,2\]. For networked multi-energy microgrids, the consequences of a utility failure depend on the coupled local electric and thermal balances. Combined heat and power (CHP) provides electricity and recovered heat simultaneously; when this capacity is scarce, electrically driven heating competes with critical demand. An unavailable tie line can isolate a member from otherwise sufficient aggregate supply. Thus identical total installed capacities may produce very different service outcomes depending on their locations, storage states and the chronology of an extreme event.

Networked microgrids have been explicitly studied as distributed resources for resilience under extreme events \[3\]. Existing multi-energy planning studies jointly optimize equipment portfolios and operating schedules \[4,5,6\], including risk-sensitive trading, carbon restrictions and extreme events \[7,8,9\]. Studies of vulnerable communities and fairness in proactive load shedding \[10,11\] support the need to examine who receives service, not just how much demand is served. However, the equity objective of a restoration schedule differs from the investment question addressed here: whether, at fixed proposed capacities, a single physically consistent recourse schedule can satisfy every member's risk allowance. The distinction matters because a pooled CVaR budget can be met by transferring a risk burden to an isolated member.

The preparation and restoration literature also shows why the time and spatial extent of an interruption cannot be abstracted away \[12,13,14,15,16\]. Distributionally robust restoration addresses uncertainty in line failure distributions \[16\], whereas our finite historical experiment holds prescribed scenario weights fixed. This is a deliberate scope boundary rather than a claim that the present formulation resolves distributional ambiguity. Conditioning on an outage is important for numerical interpretation: a conditional 10% tail with a 6% outage probability occupies only 0.6% of the unconditional distribution. Consequently nominally identical confidence levels can imply substantially different service requirements.

A second gap concerns the enforcement of stress periods. Time-series aggregation and extreme-period enrichment reduce operational representation \[17,18,19,20,21,22\], and linked storage states preserve interperiod flexibility \[23\]. Decomposition separates the investment problem from recourse \[24,25,26,27\]; multicut and Pareto-oriented variants strengthen dual separation \[28,29\], while logic-based and combinatorial cuts extend the framework \[30,31\]. Primal C&CG introduces an entire recourse block \[32,33\], and energy-system applications demonstrate the value of decomposition \[33,34,35,36\]. The unresolved question addressed here is how a physical lower bound can identify a violated service constraint before dispatch, and how this information affects block selection relative to a competitive data-ranked separator.

The study makes three contributions. First, it formulates member service under a common feasible dispatch and separates probability calibration from the distribution of protection across members. Second, it derives global capacity inequalities from coupled interval energy deficits and integrates the resulting oracle into primal C&CG, with matched chronological and pre-ranked controls. Third, it extends the deterministic member-level service question to a public 123-node feeder-derived network with reactive balance, voltage limits and continuous 72-hour operation, jointly enforcing 100 constructed events. The two test tiers distinguish probabilistic service calibration from chronological engineering stress constraints.

## 2. Calibrating critical-load service

### 2.1. Probability space and loss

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

The two calibrations have identical feasible sets whenever the zero-normal-loss premise holds throughout the relevant domain. The reference experiments therefore record normal-scenario losses as well as objective values; the former verifies the premise at the reported designs.

### 2.2. A common dispatch for all members

The total service allowance ε is divided equally among n members (n = 3 in the reference system). Monotonicity, positive homogeneity and subadditivity apply under the same conditional distribution \[39\]. Local budgets therefore imply a collective upper bound; in Eq. (5) the reference example uses n = 3.

$$
R_{\alpha}\left( \sum_{i}U_{i};w \right) \leq \sum_{i}R_{\alpha}(U_{i};w) \leq \sum_{i}\varepsilon_{i} = \varepsilon \tag{5}
$$

The converse need not hold. Fix capacities K and let the daily recourse set include the joint dispatch of every outage scenario (four in the reference distribution). Define the smallest attainable worst-member risk as

$$
M_{d}(K) = \min_{x \in X_{d}(K)}\max_{i}R_{\alpha}(U_{i}(x);w) \tag{6a}
$$

The value is infinite for empty recourse. With equal budgets, a dispatch meets all contracts if and only if M is at most ε/n (ε/3 for the reference system). One common upper bound on the member CVaRs with a separate threshold and excess vector for each member enforces mutually compatible transfers. Positive unequal budgets can instead be handled by minimizing the maximum ratio of member risk to its budget.

Minimizing the pooled loss risk over exactly the same recourse set gives the collective feasibility measure.

$$
A_{d}(K) = \min_{x \in X_{d}(K)}R_{\alpha}\left( \sum_{i}U_{i}(x);w \right) \tag{6b}
$$

Equation (5) implies that M ≤ ε/n entails A ≤ ε; for the reference n = 3. When A ≤ ε and M \> ε/n, a dispatch can satisfy the pooled budget, but every dispatch violates at least one member budget. Both minima are infinite if the recourse set is empty.

## 3. Capacity and dispatch model

### 3.1. Electricity and heat

Each member invests in CHP and gas boiler input capacities, heat pump electrical input capacity, and electrical and thermal storage energy capacities. Renewable profiles are exogenous. Members exchange electricity over lossless links and meet their own heat requirements. Figure 1 illustrates the conversion paths.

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

All physical variables other than signed exchanges are nonnegative, and the explicit curtailment bounds prevent either class of unsupplied electricity from exceeding its associated demand. The grid and tie availability indicators specify the equipment that remains connected, while the gas factor λ represents the permitted fraction of rated fuel input. The reference experiment uses λ = 1 or 0.8 during the interruption. The heat demand is enforced as a hard balance rather than as an additional compensated curtailment term; therefore a design that cannot meet heat demand has no feasible recourse even if it supplies the critical electrical budget. The reference network is a lossless active-power transport abstraction. Section 5.4 separately introduces lossy branch flows, ramping and consecutive-day storage.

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

These inequalities describe static preparedness at the scheduled operating point. The emergency feasibility checks allow use of that capacity without requiring a second reserve margin during the event. They do not simulate frequency response.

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

The anchor set includes all five scenarios, member risk limits, reserve requirements and an expected emissions cap of 350/3 kg per member. Emission factors are 0.202 kg/kWh of gas input and 0.92 kg/kWh of electricity purchased. Each added date imposes only a service-feasibility constraint under the four outage scenarios. Those checks have no emissions cap. Holding the anchor-day objective fixed isolates the incremental cost of requiring service over a larger date set. The synthetic charges do not represent an annualized project valuation.

## 4. Screening dates by energy balance

### 4.1. A coupled lower bound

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

A unit of CHP fuel provides 0.35 units of electricity and 0.45 units of recovered heat. If the latter displaces heat-pump output at a COP of three, it releases an additional 0.15 units of electricity, giving the coupled coefficient 0.50. This equivalent electricity credit is an upper bound because excess heat can be rejected, and in a boiler-rich design heat may not compete strongly for electricity. The electrical-only and coupled relaxations therefore capture different bottlenecks. Maximizing over intervals retains the strongest single necessary deficit without counting the same unserved electricity multiple times.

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

The maximum-import and storage bounds deliberately discard several intertemporal and network restrictions. A positive exceedance is consequently a certificate of impossibility, whereas a passing bound is not a certificate of feasibility. Restricting the subset family reduces enumeration effort without invalidating the resulting inequalities. Sections 4.4 and 5.3 interpret these inequalities as cuts and compare them directly against optimization-based separation.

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

With exact master solution and a finite candidate set, the block variant terminates after at most one addition per candidate; a date already enforced cannot be certified infeasible at a feasible master solution. A final exact separation of all unenforced dates is necessary and sufficient for finite-set feasibility, and the feasible master incumbent attains the restricted-master lower bound. For the dual variant, each exact or analytical cut preserves the feasible projection; an independently verified feasible incumbent attaining the master lower bound supplies the same certificate within numerical tolerances. We make no claim that the analytical rule universally reduces iterations, that its facets dominate all dual cuts, or that finite-sample feasibility certifies real-world reliability.

## 5. Case study

### 5.1. Public profiles, synthetic loads, and outages

Hourly electricity demand, solar generation, and onshore wind generation come from the 2020-10-06 release of Open Power System Data (OPSD) \[40,41\]. Members 1 through 3 receive profiles for the Germany--Luxembourg bidding zone, Spain, and France. Nine factors scale the 1 October 2019 profiles to mean electricity demands of 6, 7, and 8 kW, solar peaks of 9, 7, and 5 kW, and wind peaks of 2, 2.5, and 3 kW. The same factors apply throughout. Fig. 3a shows demand and renewable availability on the anchor day. The observations supply the temporal patterns. Demand levels, tie-line ratings, and heat demand are specified for the synthetic network.

$$
H_{it}^{0} = 4.8 + 0.6(i - 1) + 1.6e^{- ((t - 7)/3)^{2}} + 1.2e^{- ((t - 20)/3)^{2}} \tag{25}
$$

Here i starts at one and t is the UTC hour from 0 to 23. The baseline heat profile repeats daily. Table 1 lists the scenarios. The load multiplier applies to both electricity and heat, and the load and renewable multipliers apply throughout the day. Grid and tie-line failures apply only in their stated hours. Scenario probabilities are prescribed weights.

**Table 1. Joint scenarios and unconditional probabilities**

| **Scenario** | **Probability** | **Hours, UTC** | **PV/wind** | **Load** | **Links** |
|:-----------------|----------:|:-------------|---------:|---------:|:-----------|
| Normal | 0.940 | None | 1.00 | 1.00 | Available |
| Short | 0.030 | 18--19 | 0.85 | 1.00 | Available |
| Intermediate | 0.020 | 17--20 | 0.55 | 1.05 | Available |
| Compound | 0.006 | 16--21 | 0.25 | 1.10 | Available |
| Compound with isolation | 0.004 | 16--21 | 0.25 | 1.10 | Down |

The hour endpoints are inclusive. Conditional weights for the four outage scenarios are 1/2, 1/3, 1/10, and 1/15.

CHP, boiler and heat pump input capacities are capped at 45, 25 and 12 kW per member; each store is capped at 40 kWh. The daily reference uses the original numerical tariff and capacity coefficients as a benchmark cost scale (CU), with no currency conversion or market-price inference. The equipment charges are 1.80, 0.35 and 0.60 CU/kW and 1.00 and 0.30 CU/kWh, respectively. Grid energy costs 0.75 CU/kWh in hours 08--16, 1.00 in 17--21 and 0.45 otherwise. Supplement S2 records the original economic assumptions; the feeder investment is reported separately in USD.

### 5.2. Time windows, comparisons, and solution

The historical window spans 1 November 2018 to 31 October 2019. It contains 359 complete UTC days, including the anchor. The subsequent window contains 302 complete days from 1 November 2019 to 31 August 2020. A negative or missing hourly observation in any of the nine fields excludes the entire day, removing six days in the first window and three in the second. All sizing dates come from the historical window. The year-based analysis followed the initial October replay, so the experiment is a retrospective chronological assessment.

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

### 5.3. C&CG controls and measurement protocol

The primary controls share identical anchor objective, service constraints, capacity bounds and candidate sets. Sequential C&CG inserts the first violating full recourse block in chronological order. Ranked C&CG applies the same separator in descending prespecified aggregate stressed net demand (0.66L − 0.25R over hours 16--21). Interval-guided C&CG inserts the maximally violated bound-certified date before exact separation; when no bound violates, it uses chronological exact separation. All three execute a complete exact terminating pass and undergo a separate independent final minimax audit. The direct and batched dual-cut experiments are reported in Supplement S1.

Matched cases use 24 prespecified candidates (one actual day closest to the standardized monthly feature centroid and one day of highest stressed net demand per month; the anchor is excluded) for the three-member complete network and five-member radial topology. The latter uses a 4 kW tie rating and deterministic replicated regional shapes with modest sinusoidal perturbations. The full reference test includes 358 non-anchor days. Each method is repeated three times in fresh serial processes with one solver thread, alternating order across repetitions. Wall time includes master construction and solution, screening and exact separation; the separate audit is excluded and logged independently. Reported times are medians and ranges.

### 5.4. Voltage-constrained feeder and consecutive-event investment

The second tier uses the published IEEE 123-node feeder topology \[42,43\] and phase-specific spot-load ratings reproduced by Mostafa \[44\]. Contracting regulator aliases and removing three no-load open-tie terminal stubs gives 123 buses and 122 branches. The 85 loaded buses represent 3,490 kW of rated load. Normalized regional OPSD observations scale the published bus loads and renewable shapes; heat demand and local renewable installation are constructed profiles. Eight hubs are selected using rated-load-weighted farthest-site placement, allocating each bus to its closest hub.

Each hub contains the five capacity options in Section 3 and local heat balance; each bus has electrical and reactive balance and critical/ordinary curtailment. Active sends in either direction incur nonnegative linear loss fractions ℓ = 0.008 times the line length in kft (0.0127 for the transformer). Branch ratings are assumed to be 1,500 kVA per listed phase and 150 kVA for the transformer. A conservative linear apparent-flow envelope \|Q\| + P⁺ + P⁻ ≤ rating imposes simultaneous P/Q capacity. CHP fuel ramps are bounded by 50% of rating per hour.

For an energized branch i--j with signed active send P = P⁺ − P⁻ and signed reactive flow Q, a balanced-equivalent linear voltage equation is imposed: v_i − v_j = 2(r_ij P + x_ij Q), where v is squared per-unit voltage and 0.95² ≤ v ≤ 1.05² \[45\]. Equivalent impedances use the published impedance matrices \[46\], averaging self-minus-mutual terms for multiphase codes and scaling by line length and phase count (4.16 kV base); transformer parameters are 1.27% resistance and 2.72% reactance on its own rating. Closed switches have zero modeled impedance. Reactive demand follows each spot-load Q/P ratio; the substation and CHP hubs provide reactive support bounded at 0.60 kvar per kW available grid power and 0.50 kvar per kW available CHP electrical nameplate. One voltage reference is fixed in each energized component, at the substation or a designated island hub. Existing capacitor banks at buses 83, 88, 90 and 92 provide relaxed controllable compensation of 600, 50, 50 and 50 kvar. The four documented regulator locations are represented by continuous squared-voltage offsets in ±0.20, approximating a ±10% tap range; detailed phase coupling, discrete taps, commitment and protection are outside the balanced approximation.

Every candidate contains 72 contiguous hours and the linked state conditions of Section 3.2. The constructed stress types impose 30 h, 48 h and 36 h joint grid-and-tie interruptions, with corresponding fuel fractions 0.85, 0.70 and 0.60, demand multipliers 1.10, 1.20 and 1.15, and renewable multipliers 0.35, 0.20 and 0.25 during the interruption. The joint event opens a prespecified inter-zone boundary. Because serially correlated constructed events carry no estimated frequencies, a probabilistic CVaR would assign unsupported tail weights. We instead impose a deterministic per-zone critical-energy budget equal to 0.72 h times rated zone demand for each event, preserving the member-level service question. Heat balance remains mandatory.

The finite event pool comprises 1,000 historical contiguous-window/type pairs. A reproducible equally spaced 100-index subset is fully enforced in the joint investment problem at a three-hour dispatch interval. Each slot averages its three consecutive hourly powers; multiplying power by three hours preserves energy, and all outage transitions coincide with slot boundaries. The storage efficiency/state balance, throughput costs and critical-energy budget scale by the slot duration; the ramp constraint is scaled to three hours. The installed-storage mechanism sweep uses the full hourly 72-step model. The annual objective sums annualized equipment and operating cost in one median normal 72-hour block weighted by 365/3; extreme-event blocks enforce service feasibility without assigned probabilities. Both ranked and interval-guided C&CG use the same event subset, normal block and investment cost. The ranked control orders all events by precomputed aggregate critical net demand plus heat/COP; both methods skip already enforced blocks in exact separation. Interval selection uses the largest normalized positive bound violation, followed by ranked exact separation when necessary.

The annual equipment charge combines capital recovery at 6% and fixed O&M. Conversion costs use the EPA CHP 100-kW plant benchmark (2,900 USD/kW electricity output multiplied by 0.35 to obtain an input rating) \[47\]. NREL ATB 2024b provides the 2-hour battery pack cost of 215 USD/kWh and inverter cost of 97.5 USD/kW, with inverter-to-storage ratio 1.67 \[48\]. Installed battery cost adds an assumed 110 USD/kWh balance-of-system component; boiler, heat pump and thermal store input costs are assumed to be 110, 400 USD/kW and 45 USD/kWh. Electricity and gas use EIA 2024 commercial averages of 0.1275 USD/kWh and 10.07 USD per thousand cubic feet (assumed 1,036 Btu/cf) \[49,50\].

A charge/discharge throughput penalty of 215/(2 × 0.8 × 4,000) = 0.03359 USD/kWh approximates battery cycling wear \[51\]. Thermal throughput costs 0.003 USD/kWh; critical and ordinary energy shortfall penalties are 10 and 0.5 USD/kWh. Equipment lifetimes are 20, 20, 15, 12 and 20 years and fixed O&M fractions are 2.5%, 1.5%, 2%, 1.5% and 1%, respectively. These inputs define a source-anchored planning scenario, with component vintages and assumed prices reported for reproducibility.

In the feeder extension the interval oracle relaxes nonnegative losses, voltage limits, coupled dispatch and ramping. It evaluates the whole feeder, each zone and connected components created by branch outages, using capacity bounds on boundary imports. A group that intersects a zone is allocated that zone's entire service allowance. Thermal-only deficits also identify impossibility of the hard heat balance. Hour-specific fuel availability scales CHP and boiler contributions. These are necessary conditions for exact voltage-constrained recourse: validity is portfolio-independent, whereas the detected fraction of infeasible events depends on installed equipment. The multi-portfolio audit uses exact three-hour-step dispatch for every sampled event. For connected groups G, the maximum of the electrical and heat-coupled positive interval deficits must not exceed the sum of the budgets of the intersected zones; the thermal-only deficit must vanish. Summing the nodal electric balances cancels internal flow except for nonnegative losses, which can be discarded to obtain an upper bound on deliverable electricity. Each boundary send and grid import is bounded by its available rating; storage output is bounded by both discharge power times interval duration and available state range. Substituting the heat balance divided by COP yields the coupled deficit. These inequalities remain necessary under any additional voltage, reactive-power or ramp restrictions on the same recourse. A positive margin identifies a violated event; inserting its full recourse block excludes the incumbent and preserves all feasible capacities. Since each block is introduced at most once, the finite candidate set ensures termination whenever a feasible capacity vector exists and each master and exact check is solved.

## 6. Results

### 6.1. Equal confidence levels can specify different service

The choice of probability space has a large effect on the practical service guarantee, even when the investment cost changes little. Under 6% outage probability, the unconditional confidence level that represents the conditional 90% tail is 99.4%. At the anchor, no risk constraint, uncalibrated all-scenario 90% CVaR, and conditional mean each give an objective of 278.0545 CU and conditional pooled risk of 5.3013 kWh. Conditioning isolates the event tail instead of averaging it with favorable intact operation: imposing the conditional member budget lowers pooled risk to 2 kWh for only 0.2888 CU additional anchor cost. The calibrated all-scenario formulation reproduces that result. At 2% outage probability the uncalibrated 90% formulation admits 29.6184 kWh on the conditional scale (Fig. 3). The intact-scenario critical losses are zero at all seven tested probability-weight solutions, although this observed property is not proof of equivalence across all feasible designs.

The allocation of that risk across members is a different issue from probability calibration. A pooled allowance of 2 kWh permits an optimal allocation with a worst-member risk of 0.9501 kWh, exceeding the equal share of 2/3 kWh. Individual budgets raise the objective from only 278.3248 to 278.3433 CU because the feasible dispatch can reallocate some capacity or energy. Other pooled-optimal dispatches may allocate losses differently; the relevant question is therefore the exact minimax check, not the distribution of a particular optimal dispatch.

![Figure 3](markdown_v6_assets/main/media/Figure_03.png)

Fig. 3. Anchor-day electrical profiles (a) and pooled risk under the three risk standards (b); gray shading marks the six-hour compound outage.

### 6.2. Physical localization by interval energy balance

The lower bound detects 102 of design F's 103 infeasible days (Fig. 4). On 18 December 2019, the relaxed value is 0.6423 kWh and the exact dispatch value is 0.9100 kWh. The interval calculation permits the most favorable allowable starting state and boundary supply simultaneously; exact dispatch must maintain state and network consistency. The difference identifies the complementary roles of physical separation and the complete exact check.

![Figure 4](markdown_v6_assets/main/media/Figure_04.png)

Fig. 4. Analytical lower bound versus exact risk for design F (a); monthly member-infeasible days over November 2019--August 2020 (b).

### 6.3. Service at the same number of planning dates

The reference benchmark reveals a seasonal mismatch in the stress periods. Extending one-day design D to October design F raises the anchor objective by 1.42%; 102 of 103 subsequent failing days occur between November and March, compared with 157 total violations for D. Year-based design Y has one subsequent failing day. Selecting the two dates of highest system peak or net demand (Peak2 and Net2) produces 14 and 11 subsequent failures and 16 and five historical failures, respectively. Aggregate peaks miss joint conditions of constrained local production, heating demand and disconnected ties that determine member risk.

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

The equal-date comparison isolates date selection from the number of enforced periods. Across 302 test days the economically dispatched pooled risk R and minimum pooled risk A agree within 10⁻⁸ kWh for all portfolios. Net2 meets the pooled budget on ten days for which no common dispatch satisfies every member contract; Y removes all ten mismatches with the same two added dates and a 1.6283 CU (0.54%) anchor-objective increment. Both have one above-pool-budget day; maximum M is 4.8395 kWh for Y and 4.8190 kWh for Net2. The reduction in violation frequency and the intensity of the most severe event describe distinct service dimensions.

### 6.4. Shortfall location and matched capacity additions

The service shortfall concentrates in the disconnected member. All ten Net2 pooled-feasible/member-infeasible days have their active interval bound at member 2 during the compound tie-loss event. On 22 January 2020, its net critical demand during hours 16--21 is 33.171 kWh. The local CHP and battery can supply no more than 30.318 and 0.896 kWh respectively, even in the favorable interval relaxation. The resulting 1.957 kWh physical deficit contributes 1.304 kWh after scenario-tail weighting, close to the exact 1.316 kWh member risk. Design Y's risk is 0.106 kWh on the same date (Fig. 5). This explains why reserve electricity elsewhere cannot repair the loss when boundary imports are unavailable.

A controlled siting intervention reinforces the mechanism. Adding exactly 1.053 kW CHP input at member 2 reduces Net2 failures from 11 to one; the same addition at members 1 or 3 leaves all 11. The respective anchor objectives (300.6120, 300.6243 and 300.6787 CU) are close. Member 3's addition nevertheless lowers the maximum M to 4.5732 kWh. This contrasting effect shows why equipment location and the chosen service metric should be reported together: allocation can improve the frequency of acceptable service or the worst shortfall, and those outcomes need not coincide.

![Figure 5](markdown_v6_assets/main/media/Figure_05.png)

Fig. 5. Ten pooled-feasible/member-infeasible dates for Net2 and matched Y risks (a); cumulative critical net demand and local supply upper bound for member 2 on 22 January 2020 (b).

![Figure 6](markdown_v6_assets/main/media/Figure_06.png)

Fig. 6. Equal CHP increments at alternative sites (a); member-infeasible days at rated gas availability and with 20% fuel derating (b).

### 6.5. A discrepant load observation and fuel availability

Y's only violation occurs on 7 July 2020. At 17:00 UTC the OPSD series records French load of 158,000 MW. The adjacent readings are 49,768 and 46,325 MW. After applying the fixed scale and the six-hour outage multiplier, member 3's critical demand is 17.712 kW for that hour. Available renewables, CHP, and battery can contribute at most 0.772, 8.415, and 1.265 kW, respectively. With tie lines unavailable, the remaining shortfall is about 7.259 kWh. The scenario contributes about 4.840 kWh to the member's conditional risk bound.

The final RTE series records 49,353 and 49,063 MW at 17:00 and 17:30 UTC \[52\]. Replacing the single original observation with their mean of 49,208 MW or the adjacent-hour mean of 48,046.5 MW reduces M for Y on that day to zero. The primary analysis retains the original OPSD measurement. Differences in aggregation may contribute to disagreement between the two series. The replacement quantifies sensitivity to the observation.

The main physical vulnerability exposed by the daily model is common fuel dependence. When gas input is derated by 20% during the outage, Y's violation count rises from one to 128 because both electrical generation and recovered heating fall simultaneously. Planning against the same derating increases CHP input from 52.153 to 65.119 kW and the anchor objective by 7.72%, leaving one failing test day. Removing all sharing raises Y's maximum M from 4.840 to 7.259 kWh. The experiment distinguishes equipment rating from actual fuel availability: fuel continuity and on-site inventory are important planning dimensions during correlated interruptions \[53\]. The supplementary battery-price and seasonal/fuel sensitivities further isolate the substitution between dispatchable heat and electricity storage.

Table 5. Days above the member budget and maximum M (kWh)

| **Operating condition**  |       **D** |       **F** |      **Y** |    **G** |
|:-------------------------|------------:|------------:|-----------:|---------:|
| Base case                | 157 / 15.16 |  103 / 9.74 |   1 / 4.84 | 1 / 3.41 |
| Pre-outage stores at 50% | 160 / 15.77 | 108 / 10.55 |   1 / 4.84 | 1 / 3.41 |
| No sharing all day       | 160 / 21.87 | 105 / 14.61 |   1 / 7.26 | 1 / 5.11 |
| Outage six hours earlier | 110 / 12.17 |   44 / 7.54 |   0 / 0.00 | 0 / 0.00 |
| Gas inputs derated 20%   | 302 / 22.84 | 264 / 18.33 | 128 / 7.70 | 1 / 4.81 |

Entries are member-infeasible days followed by maximum M in kWh. State locking applies to both stores. Coincident tie-line failures shift with the utility outage.

### 6.6. Block selection under matched C&CG controls

Table 6 compares matched C&CG variants on the reference problems. The interval oracle admits an inexpensive search over all dates before any exact dispatch; an equivalent block can carry more recourse information into the master than one individual capacity-space facet.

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

The full 358-date instance isolates block selection: sequential C&CG adds 27 blocks and invokes 1,222 exact separators, whereas the interval-guided method identifies 24 and 15 January immediately and reaches the certified objective of 300.4590 CU using two blocks and 358 calls. Pre-ranked C&CG reaches the same objective with five blocks and 391 calls. The interval oracle therefore concentrates the investment master on the dates that define the service frontier.

The median 358-date separation and master times are 7.04 s for ranked C&CG (6.91--8.60 s) and 5.70 s for interval-guided C&CG (5.53--5.93 s). Figure 7 and Table 6 show the measured timing and scale dependence. The active block counts and objective agree across repetitions.

### 6.7. Joint event-constrained feeder investment

The matched 100-event investment problems attain a common annual-cost proxy of 2,829,037 USD. The ranked controller selects 2 event blocks and requires 103 exact separations; the interval controller selects 2 blocks and requires 98 exact separations. Event constraints determine the capacity feasible region, while the normal economic block determines the annual operating proxy. A positive relaxed deficit identifies an event that can be enforced without solving its exact recourse.

Table 7. Matched 123-node voltage-constrained investment.

| **Method** | **Exact calls** | **Blocks** | **Variables** | **Rows** | **Annual USD** |
|:---------------|:--------|-------:|-----------:|-----------:|--------------:|
| Ranked     | 103             |          2 |        77,944 |   63,312 |   2,829,036.84 |
| Interval   | 98              |          2 |        77,944 |   63,312 |   2,829,036.84 |

100 constructed 72-hour events (24 three-hour slots) have identical hard service requirements; terminates when all unenforced events satisfy exact recourse. Operating cost represents the weighted normal block.

The interval-selected portfolio installs 10,093.7 kW CHP input, 0.0 kW boiler input, 0.0 kW heat-pump input, 0.0 kWh battery and 0.0 kWh thermal storage. The CHP heat recovery substitutes for electrically driven heating, while gas and storage costs determine the relative attractiveness of conversion and stored energy. The synchronized voltage and energy constraints evaluate local scarcity within the modeled network.

Halving only the annualized battery capacity charge, with the throughput wear penalty and all other costs unchanged, yields 1,365.8 kWh battery energy and 9,622.9 kW CHP input at an annual objective of 2,812,698.96 USD under the perturbed coefficient. The two retained binding event blocks give a lower bound, and independent exact recourse checks pass all 100 events. Storage therefore substitutes for 470.8 kW of CHP when its relative investment charge falls; the base zero-storage solution reflects the cost and heat-recovery substitution under the specified coefficients.

In the full hourly model, four controlled portfolios share 85% of the earlier pilot CHP rating, 0.4 kW/kW boiler input and 0.5 kWh/kW thermal storage, with battery energy swept over 0, 1, 2 and 4 kWh per kW rated load. Under the 36-hour joint event, critical ENS (MWh; daily checkpoint → linked) is 0: 15.10 → 15.10, 1: 14.17 → 12.62, 2: 13.24 → 10.13, 4: 11.38 → 5.18. The linked trajectories gain progressively more flexibility as installed energy grows. Without battery energy, the additional midpoint constraints do not alter the critical ENS; with storage, the benefit increases as pre-event energy can be transferred across stressed midnights. The regulator and capacitor controls permit network voltage support, while storage supplies chronological active energy. Voltage limits apply to both variants.

![Figure 8](markdown_v6_assets/main/media/Figure_08.png)

Fig. 8. Feeder-derived event-constrained planning. (a) 123-bus topology and eight energy hubs; (b) matched investment convergence; (c) exact separation and selected blocks; (d) voltage distribution in exact feasible audits; (e) critical ENS across prescribed storage levels in the 36-hour joint interruption; (f) missed infeasibility across fixed portfolios.

The earlier 1,000-event active-power audit of the pilot portfolio identifies 41 failures; pooled interval bounds recognize 15 and the zone/connected-component plus heat extension recognizes 36, reducing missed infeasibility from 26 to five. In the new voltage-constrained 100-event audit, the same necessary conditions are tested on four portfolios, including the jointly optimized design. The detected fraction varies with installed equipment and network constraints (Table 8).

Table 8. Exact voltage-constrained three-hour audit across four portfolios.

| **Portfolio**    | **Events** | **Infeasible** | **Detected by bound** | **Missed** |
|:-------------------------|:---------|---------:|------------:|-----------:|
| Earlier pilot    | 100        |              4 |                     2 |          2 |
| 1 kWh/kW battery | 100        |             18 |                     7 |         11 |
| 2 kWh/kW battery | 100        |             16 |                     3 |         13 |
| Joint optimum    | 100        |              0 |                     0 |          0 |

Analytical rejection follows from the necessary conditions of Proposition 2 and the feeder heat/connected-cut extensions. A passing bound is not a feasibility certificate. The discriminating statistic is the number of exact infeasible events missed by the relaxation.

## 7. Discussion and conclusions

Member-level service contracts reveal local energy insufficiency that a pooled criterion can conceal. Coupled electricity--heat interval inequalities identify the physical location and duration of the relevant shortage and provide a global feasibility separation device. Embedding this information in C&CG concentrates the restricted master on a small set of service-defining events. The 302-day retrospective comparison shows how a targeted locational investment reduces member violations at a modest benchmark cost increment.

The 358-date comparison with chronological C&CG reduces the number of blocks from 27 to two; against pre-ranked C&CG, the exact-call reduction is 8.4%, illustrating the dependence on candidate order. The three-hour-step 100-event voltage-constrained experiment enforces a distinct chronological engineering service budget and attains a common investment objective. The multi-portfolio audit distinguishes the validity of the interval inequalities from their portfolio-dependent detection fraction. The installed-storage sweep identifies the flexibility provided by cross-midnight energy carryover.

The scope is finite-scenario planning. Regional time-series proxies and published feeder ratings define the load study; feeder-level telemetry would permit site-specific calibration. The network model uses a balanced-equivalent linear voltage representation, assumed reactive capability, linear losses and continuous equipment operation. Three-phase nonlinear flow, protection and discrete commitment remain extensions; actual extreme-event probabilities and component-specific fuel/storage aging require local data. The 100-event optimization certifies the three-hour representation; sub-slot dispatch variations require hourly verification. The annual benchmark uses a normal operating proxy and source-anchored and assumed investment inputs. The evidence supports a reproducible finite-sample planning certificate under the stated network, cost and scenario assumptions.

### Data and code availability

The replication archive includes the reference model, all clean timing repetitions, exact and interval-guided separation scripts, scenario indices, hourly voltage model, three-hour event optimization, and impedances, jointly optimized portfolios, exact multi-portfolio outcomes, storage sweep and editable figures. Supplementary Material gives the dual-cut derivation, legacy full-scan/economic ablations and additional stress tests.

### Declaration of generative AI assistance

Generative AI assisted with language editing, figure preparation, and computational implementation and execution. Reproducible scripts, raw outputs and sources are provided for independent verification. The author is responsible for independently reviewing the model, results and manuscript and for reporting AI assistance in accordance with the target journal policy.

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
