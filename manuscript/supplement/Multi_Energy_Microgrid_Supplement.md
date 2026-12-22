# Supplementary material

**Resilience planning of networked multi-energy microgrids with zonal critical load service constraints**

Yuankai Zhang · School of Engineering Science, University of Chinese Academy of Sciences

## Guide to the analyses

| Question | Evidence | Scope |
|:---|:---|:---|
| Can redispatch meet every local limit? | S10–S15, S19–S20 | Historical portfolios, matched policies and the corrected 302-day test |
| How sensitive are the results to priority and the total allowance? | S15, S23, S27 | Probability weights, nine priority assignments and five total allowances |
| What do the economic differences measure? | S16, S21, S24, S28–S29 | Solver precision, conditional valuation, substitution and annual costing |
| Does the same investment withstand other disturbances? | S12–S14, S18, S25, S30 | Independent dispatch checks, duration and balanced AC replay |
| What does screening save? | S17, S22, S26 | Direct solution, decomposition controls and enlarged networks |
| Which comparisons use earlier assumptions? | S1–S9 | Archived ablations, representative-day costs and the active-power pilot |

**Reading the records.** S1–S14 preserve the original data series and historical model settings for traceability. Use S15 for corrected counts wherever the July 2020 observation affects the daily replay. The fitting window is unchanged. In the archived sections, equation numbers, literature references, table labels and file names belong to the original analyses. The reference list at the end belongs to these sections. The main article has its own numbered bibliography. The three-member objective is in cost units (CU). The feeder objectives are annual US dollar benchmarks.

**File keys.** In the matched feeder records, P, E, L and G denote POOL, EQ, PROP and GRAD. These keys are local to the policy files. The historical designs in Tables 3 and 4 of the article have their own definitions in S10. The archive includes a file map and a script for checking the numerical summaries.

## S1. Alternative dual separation and historical comparisons

### S1.1. Feasibility cuts within a decomposition framework

Let e = ε/n denote the common allowance. For fixed capacity vector K, let M_d(K) be the value of the exact minimax dispatch problem on date d, with value +∞ if hard recourse is empty. The capacity projection of the service constraints is the set of all K for which M_d(K) ≤ e for every candidate. A restricted investment master under either Benders or C&CG is a relaxation of this projection. The following construction gives a family of valid inequalities directly from the physical model.

For any selected subset A and scenario s, write the electricity-only and coupled interval deficits as affine expressions a_j − b_jᵀK, indexed by interval and deficit type j, including the zero expression. Their maximum L_As(K) is convex and piecewise affine. Conditional CVaR admits the risk-envelope representation max over θ of Σ_s θ_s L_As(K), where 0 ≤ θ_s ≤ w_s/(1−α) and Σ_s θ_s = 1. This follows by assigning the tail probability mass to the largest losses, including a fractional mass at a tied quantile \[37,38\]. For any fixed choice of one interval expression per scenario and a feasible θ, the following inequality is a necessary service condition:

$$
\sum_s \theta_s (a_{js} - b_{js}^{\top}K) \leq |A|e. \tag{27}
$$

The inequality is global: each affine expression is bounded by the maximum over intervals, and each admissible tail weight vector yields a value no larger than CVaR. Proposition 2 then places the resulting bound below \|A\|M_d(K). At an incumbent K̄, selecting maximizing intervals and optimal tail weights makes Eq. (27) attain the analytical bound for the selected subset. Choosing the most violated subset supplies a supporting cut of the full maximum. Its coefficients require prefix sums of demands, ratings and renewable traces; no dispatch LP is needed. The inequality strengthens the restricted master relative to omitting it, but it does not in general dominate an exact optimal dual cut.

For comparison, if hard recourse is feasible, the fixed-capacity minimax LP gives an optimal dual subgradient g_d at K̄. Weak duality implies M_d(K) ≥ M_d(K̄) + g_dᵀ(K−K̄) on the feasible recourse domain. Thus the exact dual separator adds

$$
M_d(\bar K)+g_d^{\top}(K-\bar K) \leq e. \tag{28}
$$

If the hard recourse is empty, a phase-I LP minimizes a nonnegative common artificial row violation, relaxing inequalities and both signs of equalities while keeping capacity bounds fixed. Its optimum is zero exactly when recourse satisfies the service constraints. A positive phase-I value and its bound-marginal subgradient provide a valid feasibility cut in the same manner, with right-hand side zero. Artificial violations are never used in the final physical dispatch. The implementation uses sensitivity of the lower and upper fixed-capacity bounds, whose sum is a subgradient with respect to K.

A full block introduces the entire recourse polyhedron. The explicit interval facet can be used in direct dual separation or as a pre-solver selection device for primal generation. The original direct-dual experiments are compared using exact calls and certified objectives; the batch variant adds up to four violated cuts in a ranked pass. This is a batch-cut diagnostic rather than a Pareto-optimal cut algorithm.

With exact master solution and a finite candidate set, the block variant terminates after at most one addition per candidate; a date already enforced cannot be certified infeasible at a feasible master solution. A final exact separation of all unenforced dates is necessary and sufficient for finite-set feasibility, and the feasible master incumbent attains the restricted-master lower bound. For the dual variant, each exact or analytical cut preserves the feasible projection; an independently verified feasible incumbent attaining the master lower bound supplies the same certificate within numerical tolerances. We make no claim that the analytical rule universally reduces iterations, that its facets dominate all dual cuts, or that finite-sample feasibility certifies real-world reliability.

## S2. Legacy network scaling and reference economic assumptions

We construct 5-, 10- and 20-member networks with ring and balanced binary-tree (radial) topologies, each with a 4 kW tie rating. The three original regional electricity/renewable templates and synthetic heat profiles are repeated cyclically; for member i, demand and heat are multiplied by 1 + 0.08 sin(1.7i) and renewables by 1 + 0.12 cos(1.3i). The grid limit is 20 kW/member; equipment ratings and scenario multipliers otherwise remain unchanged. The constructed networks test computational scaling and diversity of connectivity, not independent observations of larger physical IES sites.

Each benchmark uses 24 unique historical candidates (one actual day closest to the standardized monthly feature centroid and one day of highest aggregate stressed net demand (0.66L − 0.25R over hours 16--21) per month; the anchor is excluded). The same anchor objective, recourse constraints and candidate set are used for each screened/unscreened pair. All 31 nonempty subsets are used for n = 5; for n = 10 and 20 the subset family contains singletons, connected edge pairs, nonoverlapping blocks of at most four indexed members, and the entire network, with duplicates removed. The reference comparator runs a complete minimax scan at every master iteration. The screening variant evaluates the bound first and skips the complete scan when the bound identifies a failing date.

The legacy single-run computational ablation logs wall time, memory and bound preparation. The controlled C&CG timing experiment is presented in the main manuscript; this comparison isolates the full-scan mechanism.

### S2.1. Annualized investment and representative-day economics

The reference experiment retains the one-day objective for comparability. To evaluate economic planning on a longer horizon, we define an alternative expected annual objective using actual representative days (rather than averaged hourly profiles) \[21,22\]. Within each month of the 359 complete historical days, we choose the actual day closest in Euclidean distance to the centroid of standardized features: aggregate mean and peak electricity demand, mean and peak renewable availability, mean heat demand, and mean electricity minus renewable availability during hours 16--21. The representative day weight ω is the number of complete days in its month multiplied by 365/359; weights sum to 365. Monthly zero-variance features have unit scaling. A synthetic seasonal heat multiplier is 1 + 0.28 cos\[2π(day of year − 15)/365.25\].

For technology k with unit investment c, lifetime T, annual fixed operation and maintenance fraction f, and discount rate δ, the annualized unit charge is

$$
a_{k} = c_{k}\lbrack\frac{\delta}{1 - {(1 + \delta)}^{- T_{k}}} + f_{k}\rbrack \tag{25}
$$

The objective, summed over members i, technologies k, economic representative dates j and normal/outage scenarios s, is

$$
J_{ann} = \sum_{i,k}{a_{k}K_{ik}} + \sum_{j}{\omega_{j}\sum_{s}{\pi_{s}C_{js}^{op}}} \tag{26}
$$

Cᵒᵖ includes gas, electricity purchases, critical/ordinary curtailment, storage throughput and heat rejection at the original tariffs, excluding equipment capacity charges. For CHP, boiler, heat pump, battery and thermal storage respectively, the assumed investments are 5,500, 600, 2,200 CNY/kW of input capacity and 2,500, 500 CNY/kWh; lifetimes are 15, 20, 15, 10 and 20 years, fixed annual O&M fractions 2.5%, 1.5%, 2%, 1.5% and 1%, and δ = 6%. These illustrative values are not site-specific vendor quotations. Both annual designs use the same baseline five-scenario economic distribution and 2/3 kWh member limit on all economic days, without the reference anchor reserve/emissions constraints or the cost-CVaR term. They differ only in which outage set is enforced over all historical days.

The annual feasibility loop starts with the 12 economic days, screens all 359 historical days and adds full outage-feasibility blocks until the complete check passes. To quantify operating-cost aggregation error, both fixed portfolios are separately dispatched on every historical day using the common baseline economic distribution and risk limit; the summed costs are normalized by 365/359. This audit is of fixed portfolios, not a fully reoptimized 359-day economic master. We also reoptimize the extended annual portfolio with all investment costs (and proportional fixed O&M) scaled by 0.75 and 1.25.

### S2.2. Expanded outages and out-of-sample stress tests

The annual-base design uses the four reference outage scenarios. For the annual-extended design, the probabilities of the intact, 2 h, 4 h, 6 h compound and 6 h isolated scenarios are 94%, 2.2%, 1.4%, 0.8% and 0.6%; two additional scenarios have probabilities 0.6% and 0.4%, retaining the 6% total outage probability. The local 8 h outage disconnects member 2 and its incident ties during hours 12--19, with daily load and renewable multipliers of 1.15 and 0.50. The 12 h compound outage interrupts all utility access and the ties crossing {1} and {2,3} during hours 10--21, with daily load/renewable multipliers of 1.20/0.30. In both, the multipliers apply throughout the day to electricity and heat demand and renewable availability. The other scenario attributes follow Table 1.

All three fixed portfolios (original Y, annual-base and annual-extended) are evaluated under identical seasonal heat and three scenario stresses: baseline, extended and extended plus 20% derating of gas input ratings during outage hours. We use 302 chronologically subsequent complete days (2019--2020) and a separate 68-day January--March 2015 hindcast drawn from the OPSD release, applying the original reference scaling factors without refitting. The 2015 Germany series represents DE rather than the later DE--LU bidding zone, so differences include coverage and energy-system changes; it is a non-overlapping seasonal hindcast, not a complete independent year. The constructed heat seasonality, location expansion and scenario probabilities represent designed stress tests, not estimated outage frequencies or observed thermal demand.

## S3. Historical full-scan screening ablation

The coupled lower bound identifies the majority of failures in the original daily reference case, but its exceptions are informative. It detects all 13 failing October dates for the electricity-only-priced design E; nevertheless the design H that relies on the coupled bound alone still violates three October dates. On the chronological test, the coupled screen detects 102 of design F's 103 infeasible days (Fig. 4). For 18 December 2019, the relaxed value is 0.6423 kWh while the exact dispatch value is 0.9100 kWh. The difference arises because the interval relaxation permits the most favorable allowable starting state and boundary supply simultaneously, whereas dispatch must maintain a physically consistent time series. This example motivates the complete check at termination instead of treating a passing screening result as proof of resilience.

The October and year cases insert two dates and attain the same final objective as the complete-scan controls. Table 3 records the number of exact daily minimax checks under these historical algorithms.

**Table 3. Calls to the daily minimax problem**

| **Set** | **Full scan** | **Screen first** | **Days added** | **Objective (CNY)** |
|:-------------|:--------------|--------------:|------------:|----------------:|
| October | 90            |               30 |              2 |            282.3076 |
| Year    | 1,074         |              358 |              2 |            300.4590 |

## S4. Battery sensitivity and chronological preparation

The reference battery price sensitivity exposes substitution between stored energy and dispatchable fuel. When the daily battery charge coefficient falls to 0.50 CNY/kWh, design L installs 115.198 kWh, close to its combined cap; raising that coefficient to 2.00 CNY/kWh nearly eliminates the store (0.080 kWh). Both designs select the same two dates, so this dramatic capacity shift is attributable to the imposed economics rather than a different stress set. Battery aging, depth of discharge and replacement costs \[49\] are therefore essential when translating daily capacity charges into life-cycle investment assumptions.

To examine preparation, we first dispatch a full day for minimum cost with the grid intact under each specified demand and renewable trace. We then freeze actions before outage onset and reoptimize the remaining hours with the realized outage known. The two compound paths share their intact-grid schedule. Capacities and outage constraints stay fixed. We compare the original time-of-use schedule with a flat tariff of 0.75 CNY/kWh applied only to preparation. Under time-of-use pricing, L begins the six-hour outage with a mean charge close to 100%, and all test days pass. With the flat tariff the mean falls to 50%. The member-infeasible count rises from zero under perfect foresight to 302, with a maximum M of 17.737 kWh (Fig. 7). All 302 days still fail when the model favors outage service among intact-grid schedules within 10⁻⁸ CNY of the least-cost objective. This test uses known daily traces and fully informed recourse after onset. It measures the effect of a specified preparation policy under those conditions.

![Figure 7](markdown_v6_assets/supplement/media/Figure_07.png)

Fig. 7. Discrepant French load observation and RTE reference (a); pre-outage state of charge and service under the two intact-grid tariffs (b).

**Table 7. Sensitivity of the year-based design**

| **Confidence** | **Price** | **Added days** | **CHP** | **Battery** | **Failures** | **Max M** |
|:----------|----------:|----------:|----------:|----------:|---------:|----------:|
| 0.80 | 1.00 | 3 | 50.459 | 4.788 | 1 | 2.461 |
| 0.90 | 1.00 | 2 | 52.153 | 4.386 | 1 | 4.840 |
| 0.95 | 1.00 | 2 | 52.585 | 4.990 | 1 | 7.040 |
| 0.90 | 0.50 | 2 | 11.868 | 115.198 | 0 | 0.000 |
| 0.90 | 2.00 | 2 | 54.606 | 0.080 | 1 | 5.332 |

Battery charges are in CNY/kWh and CHP ratings are in kW of fuel input. Each row evaluates M at its own confidence level.

## S5. Legacy full-scan network-scale ablation

Screening achieves the same objective as the complete-scan comparator for all six matched experiments (Table 8). The screening variant requires 24 complete date checks at each size/topology, instead of 48 or 72 (a reduction of 50--66.7%), with the complete scan retained at termination. Final screened master dimensions reach 96,880 variables and 102,100 constraints for the 20-member ring (96,568 and 102,100 for the radial tree), before presolve.

Table 8. Matched computational benchmark (complete scan / screened).

| **n** | **Topology** | **Date checks** | **Elapsed (s)** | **Bound (ms)** | **Peak RSS (MiB)** | **Objective (CNY)** |
|:------|:-------:|:-------:|:----------:|:--------:|:---------:|:------------:|
| 5 | Ring | 48/24 | 1.92/1.48 | 7.7 | 238/224 | 476.02 |
| 5 | Radial | 48/24 | 2.19/1.43 | 7.3 | 234/238 | 476.02 |
| 10 | Ring | 72/24 | 9.23/6.98 | 7.4 | 282/255 | 970.91 |
| 10 | Radial | 72/24 | 7.52/5.36 | 7.3 | 311/343 | 970.92 |
| 20 | Ring | 72/24 | 25.21/19.46 | 15.9 | 434/447 | 1972.06 |
| 20 | Radial | 72/24 | 22.57/18.63 | 15.0 | 517/444 | 1972.06 |

n = number of microgrids; bound time is the screened preparation plus evaluation cost. Full and screened objectives agree within 10⁻⁵ CNY; timings are one run per case.

The six legacy complete-scan ablations record 17.5--34.8% elapsed-time reductions; at 20 members, the ring and radial case differences are 5.75 and 3.94 seconds, respectively. The experiment isolates redundant full scans. The main manuscript reports controlled comparisons against standard decomposition.

![Figure 8](markdown_v6_assets/supplement/media/Figure_08.png)

Fig. 8. Constructed ring and radial topologies, matched elapsed time, minimax-call counts and process peak memory for 5, 10 and 20 members. All comparisons retain the final complete scan.

## S6. Original CNY representative-day investment scenario

In the illustrative annual-cost experiment, extending the outage set shifts the optimal portfolio toward dispatchable CHP rather than battery energy. The optimized CHP input rises from 50.27 to 54.69 kW, battery capacity falls from 9.41 to 6.50 kWh and thermal storage rises from 9.43 to 10.55 kWh. The mechanism is the greater energy and spatial duration of stressed outages: recovered heat and sustained generation complement local thermal flexibility when short-duration electrical storage alone cannot span the interruption. The cost proxy increases by 1.51% (124,787 to 126,665 CNY/year), largely from annualized equipment costs. Figure 9 distinguishes site-level investment from operation; this previous illustrative economy is retained as a sensitivity reference, not a claim about actual procurement cost.

Table 9. Estimated annual cost and full observed-day fixed-portfolio audit.

| **Design** | **Capital + FOM** | **Rep. op.** | **Rep. total** | **359-day op.** | **Audit total** | **Op. error** |
|:-----------|:--------:|:--------:|:--------:|:---------:|:---------:|:-------:|
| Annual-base | 41,644 | 83,143 | 124,787 | 81,214 | 122,858 | +2.38% |
| Annual-extended | 43,636 | 83,029 | 126,665 | 81,149 | 124,785 | +2.32% |

All cost columns are CNY/year; the 359-day operating sum is normalized to 365 days. Op. error = (representative − audited operating cost) / audited operating cost.

Replaying the complete 359 historical days yields operating costs of 81,214 and 81,149 CNY/year respectively. Thus the representative-day estimates overstate operating cost by 2.38% and 2.32%; the fixed-portfolio total annual cost premium becomes 1.57%, close to that estimated by the representative objective. This checks economic aggregation error for the two portfolios, not global optimality over a 365-day detailed operating model.

![Figure 9](markdown_v6_assets/supplement/media/Figure_09.png)

Fig. 9. Representative-day weights, annualized cost components and member-level equipment allocation for the two annual portfolios. Capacities are input-rated for conversion equipment.

Table 10. Annual-extended investment-price sensitivity.

| **CAPEX factor** | **Annual CNY** | **CHP kW** | **GB kW** | **HP kW** | **ES kWh** | **TES kWh** | **Added days** |
|:--------|:----------:|:------:|:------:|:------:|:-------:|:-------:|:--------:|
| 0.75 | 115,686 | 53.43 | 2.89 | 7.53 | 9.90 | 13.78 | 3 |
| 1.00 | 126,665 | 54.69 | 2.74 | 7.43 | 6.50 | 10.55 | 3 |
| 1.25 | 137,530 | 55.12 | 3.28 | 7.28 | 5.33 | 7.04 | 2 |

Each portfolio passes all 359 historical feasibility checks; the common operating cost and outage assumptions are unchanged.

The ±25% investment-price sensitivity shifts the annual objective from 115,686 to 137,530 CNY/year and changes the storage allocation appreciably (battery 9.90 to 5.33 kWh; thermal storage 13.78 to 7.04 kWh). A portfolio with higher conversion capacity and less storage remains optimal at the high-price setting under the prescribed linear cost model. This indicates why the cost assumptions should be documented and sensitivity evaluated, rather than treating a single assumed cost vector as empirically representative.

## S7. Additional seasonal, longer-outage and 2015 stress tests

The effect of thermal demand variation is visible even before adding outage diversity. Applying constructed seasonal heating increases original Y's reference test failures from one to 17, reflecting competing electric heating demand. Reoptimizing with seasonal heat gives one base-distribution violation; extending the prescribed stress set reduces violation frequency from 25 to one on the 302 subsequent days, and from 21 to eight over the non-overlapping 68-day 2015 hindcast (Table 11 and Fig. 10). These within-distribution comparisons show how the set of binding service constraints changes the resulting portfolio; they are not a statistical guarantee about future events.

Table 11. Matched stress replays: exceedance count / maximum member risk (kWh).

| **Test window** | **Stress** | **Original Y** | **Annual-base** | **Annual-extended** |
|:------------|:--------------:|:-----------:|:------------:|:-------------:|
| 2019--20 (302) | Baseline | 17 / 4.84 | 1 / 3.65 | 1 / 3.82 |
| 2019--20 (302) | Extended | 65 / 7.26 | 25 / 5.47 | 1 / 5.72 |
| 2019--20 (302) | Extended + gas80 | 169 / 21.93 | 139 / 21.05 | 109 / 17.05 |
| 2015 (68) | Baseline | 21 / 3.23 | 4 / 1.02 | 1 / 0.80 |
| 2015 (68) | Extended | 50 / 8.71 | 21 / 7.33 | 8 / 3.45 |
| 2015 (68) | Extended + gas80 | 68 / 26.90 | 68 / 25.99 | 64 / 21.99 |

Threshold = 2/3 kWh; all daily recourse problems are feasible, but a budget can be exceeded. Seasonal heating applies to every row.

Frequency and severity describe complementary outcomes. In the chronological extended test, maximum M increases slightly from 5.47 to 5.72 kWh despite the lower exceedance count; in the 2015 extended test, it falls from 7.33 to 3.45 kWh. Gas availability is a substantial remaining vulnerability: with a 20% rating derating in the outage interval, the annual-extended design exceeds the budget on 109 of 302 chronological days and 64 of 68 hindcast days. The case demonstrates that extra outage-duration and spatial-failure scenarios do not provide protection against unplanned fuel constraints. Measured primal residuals in new daily recourse checks are near machine precision and reported simultaneous charging/discharging is zero after any required secondary throughput minimization.

![Figure 10](markdown_v6_assets/supplement/media/Figure_10.png)

Fig. 10. Matched seasonal-heat risk replays for the chronological and non-overlapping 2015 windows; counts and risk magnitude are assessed against the same member budget. Gas80 denotes 80% rating during outage hours.

## S8. Supplementary exact-cut comparison

Table S1. Exact dual-separation diagnostics (24 dates; time omitted).

| Network    | Method            | Exact calls | Iterations | Objective (original CU) |
|---------------|---------------|---------------|---------------|---------------|
| 3/complete | benders           | 341         | 118        | 299.096169              |
| 3/complete | analytic          | 74          | 22         | 299.096169              |
| 3/complete | multicut          | 289         | 17         | 299.096169              |
| 3/complete | interval_multicut | 192         | 17         | 299.096169              |
| 5/radial   | benders           | 607         | 219        | 476.018220              |
| 5/radial   | analytic          | 229         | 63         | 476.018220              |
| 5/radial   | multicut          | 1184        | 56         | 476.018220              |
| 5/radial   | interval_multicut | 1152        | 64         | 476.018220              |

## S9. Archived 1,000-event active-power audit

Of 1,000 fixed-portfolio constructed events, exact active-power recourse identified 41 infeasible events. The pooled necessary bound detected 15 and the enhanced zone/connected-component/thermal bound identified 36 (26 versus five misses). No exact-feasible event can violate a valid necessary condition; the empirical information is detection coverage. The joint 100-event voltage-constrained investments and four-portfolio audit are reported in the main manuscript. An hourly network sensitivity without the documented regulator and capacitor controls produces 17.957 MWh critical ENS at every prescribed battery size in the 36-hour joint event. This case isolates voltage delivery constraints: with the published voltage-control equipment represented, the paired battery-size sweep reveals the separate effect of chronological energy. The no-control case is an equipment-removal sensitivity, not the network model used for the main investment comparison.

## S10. Daily portfolio definitions

**Table S10. Sizing experiments**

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

## S11. Stored daily stress comparisons

**Table S11. Days above the member budget and maximum M (kWh)**

| **Operating condition**  |       **D** |       **F** |      **Y** |    **G** |
|:-------------------------|------------:|------------:|-----------:|---------:|
| Base case                | 157 / 15.16 |  103 / 9.74 |   1 / 4.84 | 1 / 3.41 |
| Pre-outage stores at 50% | 160 / 15.77 | 108 / 10.55 |   1 / 4.84 | 1 / 3.41 |
| No sharing all day       | 160 / 21.87 | 105 / 14.61 |   1 / 7.26 | 1 / 5.11 |
| Outage six hours earlier | 110 / 12.17 |   44 / 7.54 |   0 / 0.00 | 0 / 0.00 |
| Gas inputs derated 20%   | 302 / 22.84 | 264 / 18.33 | 128 / 7.70 | 1 / 4.81 |

Entries are member-infeasible days followed by maximum M in kWh. State locking applies to both stores. Coincident tie-line failures shift with the utility outage.

## S12. Voltage-constrained multi-portfolio audit

**Table S12. Exact voltage-constrained three-hour audit across four portfolios.**

| **Portfolio**    | **Events** | **Infeasible** | **Detected by bound** | **Missed** |
|:-------------------------|:---------|---------:|------------:|-----------:|
| Earlier pilot    | 100        |              4 |                     2 |          2 |
| 1 kWh/kW battery | 100        |             18 |                     7 |         11 |
| 2 kWh/kW battery | 100        |             16 |                     3 |         13 |
| Joint optimum    | 100        |              0 |                     0 |          0 |

The number of missed infeasible events measures how often the relaxed conditions leave a shortage to exact dispatch. Proposition 2 and the feeder extensions establish the validity of analytical rejection for the relevant recourse model.

## S13. Matched feeder investment and resolution transfer

The four restricted masters use identical 100-event candidates, equipment coefficients and normal 72-hour annual cost proxy; each is certified by its corresponding full finite candidate set. The hourly audit of the coarse member plan is distinct from its original coarse certification. All four investments contain CHP only at the base cost assumptions.

| Dispatch resolution | Service requirement | Annual objective (USD) | Total CHP input (kW) | Variables | Rows | Pooled-feasible events at investment resolution | Member-feasible events at investment resolution |
|---|---|---:|---:|---:|---:|---:|---:|
| 3 h | Pooled | 2,828,916.75 | 10,092.63 | 77,944 | 63,291 | 100 | 99 |
| 3 h | Member | 2,829,036.84 | 10,093.69 | 77,944 | 63,312 | 100 | 100 |
| 1 h | Pooled | 2,829,001.60 | 10,093.38 | 233,752 | 189,867 | 100 | 99 |
| 1 h | Member | 2,829,102.44 | 10,094.26 | 233,752 | 189,888 | 100 | 100 |

The hourly service premium is USD 100.84/yr (0.00356%), compared with USD 120.09/yr at the three-hour resolution. The normalized minimum worst-zone ENS for the pooled-only hourly design exceeds one on event 19 (value 1.00714973); pooled recourse is feasible on this event. For both hourly models, all 100 events were audited and the two retained event blocks were sufficient. The pooled audits first checked member feasibility, for which a feasible common dispatch also certifies pooled feasibility by summing budgets. When that stronger test failed, the pooled LP was solved separately. Exact normalized minimax was evaluated for that failing event. This protocol reports a complete feasibility audit, not a full distribution of hourly minimax ratios.

![Figure S13](v9_assets/Figure_S13.png)

Fig. S13. Original three-hour matched pooled-only and member-level feeder investments. (a) Annual objective; (b) member-minus-pooled CHP input change; (c) upper tail of exact minimum maximum zone ENS/budget ratios, sorted separately by portfolio. The corresponding hourly comparison and thermal constraint are shown in main Fig. 12.


## S14. Matched priority-based service experiments

Four investment problems share the same physical equations, investment limits, candidate data, normal-operation proxy and total loss allowance. POOL uses only the collective service constraint. EQ allocates the allowance equally; PROP allocates it proportionally to reference critical demand; GRAD uses weights proportional to reference critical demand multiplied by a relative loss-allowance coefficient. The assignments represent a hypothetical priority policy, fixed by existing member/hub order; they are not the location of surveyed hospitals or measured facility load. The common standard in the following audits is GRAD.

### S14.1. Conditional daily CVaR

The reference critical-load vector (kW) is 4.62819874, 5.76411034, 8.79884929. The total outage-conditioned CVaR allowance is 2 kWh; GRAD uses multipliers 0.50, 0.75, 1.00. All 359 training dates include the economic anchor and 358 candidate dates. All four native plans satisfy their own respective planning standard on those dates. The same independent 302-date window is used for the post-investment audit.

| Policy | Local allowances (kWh) | Objective (CU) | Active candidate blocks | Exact separator calls | Training masked failures | Independent masked failures | Independent pooled failures | Maximum independent GRAD ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| POOL | Collective only | 298.50672041 | 2 | 357 | 7 | 8 | 1 | 4.53889809 |
| EQ | 0.666667, 0.666667, 0.666667 | 300.45901721 | 2 | 356 | 4 | 0 | 1 | 4.24506739 |
| PROP | 0.482326, 0.600705, 0.916969 | 300.42787621 | 3 | 355 | 3 | 0 | 1 | 4.38951195 |
| GRAD | 0.299831, 0.560129, 1.140040 | 300.42092826 | 3 | 355 | 0 | 0 | 1 | 4.51824198 |

The common GRAD minimax separator minimizes the maximum individual CVaR/allowance ratio for the same dispatch. If it exceeds one numerically, an independent pooled minimization checks whether collective feasibility is possible. A masked failure requires pooled feasibility and simultaneous local infeasibility; feasibility uses a ratio tolerance of 5e-6. Means below are the CVaR values of the dispatch returned by the common minimax LP, not separately minimized quantities for each member.

| Policy | Member 1 mean CVaR (Wh) | Member 2 mean CVaR (Wh) | Member 3 mean CVaR (Wh) |
| --- | --- | --- | --- |
| POOL | 12.12890183 | 37.15792892 | 75.62821132 |
| EQ | 7.01794885 | 13.11057513 | 26.68419299 |
| PROP | 4.52784039 | 8.46958121 | 17.23829331 |
| GRAD | 3.28000438 | 8.39322949 | 17.08289326 |

For GRAD, ranked exact block selection yields five active candidate blocks, 376 separator calls, and objective 300.4209282597; energy-balance guidance yields three blocks, 355 calls and the same objective. Already enforced blocks are omitted from the final exact separation pass. All candidates and the anchor are audited after investment. No hardware-speed comparison is made from the concurrent V10 runs.

### S14.2. Hourly feeder matched investment

The 8-zone reference critical power (kW) is 723.0, 453.0, 222.0, 108.0, 168.0, 84.0, 228.0, 108.0. Total critical ENS allowance is 2,512.8 kWh per constructed event. Graded loss multipliers are 0.50, 0.75, 1.00, 0.50, 0.75, 1.00, 0.50, 0.75. All cases retain the original hourly feeder constraints and 72-hour energy linkage. POOL and PROP use the previously certified V9 hourly optima; EQ and GRAD are separately optimized with the two previously identified active events 23 and 19 and exactly verified under their native standards. A restricted-master optimum feasible on the full 100-event candidate set certifies the full finite-set optimum. This is a matched investment comparison rather than a cold-start timing comparison.

| Policy | Local allowances (kWh) | Annual objective (USD) | Native feasible events | Common GRAD failures | Failed event / optimal ratio |
| --- | --- | --- | --- | --- | --- |
| POOL | Collective only | 2829001.60357931 | 100/100 | 1 | 19 / 1.19141508 |
| EQ | 314.1000, 314.1000, 314.1000, 314.1000, 314.1000, 314.1000, 314.1000, 314.1000 | 2829691.21282177 | 100/100 | 2 | 13 / 1.58190345, 19 / 3.19965278 |
| PROP | 867.6000, 543.6000, 266.4000, 129.6000, 201.6000, 100.8000, 273.6000, 129.6000 | 2829102.44173771 | 100/100 | 1 | 19 / 1.32020057 |
| GRAD | 657.1729, 617.6334, 403.5750, 98.1669, 229.0561, 152.7041, 207.2412, 147.2504 | 2829187.14242937 | 100/100 | 0 | None |

The common-budget audit first tests feasibility and evaluates the optimal normalized minimax ratio for failures. A blank ratio in the CSV denotes a certified feasible LP for which exact minimax optimization was unnecessary. Feasibility residuals are retained in the raw files; numerical fallback solves are recorded in the execution logs.

| Zone | POOL CHP input (kW) | EQ CHP input (kW) | PROP CHP input (kW) | GRAD CHP input (kW) |
| --- | --- | --- | --- | --- |
| 1 | 3446.161823 | 3637.955033 | 3542.557853 | 3590.391243 |
| 2 | 2202.285608 | 2267.362446 | 2175.631873 | 2156.235190 |
| 3 | 1106.906817 | 1050.515340 | 1063.230732 | 1028.724967 |
| 4 | 537.926589 | 494.768180 | 534.996298 | 542.908127 |
| 5 | 751.599523 | 775.809731 | 811.814769 | 804.423554 |
| 6 | 433.328115 | 347.509919 | 403.295747 | 390.815681 |
| 7 | 1274.823636 | 1185.167713 | 1222.390414 | 1241.162777 |
| 8 | 340.346600 | 340.346600 | 340.346600 | 340.346600 |

At the assumed base cost coefficients these portfolios contain CHP only. The independent controlled storage experiments in the main text use fixed other capacity combinations to investigate chronology rather than the base investment mix.

### S14.3. Diagnostic redispatch of event 19

Event 19 is the previously limiting type-3 outage. A common dispatch first minimizes the maximum ratio to the graded allowance; a second LP minimizes total critical ENS while retaining that ratio within 1e-7. The first-stage optimum and second-stage zone ENS and hourly traces are recorded in the diagnostic JSON files. Zone 4 has a graded allowance of 98.16690179 kWh; its cumulative ENS in the four redispatches is 116.96, 314.10, 129.60 and 98.17 kWh for POOL, EQ, PROP and GRAD. The GRAD audit and this redispatch use the same installed capacities. Figure 15 illustrates the spatial and temporal results.

### S14.4. Data and verification

The V10 reproduction directory includes the four full daily audits (each 661 records), four hourly candidate-set audits (each 100 records), individual capacity plans, stagewise diagnostics, the source-based computation scripts, and a machine-readable verified summary. The original V9 model and data remain unchanged. Run the verification script after extracting the source package to recalculate the results and assert native feasibility, common failure counts and agreement of the two graded daily optima.

## S15. Load quality control, corrected replay and sensitivity

A deterministic screen identifies a load value only if it exceeds twice both immediately adjacent (contiguous) hourly values. The single flagged record is member 3, 2020-07-07 17:00 UTC; the original record remains stored. Replacement by the neighboring arithmetic mean retains the day, without changing the historical investment window. Previously archived RTE comparisons are retained as a separate cross-source diagnostic, not used as the replacement value.

| Date/hour UTC | Member | Original kW | Previous kW | Next kW | Replacement kW |
| --- | --- | --- | --- | --- | --- |
| 2020-07-07 17 | 3 | 26.83580584 | 8.45293915 | 7.86815637 | 8.16054776 |

All thirteen legacy and policy portfolios were replayed exactly across the same 302 quality-controlled dates (3,926 portfolio-date evaluations). For legacy portfolios, A and M are in kWh; for the four graded-policy comparisons, the reported maximum is the dimensionless optimum common graded-budget ratio.

| Policy group | Design | Pooled fail dates | Member/graded fail dates | Masked dates | Maximum M or ratio |
| --- | --- | --- | --- | --- | --- |
| legacy | D | 142 | 157 | 15 | 15.1563055 |
| legacy | P | 105 | 119 | 14 | 11.4234383 |
| legacy | E | 102 | 127 | 25 | 11.0920088 |
| legacy | H | 90 | 106 | 16 | 10.2085056 |
| legacy | F | 86 | 102 | 16 | 9.7406363 |
| legacy | Y | 0 | 0 | 0 | 0.2027747 |
| legacy | Peak2 | 2 | 13 | 11 | 1.8539925 |
| legacy | Net2 | 0 | 10 | 10 | 1.3162804 |
| legacy | G | 0 | 0 | 0 | 0.0000000 |
| policy | POOL | 0 | 8 | 8 | 1.9759747 |
| policy | EQ | 0 | 0 | 0 | 0.6762969 |
| policy | PROP | 0 | 0 | 0 | 0.0915786 |
| policy | GRAD | 0 | 0 | 0 | 0.0070661 |

Fuel-availability replay and location increments (1.053199 kW CHP per tested location) are archived in local_fuel_summary.json and the associated CSVs. The Y portfolio fails 0 dates at full availability and 128 at 80% fuel availability; the derating-designed G legacy portfolio passes all 302 dates at both availability levels.

Each perturbed case reoptimizes on the historical candidate dates and replays the optimized and fixed reference portfolios on 302 dates. No failures occur for either portfolio under the four tested perturbations.

| Perturbation | Priority multipliers | Allowances kWh | Conditional probability vector | Reoptimized CU | Fixed GRAD max ratio | Reoptimized max ratio |
| --- | --- | --- | --- | --- | --- | --- |
| priority_strict | 0.2500 / 0.6250 / 1.0000 | 0.1707 / 0.5314 / 1.2979 | 0.5000 / 0.3333 / 0.1000 / 0.0667 | 300.424860 | 0.0074479 | 0.0000000 |
| priority_mild | 0.7500 / 0.8750 / 1.0000 | 0.4010 / 0.5826 / 1.0164 | 0.5000 / 0.3333 / 0.1000 / 0.0667 | 300.424294 | 0.0067933 | 0.0453918 |
| compound_half | 0.5000 / 0.7500 / 1.0000 | 0.2998 / 0.5601 / 1.1400 | 0.5500 / 0.3667 / 0.0500 / 0.0333 | 297.107385 | 0.0035330 | 0.3983995 |
| compound_double | 0.5000 / 0.7500 / 1.0000 | 0.2998 / 0.5601 / 1.1400 | 0.4000 / 0.2667 / 0.2000 / 0.1333 | 303.256123 | 0.0105991 | 0.0000000 |

Full capacities, date-level audits and scenario probabilities: work/revision_v11/sens_*.json and sens_*_*.csv.

## S16. Hourly feeder objective numerical resolution

Identical hourly restricted masters are recomputed with HiGHS IPM and crossover, primal and dual feasibility tolerance 10⁻⁹, IPM optimality tolerance 10⁻¹⁰. The dual is reconstructed using all finite variable bounds and constraint multipliers. The table gives original and recomputed objectives, absolute original-to-primal and primal-to-dual gaps, primal residual and stationarity residual. These floating-point diagnostics address numerical resolution under fixed coefficients, not uncertainty in real investment prices.

| Policy | Variables | Rows | Original USD | Recomputed USD | Original minus primal abs. | Primal-dual gap abs. | Primal residual | Stationarity |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| POOL | 233752 | 189867 | 2829001.60357931 | 2829001.60357931 | 7.45e-09 | 0.00e+00 | 6.31e-11 | 4.26e-14 |
| EQ | 233752 | 189888 | 2829691.21282177 | 2829691.21282176 | 7.45e-09 | 4.66e-10 | 4.92e-11 | 5.68e-14 |
| PROP | 233752 | 189888 | 2829102.44173771 | 2829102.44173771 | 6.98e-09 | 0.00e+00 | 4.66e-11 | 7.11e-14 |
| GRAD | 233752 | 189888 | 2829187.14242937 | 2829187.14242936 | 7.45e-09 | 0.00e+00 | 2.62e-10 | 5.68e-14 |

Source: precision_P/EQ/PROP/GRAD.json.

## S17. Enlarged radial networks and direct optimization control

Each larger case uses the same 24 monthly medoid/extreme dates, reference profile replication and deterministic perturbation, radial layout, investment objective and exact member-risk recourse. The direct deterministic equivalent includes all candidate blocks; the generated formulations include only selected blocks plus the anchor. The independent 24-date audit verifies each reported portfolio. Exact calls below count search checks and omit this common final audit. The new runs were not controlled serial timing repetitions; comparison is structural and objective-based.

| Members | Method | Candidate blocks | Search exact calls | Variables | Rows | CU objective |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | ranked | 2 | 27 | 48128 | 51050 | 970.91825926 |
| 10 | physical | 2 | 22 | 48128 | 51050 | 970.91825926 |
| 10 | monolithic | 24 | — | 364796 | 371590 | 970.91825926 |
| 20 | ranked | 2 | 27 | 96568 | 102100 | 1972.06272252 |
| 20 | physical | 2 | 22 | 96568 | 102100 | 1972.06272252 |
| 20 | monolithic | 24 | — | 732016 | 743180 | 1972.06272252 |

Full size, capacity, candidate selection and independent audit records: scale_*.json.

## S18. Held-out constructed-event replay

The original 100 hourly investment events are excluded. From the remaining constructed event pool, three prespecified seeds select disjoint 30-event samples, each with ten events of each of three stress types. Two fixed hourly portfolios POOL and GRAD are independently audited by exact dispatch using the common grade allowance. Time windows may overlap; they are not independent observed disasters.

| Seed | Policy | Events | Graded fail | Physical fail | Pooled fail | Masked fail | Max violating ratio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1101 | GRAD | 30 | 1 | 0 | 1 | 0 | 1.170910 |
| 1101 | POOL | 30 | 1 | 0 | 1 | 0 | 1.333600 |
| 2202 | GRAD | 30 | 0 | 0 | 0 | 0 | — |
| 2202 | POOL | 30 | 0 | 0 | 0 | 0 | — |
| 3303 | GRAD | 30 | 0 | 0 | 0 | 0 | — |
| 3303 | POOL | 30 | 0 | 0 | 0 | 0 | — |

The common failure, event 233 (2019-01-23, type 3), is aggregate inadequacy for both designs. A separate pooled objective dispatch confirms this classification.

| Policy | Min total ENS (kWh) | Total allowance (kWh) | Pooled ratio | Minimax graded ratio | Primal residual |
| --- | --- | --- | --- | --- | --- |
| GRAD | 2932.704348 | 2512.800000 | 1.167106 | 1.170910 | 4.41e-13 |
| POOL | 2937.765591 | 2512.800000 | 1.169120 | 1.333600 | 4.16e-13 |

Source: event_sampling_indices.json (or the archived index file), event_sampling.csv, event_sampling_summary.csv and heldout_diagnostic.json.


## S19. Relocated model settings and secondary results

The following detailed material is retained from the preceding version, with original equation or figure identifiers where preserved for traceability. Policy labels in current results are POOL, EQ, PROP and GRAD; raw filenames retain P/E/L/G. Main-text numbering is independent.

![Figure S19](v11_assets/Figure_05.png)

Fig. S19. Service frequency and severity over the quality-controlled 302-day retrospective window. (a) Pooled-budget and additional member-budget violations; (b) largest observed worst-member risk versus anchor objective. The horizontal line denotes the 2/3 kWh member budget.

![Figure S20](v11_assets/Figure_13.png)

Fig. S20. Controlled service and capacity sensitivities. (a) High-priority allowance and optimized anchor objective difference under three priority vectors; (b) objective under compound probability mass multipliers; (c) maximum optimal normalized service ratios for the fixed reference and reoptimized portfolios under each perturbed definition; (d) installed battery and CHP input capacity in the same 100-event three-hour feeder at full and half annual battery charge. The first three panels use quality-controlled 302-date replay.

The daily counts in Fig. S19 give a second perspective on the distinction. The blue segment comprises days with a violated pooled limit and necessarily a violated member limit; the orange segment identifies the additional local failures. The maximum M plotted against benchmark objective is a separate severity metric. The figure uses the same retrospectively evaluated portfolios as Tables 3 and 4.

These two effects are logically separate. Converting the confidence level changes which scenario probability mass contributes to the risk functional; imposing local budgets changes the admissible allocation of loss within those scenarios. Under the pooled metric, two units of lost energy can be distributed unevenly across the three members without violating the sum limit. The member-level constraint prevents that trade-off but allows ordinary load, imports and local equipment to be scheduled jointly. The relevant test is therefore whether any schedule satisfies all budgets together, not whether a chosen pooled-optimal schedule happens to satisfy them. A feasible pooled solution is a useful lower-cost benchmark, not a substitute for the local allocation test.

The discrepancy on 18 December is instructive. The bound is formed by maximizing over intervals separately within each scenario, granting the largest admissible initial store contribution and boundary import for those intervals. This relaxation does not represent a particular sequence of charging, CHP operation and exchange choices. The exact recourse LP must choose one sequence for the entire day, including the energy used before and after the interruption. In the neighborhood of the service frontier, optimistic boundary and storage bounds can leave a positive gap between analytical and exact risk. Hence the screening statistic has a one-sided interpretation: large deficits can be acted upon directly, whereas borderline capacities require a trajectory-level check. The scatter in Fig. 4(a) illustrates both properties without attributing a false-rejection rate to a necessary inequality.

**Priority intensity and probability weights.** Keeping the total allowance at 2 kWh and conditional confidence at 0.90, the three member multipliers are set to (0.25, 0.625, 1), (0.50, 0.75, 1) and (0.75, 0.875, 1). The high-priority allowances are 0.171, 0.300 and 0.401 kWh; the corresponding optimized objectives are 300.4249, 300.4209 and 300.4243 CU. Each optimized portfolio passes its own 302-date replay. To vary the scenario distribution while retaining the 6% total outage probability, the conditional probability mass of both six-hour compound states is halved or doubled, redistributing the remaining mass between the two shorter states in their original proportions. Reoptimization changes the objective from 297.1074 to 303.2561 CU (reference 300.4209 CU); both portfolios pass the later dates, with respective maximum optimal allowance ratios of 0.398 and 0.000. The fixed reference GRAD portfolio also passes under all four perturbations, with maximum ratios between 0.0035 and 0.0106. The priority and probability experiments therefore probe how local service requirements change capacity decisions over the tested parameter range, rather than comparing only one priority assignment. Fig. S20(a–c) reports these results; Supplement S15 records the full vectors, investments and date-level audits.

**Conversion and storage substitution.** CHP contributes both electrical energy (0.35 kWh per unit of fuel) and recovered heat (0.45 kWh per unit), whereas battery discharge contributes only electricity; heat-pump substitution requires electric input. Under the adopted fuel price, CHP and annual battery charge, CHP can therefore relieve both constraints in a long interruption. This explains the zero-storage base feeder solution as an economic corner, rather than an imposed absence of storage. In the same 100-event three-hour feeder model, halving the annual battery charge changes installed electrical storage from 0 to 1,365.8 kWh and CHP input from 10,093.7 to 9,622.9 kW. The revised portfolio passes all 100 exact three-hour checks (Fig. S20d). The hourly controlled storage experiment (Fig. 9) then isolates the value of retaining charge across midnight, independently of this price-driven investment substitution. Fuel continuity (Fig. 6b) and storage economics act through different physical restrictions; a robust supply strategy must consider both. Earlier confidence, daily battery-price and representative-day investment sensitivities are retained in the supplement, with their original economic bases and original-data replay conventions identified.

**Numerical resolution of objective differences.** The hourly restricted masters for POOL, EQ, PROP, GRAD are rebuilt with primal and dual feasibility tolerances of 10⁻⁹ and an interior-point optimality tolerance of 10⁻¹⁰. Dual objectives are reconstructed from the inequality, equality and finite-bound multipliers. Across the re-solved portfolios, the largest absolute primal–dual objective gap is USD 4.66e-10, the maximum deviation from the original objectives is USD 7.45e-09, and the largest primal and stationarity residuals are 2.62e-10 and 7.11e-14, respectively. The POOL–GRAD difference of USD 185.54 is distinguishable at this numerical scale for the stated linear model and coefficients. This numerical comparison is distinct from sensitivity to the underlying economic assumptions. Supplement S16 details the diagnostics.

**Held-out event sampling.** After excluding the original 100 investment events from the 1,000-event pool, three prespecified seeds (1101, 2202, 3303) draw disjoint sets of 30 events, ten per stress type. The installed hourly POOL and GRAD portfolios are replayed against the common GRAD allowances. Across the three samples, POOL has 1/0/0 local-standard failures and GRAD has 1/0/0; the corresponding masked-failure counts are 0/0/0 and 0/0/0, with 0/0/0 and 0/0/0 physical failures. The common failed event (No. 233, 23 January 2019, type 3) has minimum pooled ENS of 2937.77 and 2932.70 kWh for POOL and GRAD, respectively, both above 2512.80 kWh. Its optimal graded ratio decreases from 1.334 to 1.171. The audit examines different window–type combinations from those used for investment; overlapping calendar windows may share profiles and are not interpreted as independent observed disasters. Supplement S18 records every event and exact dispatch verdict.

**Scale extension and a direct optimization control.** Using the same monthly medoid/extreme-date selection rule, anchor objective, member budgets and radial construction, the larger replicated-profile networks are compared with ranked C&CG and the direct deterministic equivalent: 10 members: ranked/energy-balance exact calls 27/22, blocks 2/2, objectives 970.9183/970.9183 CU; direct deterministic equivalent objective 970.9183 CU with 364,796 variables versus 48,128 in the final screened master; 20 members: ranked/energy-balance exact calls 27/22, blocks 2/2, objectives 1972.0627/1972.0627 CU; direct deterministic equivalent objective 1972.0627 CU with 732,016 variables versus 96,568 in the final screened master. All reported designs satisfy the independent exact 24-candidate audit. For both sizes the energy-balance ordering reduces exact calls by 18.5%. The direct LP imposes every candidate recourse block without screening and serves as an independent optimization control. The new single runs are reported by dimensions, objective and exact calls, separately from the repeated serial timing benchmarks. Supplement S17 provides the complete records.

The important areas in this constructed assignment are zones 1, 4 and 7. The corresponding changes in CHP fuel-input ratings from PROP to GRAD are +47.83, +7.91, +18.77 kW (Fig. 12). The comparison traces the effect of local service standards to the location of dispatchable capacity rather than an aggregate supply increase alone. Equal absolute allowances imply very different service obligations per unit of zone load. Normalizing by reference critical demand separates this load-size effect from the relative priority effect. This is why the investment objective and failure counts have to be interpreted together with the allocation of allowances. Event 19, the limiting 36-hour type-3 interruption in the earlier pooled/member comparison, illustrates the physical implications. For the four installed portfolios, a lexicographic redispatch first minimizes the maximum GRAD budget ratio, then minimizes total critical ENS at that optimum (within a numerical tolerance of 1e-7). The optimal ratios are 1.191, 3.200, 1.320 and 1.000. Zone 4, a small high-priority zone, has only 98.17 kWh of graded allowance; its ENS is 116.96, 314.10, 129.60 and 98.17 kWh across POOL, EQ, PROP and GRAD. An equal absolute allowance of 314.10 kWh permits much greater loss in this area. The GRAD design reduces its loss while other zones can use their respective allowances; the cumulative trajectory shows when the shortfall develops (Fig. 12e–f). This diagnostic measures a common dispatch, not an independent optimization for each zone. The event pool contains deterministic stress trajectories under the declared priority assignment and economic model.

The active-power pilot's enhanced bound detects 36 of 41 infeasible events (87.8%), while the three fixed voltage-constrained portfolios with failures have capture fractions 2/4, 7/18 and 3/16 (50.0%, 38.9% and 18.8%). They refer to different dispatch models and installed capacities. The lower capture in some voltage-constrained designs is consistent with an analytical relaxation that omits electrical delivery restrictions; a capacity vector that satisfies aggregate energy balance may still be unable to deliver it. These fractions are conditional on the particular fixed portfolios, while the validity of a rejection follows from the necessary conditions. A feasible optimized portfolio has no failures to capture.

Figure 9 isolates the chronology mechanism using the recorded hourly SOC and critical ENS. The midnight checkpoints require both stores to be at half charge during the event even if drawing down the store would support critical load. Linking states permits energy to be used at the hour of scarcity and restores the initial charge at the end of the same 72-hour window. The energy capacity determines how restrictive the checkpoint is. In the controlled 36-hour joint event, relaxing it gives a 23.5% reduction at 2 kWh/kW and a reduction of 54.5% at 4 kWh/kW. These are paired replays of prescribed portfolios, not optimized annual storage ratings or differences averaged over the candidate pool.

The primary planning decision is the allocation of protection, not the aggregate amount of loss that the system can tolerate. Equal absolute limits can give small critical-service areas a much weaker standard per unit of demand than larger areas. A graded allowance makes that asymmetry explicit and changes the capacity required near the relevant load. The corrected daily replay isolates this effect from a data artifact; the 123-node model shows its consequences when delivery is restricted by line flows and voltage. In the limiting feeder event, zone 4 incurs 314.10 kWh under equal budgeting versus its 98.17 kWh graded standard. Evaluating only the feeder total would conceal the difference.

The hourly refinement adds a second distinction to aggregate and local energy adequacy: delivery must also be feasible at the temporal scale of the physical restriction. Reoptimizing the eight hub portfolios at hourly resolution improves the heat margin at negligible cost under the assumed coefficients. The same two event blocks govern the coarse and fine masters, but their dispatch polyhedra differ. Consequently, event selection may be performed at coarse resolution while capacity certification retains fine-resolution trajectories. The matched POOL and PROP portfolios show that the location of supply remains important after the temporal infeasibility has been resolved.

At the modeled economic coefficients, CHP provides heat and electricity from the same fuel input and is selected without storage in the base feeder. Halving the battery charge induces a mixed CHP–battery solution in the same three-hour investment problem. The controlled hourly experiment shows why this substitution matters during long events: if stored electrical energy can cross midnight, it can be available at the hours when local generation and transmission are restricted. The total demand, physical delivery limits and fuel availability determine whether that stored energy can relieve the binding service requirement.

The daily risk model uses regional observations, constructed member heat profiles and prescribed probabilities. The feeder combines published topology and ratings with normalized regional profiles, constructed events and balanced-equivalent linear voltage restrictions. The annual cost uses a median normal block and source-based equipment benchmarks combined with stated assumptions. Detailed phase coupling, discrete commitment, tap and protection operation, site-specific weather, outage and fuel data, and full-year life-cycle economics remain important for engineering application. The event set represents deterministic service stresses, not estimated probabilities.

For an energized branch i--j with signed active send P = P⁺ − P⁻ and signed reactive flow Q, a balanced-equivalent linear voltage equation is imposed: v_i − v_j = 2(r_ij P + x_ij Q), where v is squared per-unit voltage and 0.95² ≤ v ≤ 1.05² \[45\]. Equivalent impedances use the published impedance matrices \[46\], averaging self-minus-mutual terms for multiphase codes and scaling by line length and phase count (4.16 kV base); transformer parameters are 1.27% resistance and 2.72% reactance on its own rating. Closed switches have zero modeled impedance. Reactive demand follows each spot-load Q/P ratio; the substation and CHP hubs provide reactive support bounded at 0.60 kvar per kW available grid power and 0.50 kvar per kW available CHP electrical nameplate. One voltage reference is fixed in each energized component, at the substation or a designated island hub. Existing capacitor banks at buses 83, 88, 90 and 92 provide relaxed controllable compensation of 600, 50, 50 and 50 kvar. The four documented regulator locations are represented by continuous squared-voltage offsets in ±0.20, approximating a ±10% tap range; detailed phase coupling, discrete taps, commitment and protection are outside the balanced approximation.

The feeder screening test applies to the whole feeder, each zone and each connected component left by a branch failure. For a group G, its service allowance is the sum of the budgets of the zones it intersects; fuel availability scales CHP and boiler contributions by hour. Summing nodal electric balances cancels internal flows except for nonnegative losses. Dropping these losses, voltage and ramp constraints gives an upper bound on deliverable electricity from grid imports, boundary sends, local conversion and storage. Dividing heat balance by COP gives the coupled deficit, and a thermal-only balance tests mandatory heating. The largest positive electrical or coupled interval deficit must lie below the group's service allowance, and the thermal-only deficit must vanish. These are necessary conditions for exact voltage-constrained recourse. The capture rate depends on the installed portfolio. Each certified violation can be removed by introducing its full recourse block; the finite-set termination argument is the same as in Section 4.4. The four portfolios are assessed by exact three-hour dispatch on the sampled events.

The candidate pool contains 1,000 historical contiguous-window/type pairs. A reproducible, equally spaced set of 100 indices is selected for joint investment. In this experiment, three consecutive hourly powers are averaged in each three-hour slot to preserve energy, with outage transitions on slot boundaries. Storage balance, throughput costs and critical energy are integrated over the slot; the ramp bound is scaled to three hours. The controlled storage sweep instead uses all 72 hourly steps. The investment objective adds the annual equipment cost to normal operating cost in one median 72-hour block, weighted by 365/3. Event blocks enforce service without probabilistic weights. Both C&CG methods optimize the same 100 events and economic block. Ranked C&CG orders events by precomputed aggregate critical net demand plus heat/COP. The energy-balance-guided method first inserts the largest normalized positive bound violation and uses ranked exact separation when needed; both skip already enforced blocks in the exact separation.

The feeder experiments use the same 100 candidate indices, normal-operation cost block and capacity bounds for the ranked and energy-balance-guided methods. A second matched investment comparison replaces the eight zone constraints, each allowing 0.72 h times rated zone load, with their sum as a single feeder-wide ENS budget. All other constraints and costs are preserved. The pooled-only problem is solved by ranked C&CG with a complete exact feasibility pass. The installed pooled and member-level portfolios are then audited on all 100 events by minimizing the maximum ratio of zone ENS to its own budget within the exact three-hour dispatch model. A ratio above one certifies that no common dispatch can meet every zone budget. The comparison isolates the effect of local requirements under the same topology and uncertainty set, independently of screening order. For both designs we keep the 100-event investment set fixed; these are in-sample service certificates rather than a separate probabilistic test.

The 1,000-event audit uses the earlier active-power pilot portfolio and a different physical model, and is reported as a separate diagnostic. The voltage-constrained audit of four fixed portfolios instead uses the 100-event sample and the three-hour discretization. Capture rate is the number of analytically rejected infeasible events divided by the number identified by exact dispatch, and is undefined for an entirely feasible portfolio. The controlled storage sweep is hourly and holds the non-storage rating prescription fixed while changing the battery rating and intermediate SOC constraints. These distinct experiments measure algorithmic screening, service allocation, chronology and investment sensitivity without conflating their denominators.

The hourly investment refinement uses the two previously selected event identifiers to initialize the normal-operation block and event recourse blocks at one-hour resolution. Capacity decisions are reoptimized under the same economic coefficients, service budgets and 72-hour event definitions. The load-proportional member-level (PROP) and pooled-only (POOL) problems are refined separately. HiGHS interior-point optimization solves the restricted masters, and a complete 100-event exact feasibility audit tests the original hourly profiles without crossover, checking the primal row and bound residuals. A member-feasible dispatch also satisfies the pooled budget by summation; if the member test fails for the pooled investment, a separate pooled LP and normalized minimax zone-risk LP are solved. Exact-call counts in Table 6 refer to the three-hour algorithm comparison, not the subsequent hourly audit.

Matched cases use 24 prespecified candidates (one actual day closest to the standardized monthly feature centroid and one day of highest stressed net demand per month; the anchor is excluded) for the three-member complete network and five-member radial topology. The latter uses a 4 kW tie rating and deterministic replicated regional shapes with modest sinusoidal perturbations. The full reference test includes 358 non-anchor days. Each method is repeated three times in fresh serial processes with one solver thread, alternating order across repetitions. Wall time includes master construction and solution, screening and exact separation; the separate audit is excluded and logged independently. Reported times are medians and ranges.

The spatial investment response explains this difference. From PROP to GRAD, member 1 battery energy increases from 0.901 to 1.098 kWh and its CHP input from 12.658 to 12.769 kW. Placing additional electrical storage near the smaller high-priority load reduces reliance on boundary imports during its interruption; allocating a larger per-unit allowance to member 3 changes the competing constraints. The comparison identifies the effect of a specified differentiated service requirement rather than attributing importance to a new kind of equipment. The full date-level risk distributions and the original unfiltered replay are archived in Supplement S15.

## S20. Anchor-day profile and initial risk calibration

![Figure S21](v9_assets/Figure_04.png)

Fig. S21. Anchor-day electrical profiles (a) and pooled risk under the three risk standards (b); gray shading marks the six-hour compound outage.


## S21. Conditional local-loss valuation in event 19

The underlying archived lexicographic common-minimax/total-ENS redispatch gives the following zone-4 losses; the objective values are annual model proxies. Graded allowance: 98.16690179 kWh. The event has no estimated annual occurrence frequency.

| Policy | Annual objective (USD/yr) | Zone 4 ENS (kWh) | Optimal common ratio |
|:---|---:|---:|---:|
| POOL | 2829001.603579 | 116.95752708 | 1.19141508 |
| EQ | 2829691.212822 | 314.10000000 | 3.19965278 |
| PROP | 2829102.441738 | 129.60000001 | 1.32020057 |
| GRAD | 2829187.142429 | 98.16690179 | 1.00000000 |

The POOL–GRAD zone-loss difference is 18.79062529 kWh; the GRAD–POOL annual objective difference is USD 185.53885006. For an assumed event repetition frequency f and an incremental value v (USD/kWh) assigned to this zone-specific loss, the conditional annual value is f × v × 18.79062529 USD. The break-even v at f = 1 is USD 9.8740/kWh. This is not a dual variable, a measured VOLL or a welfare appraisal. In particular, individual-zone losses may change in either direction and the common-minimax redispatch is not the independently minimized pooled-risk schedule. The annual objective itself is a modeled proxy and possible valuation overlap must be checked.

| Illustrative v (USD/kWh) | Conditional avoided zone loss value (USD/event) |
|---:|---:|
| 1 | 18.79 |
| 5 | 93.95 |
| 10 | 187.91 |
| 20 | 375.81 |

## S22. Five-way archived decomposition comparison (24 dates)

The original single-run records use the same candidate set, objective and service requirement within each network. Exact separator calls are compared here; wall times remain in the archived logs and are not used as a controlled speed comparison. The later repeated three-method timings remain in the manuscript. A dual method does not introduce full recourse blocks.

| Members/topology | Configuration | Exact separator calls | Full recourse blocks | Objective (CU) | Audited maximum M (kWh) |
|:---|:---|---:|---:|---:|---:|
| 3/complete | Dual Benders | 341 | — | 299.096169 | 0.666666667 |
| 3/complete | Analytical + dual | 74 | — | 299.096169 | 0.666666667 |
| 3/complete | Chronological C&CG | 42 | 5 | 299.096169 | 0.666666667 |
| 3/complete | Ranked C&CG | 30 | 2 | 299.096169 | 0.666666667 |
| 3/complete | Energy-balance-guided C&CG | 24 | 2 | 299.096169 | 0.666666667 |
| 5/radial | Dual Benders | 607 | — | 476.018220 | 0.666666667 |
| 5/radial | Analytical + dual | 229 | — | 476.018220 | 0.666666667 |
| 5/radial | Chronological C&CG | 36 | 4 | 476.018220 | 0.666666667 |
| 5/radial | Ranked C&CG | 25 | 1 | 476.018220 | 0.666666667 |
| 5/radial | Energy-balance-guided C&CG | 24 | 1 | 476.018220 | 0.666666667 |

## S23. Nine-point fixed-total priority sweep

The parameter path is $(g,(1+g)/2,1)$ with $g\in\{0.10,0.15,0.25,0.35,0.50,0.65,0.75,0.85,1.00\}$. The total daily allowance is 2 kWh and the reference demand, prices, physical constraints, outage probabilities and training/test windows are unchanged. The nine independently optimized portfolios pass exact verification on the training candidate set. In the common-budget replay all nine are tested under the reference priority vector (0.50, 0.75, 1.00), whose allowance vector is (0.29983087, 0.56012878, 1.14004034) kWh. The maximum optimal common minimax ratio is the maximum across 302 days, not a risk value selected from a pooled-optimal dispatch.

| g | Member 1 allowance (kWh) | Objective (CU) | Member 1 CHP (kW) | Member 1 battery (kWh) | Native max ratio | Common max ratio | Common failing dates |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.10 | 0.074457 | 300.43276558 | 12.812505 | 1.478148 | 0.053169 | 0.066017 | 0 |
| 0.15 | 0.108410 | 300.42953012 | 12.812505 | 1.411134 | 0.024570 | 0.029612 | 0 |
| 0.25 | 0.170676 | 300.42486011 | 12.812505 | 1.288242 | 0.000000 | 0.000000 | 0 |
| 0.35 | 0.226405 | 300.42217765 | 12.812505 | 1.178250 | 0.000000 | 0.000000 | 0 |
| 0.50 | 0.299831 | 300.42092826 | 12.769348 | 1.098387 | 0.007066 | 0.007066 | 0 |
| 0.65 | 0.363268 | 300.42299443 | 12.683569 | 1.098387 | 0.031455 | 0.032247 | 0 |
| 0.75 | 0.400974 | 300.42429448 | 12.657755 | 1.061648 | 0.045392 | 0.047214 | 0 |
| 0.85 | 0.435544 | 300.42571129 | 12.657755 | 0.993417 | 0.057822 | 0.060937 | 0 |
| 1.00 | 0.482326 | 300.42787621 | 12.657755 | 0.901085 | 0.074136 | 0.091579 | 0 |


![Fig. S22. Fixed-total priority sweep.](v14_assets/Fig_S22_priority_sweep.png)

Fig. S22. (a) Redistribution of the fixed total allowance; (b) capacity response of the high-priority member; (c) maximum exact minimax ratio under the common reference allowances; (d) observed objective and common-risk trade-off among nine discrete sampled portfolios. One mCU equals 0.001 CU. The nondominated sampled designs ($g=0.35,0.50$) are defined using the two plotted measures and do not establish the continuous Pareto frontier. All 302 dates pass under both native and common allowances at each sampled point. The reference design and the sweep use the same original benchmark objective, not incremental annual investment costs. Exact numeric plans and per-date audit CSVs are included in the new results archive.

## S24. Two-parameter conditional local-loss valuation

Event 19's archived POOL–GRAD zone-4 difference is 18.79062529 kWh, with annual objective premium 185.53885006 USD (S21). Given hypothetical annual repetition $f$ and incremental local loss value $v$, the conditional balance is $18.79062529 f v-185.53885006$ USD/year. The zero level is $v=9.8740/f$ USD/kWh. For example, at 0.5, 1, 2 and 4 events/year the break-even loss values are approximately 19.75, 9.87, 4.94 and 2.47 USD/kWh. The grid is illustrative, not a joint probability distribution and not a measured valuation of critical users' outages. The formula compares only this zone-specific benefit to the annual objective premium; other loss changes and cost-model overlaps must be evaluated in a complete appraisal.

![Fig. S23. Conditional value surface.](v14_assets/Fig_S23_conditional_value.png)

Fig. S23. Conditional annual local value less the modeled annual objective premium as a function of assumed event repetition and incremental value of lost critical energy. The black contour is the break-even threshold.

## S25. Fixed-portfolio duration stress test

The FERC/NERC November 2021 investigation of the February Texas cold-weather event documents firm-load shedding lasting approximately three days (reference 54 in the manuscript). We use that documented time scale to motivate a longer duration sensitivity on the existing IEEE 123-node-derived benchmark. No Texas feeder or hospital load traces enter the optimization.

The source shape is the event-19 profile beginning 9 January 2019 (72 h). All experiments start interruption at zero-based hour 3 and end at hour 3 plus the selected duration, allowing preparation and recovery in the same chronological window. Outside the interruption the unperturbed regional shapes and intact system are used. Within it, load and heat multipliers are 1.15, renewable multiplier is 0.25, fuel availability is 0.60, grid supply is disconnected, and the same preselected inter-zone boundary is failed. The original four portfolios and event allowances are fixed. The exact common minimax LP uses all physical constraints; if its ratio exceeds one, a separate pooled feasibility LP determines collective status. This gives one constructed profile with four durations and four portfolios (16 pairs), not four measured events.

| Duration (h) | Policy | Exact common minimax ratio | Pooled feasibility | Common-local feasibility |
|---:|:---|---:|:---:|:---:|
| 36 | POOL | 0.952726 | Pass | Pass |
| 36 | EQ | 3.154892 | Pass | Fail |
| 36 | PROP | 1.079609 | Pass | Fail |
| 36 | GRAD | 0.750654 | Pass | Pass |
| 48 | POOL | 1.219470 | Pass | Fail |
| 48 | EQ | 4.043289 | Pass | Fail |
| 48 | PROP | 1.381111 | Pass | Fail |
| 48 | GRAD | 0.974772 | Pass | Pass |
| 60 | POOL | 1.779465 | Fail | Fail |
| 60 | EQ | 5.433011 | Fail | Fail |
| 60 | PROP | 1.994616 | Fail | Fail |
| 60 | GRAD | 1.449514 | Fail | Fail |
| 66 | POOL | 1.936773 | Fail | Fail |
| 66 | EQ | 6.107052 | Fail | Fail |
| 66 | PROP | 2.176998 | Fail | Fail |
| 66 | GRAD | 1.564196 | Fail | Fail |


![Fig. S24. Duration-only fixed-portfolio stress test.](v14_assets/Fig_S24_duration_replay.png)

Fig. S24. (a) Exact optimal common graded ratio under the four simulated durations; (b) paired pooled/local feasibility status. All 16 pairs have physically feasible dispatch when the energy-loss service limits are relaxed. Consequently, the failures in this experiment are service-budget failures rather than a hard heat-balance or voltage-model infeasibility. The exact results for each pair and input-construction script are included in the new archive.

## S26. Matched ten-member, 72-candidate decomposition extension

The candidate indices are selected by rounding 72 evenly spaced positions from the sorted non-anchor training list (independent of the optimized capacity). The replicated ten-member radial system, economic anchor, service target and optimization formulation coincide across methods. Ranked separation uses the same fixed stressed net-demand score as the energy-balance-guided method. Independent final exact audits cover all 72 dates; the calls in this table exclude those audits. Single-run elapsed times are archived for provenance, not compared as controlled hardware measurements.

| Method | Exact separator calls | Full blocks | Final master variables | Rows | Objective (CU) | Audited max member CVaR (kWh) |
|:---|---:|---:|---:|---:|---:|---:|
| Chronological | 104 | 8 | 134,492 | 138,470 | 968.161333381 | 0.666666667 |
| Ranked | 72 | 3 | 62,522 | 65,620 | 968.161333381 | 0.666666667 |
| Energy-balance | 70 | 2 | 48,128 | 51,050 | 968.161333381 | 0.666666667 |


![Fig. S25. Matched scale-extension comparison.](v14_assets/Fig_S25_scale72.png)

Fig. S25. Exact separator-call counts, full recourse block counts and final master variables on the identical 72-candidate problem. All three final objectives agree to better than $10^{-7}$ CU, and the full-set audit meets the same 2/3 kWh member-risk target. The guided method reduces final master variables by 64.2% relative to chronological and 23.0% relative to ranked generation. Its reduction in calls against ranked generation is 2.8%. The benefit depends on the master construction and candidate order; all procedures still verify the entire set.

## S27. Daily investment under a common service test

Changing the total allowance has a different effect from changing the shares. We hold the priority multipliers at 0.50, 0.75 and 1.00 and reoptimize the daily investment at five total allowances. For each portfolio, we repeat the 302-day dispatch test twice, first under its own allowances and then under the original 2 kWh allocation. The common test keeps the denominator fixed. Any difference in that column consequently reflects the investment response.

| Total allowance (kWh) | Optimized objective (CU) | Highest ratio under the design limits | Highest ratio under the common 2 kWh allocation | Common failures in 302 days |
|---|---:|---:|---:|---:|
| 1.0 | 302.0951 | 0.000 | 0.000 | 0 |
| 1.5 | 301.2432 | 0.000 | 0.000 | 0 |
| 2.0 | 300.4209 | 0.007 | 0.007 | 0 |
| 2.5 | 299.7071 | 0.206 | 0.257 | 0 |
| 3.0 | 299.0781 | 0.310 | 0.465 | 0 |

All five portfolios meet the common limits on every replay date. Yet the largest ratio rises from less than 0.001 for the two tightest designs to 0.465 at 3 kWh. The objective falls by 3.0170 CU over the range. Counting failures alone would miss the change in the remaining service margin. These results describe the observed replay window. They provide no estimate of the annual probability of interruption.

Values of 0.000 are rounded to three decimals. The two sets of date-level results are recorded separately in the native and common CSV files in the revision_v15 directory.

## S28. Heat demand and the annual charge on CHP

To separate equipment substitution from a change in the selected events, we reoptimize the three-hour PROP master with the original normal block and the two retained stress events, 19 and 23. Each run varies one coefficient and holds all other inputs fixed. The reference case reproduces the 100-event optimum. The perturbed runs test the restricted master only.

| Perturbation | Total CHP fuel input (kW) | Battery (kWh) | Annual benchmark objective (USD) |
|---|---:|---:|---:|
| Reference | 10,093.69 | 0 | 2,829,036.84 |
| Heat demand ×0.50 | 10,093.62 | 0 | 2,832,986.34 |
| Heat demand ×1.50 | 10,094.09 | 0 | 2,825,126.39 |
| CHP capital charge ×0.70 | 10,093.69 | 0 | 2,484,234.46 |
| CHP capital charge ×1.30 | 10,093.69 | 0 | 3,173,839.22 |

The total input rating changes by less than 0.5 kW across the heat cases, although its distribution changes materially. Hub 1 carries 3,579.76 kW at half the thermal demand and 3,400.01 kW at one and a half times that demand. The lower objective at higher heat demand is consistent with a feature of the cost model. Electricity-led CHP operation produces heat that can be rejected at a penalty. More useful heat demand can absorb that output and reduce the rejection charge. The sign of this effect depends on that modelling choice.

## S29. Seasonal operation and capital price vintages

### S29.1. Fixed hourly investments

The original annual operating term uses a single three-day window beginning 9 November 2018. To vary the representation of normal operation, we form 72-hour windows lying wholly within each season. For each season we choose the window closest to the median of total electrical demand minus available renewable energy. A window with weight D/3 represents D calendar days. Each plan keeps its original installed capacities and policy. The operating cost in the last column is for POOL.

| Season | Start | Days | Normal cost over 72 h (USD) |
|---|---|---:|---:|
| DJF | 2018-12-26 | 90 | 16,844.44 |
| MAM | 2019-04-12 | 92 | 13,146.83 |
| JJA | 2019-07-05 | 92 | 11,986.89 |
| SON | 2019-09-23 | 91 | 13,300.77 |

| Policy | Annual equipment (USD) | Seasonal operating term (USD/yr) | Total (USD/yr) | Change (USD/yr) |
|---|---:|---:|---:|---:|
| POOL | 1,149,306.04 | 1,679,557.14 | 2,828,863.18 | -138.42 |
| EQ | 1,149,995.65 | 1,679,557.14 | 2,829,552.79 | -138.42 |
| PROP | 1,149,406.88 | 1,679,557.14 | 2,828,964.02 | -138.42 |
| GRAD | 1,149,491.58 | 1,679,557.14 | 2,829,048.72 | -138.42 |

The seasonal adjustment is common to all four designs at cent precision. The annual benchmark ranking is therefore unchanged. Totals use unrounded inputs.

### S29.2. Repricing fixed portfolios

For a common-year check, the US annual all-items CPI-U values for 2013, 2022 and 2024 are 232.957, 292.655 and 313.689, respectively (main article, Ref. 55). Multiplying each quoted capital cost by the ratio of the 2024 index to the source-year index gives USD 3,905.00/kW of CHP electrical output, USD 230.45/kWh for the pack and USD 104.51/kW for the inverter.

The annual premium is sensitive to the price year. At the baseline optima, the annualized CHP charges for POOL and GRAD are USD 1,149,306.04 and USD 1,149,491.58. These account for the entire difference to the nearest cent. Repricing the CHP component of the two fixed portfolios with the 2013–2024 CPI-U ratio raises the difference to USD 249.84 per year and the corresponding one-event threshold to USD 13.30/kWh. The comparison holds dispatch, installed equipment and all other coefficients fixed. It gives the effect of repricing existing portfolios, with no inference about which portfolio a new optimization would select.

### S29.3. Joint change in annualization and prices

We then reoptimize the three-hour model with all four seasonal windows and the stress constraints for events 19 and 23. We update the CHP, pack and inverter prices and the pack-related throughput charge. The remaining inputs, including the balance-of-system allowance, are held at their benchmark values. This calculation combines changes to temporal sampling and prices. It uses the two retained events and does not certify all 100 candidates.

| Policy | CHP fuel input (kW) | Annual capital (USD) | Total (USD/yr) | Difference from POOL (USD/yr) |
|---|---:|---:|---:|---:|
| POOL | 10,092.63 | 1,547,487.50 | 3,227,044.64 | 0.00 |
| PROP | 10,093.69 | 1,547,649.20 | 3,227,206.34 | 161.70 |
| GRAD | 10,093.98 | 1,547,694.49 | 3,227,251.63 | 206.99 |

Screening and reoptimization in the full 100-event problem use the original benchmark prices throughout the main comparison. The estimates above are sensitivity cases.

## S30. Balanced AC replay and the choice among equivalent schedules

### S30.1. Selection and dispatch

We select event 19, which binds the graded investment, and events 22 and 11, which attain the lowest and highest recorded voltage respectively in the earlier hourly check of pooled capacity under proportional limits. We use the recorded voltage extrema among rows with finite voltages. All three events are replayed for 72 hours under the common graded criterion. These are targeted checks. Their frequency of violations cannot be extrapolated to the remaining events.

We examined how the linear feeder schedules translate into complex branch flows for the 72 hours of each event. For POOL and GRAD, we fixed the bus injections implied by the common graded dispatch and solved each connected radial component by backward and forward sweeps. Series impedances were those of the balanced equivalent. For a regulator we converted the scheduled squared-voltage increment into an ideal tap ratio at the scheduled sending voltage. One reference bus per connected component absorbed the difference between the scheduled and recalculated losses. During islanding we used a hub in that component. We recorded the reference adjustment explicitly.

The first LP minimizes the maximum local fraction of allowance used. The second minimizes total critical energy not served with a tolerance of 10⁻⁷ on that fraction. Splitting active flow into two nonnegative directions permits simultaneous sending in both directions. The linear loss charge then increases without a corresponding increase in net delivery. A third LP minimizes the sum of gross directional transfers, allowing at most 10⁻⁵ kWh above the second optimum. We compare both sets of schedules at the same capacities.

### S30.2. Reference injections and voltage limits

The calculated loss is the sum of series resistance times squared current. The adjustment is the largest absolute active-power change at any reference bus in any hour. Loading is the larger end apparent power divided by the scheduled branch limit. A bus-hour is counted when the voltage is outside 0.95–1.05 p.u. by more than 10⁻⁶ p.u. Values near a limit are shown to six decimals.

| Schedule | Event | Policy | Minimum (p.u.) | Maximum (p.u.) | Outside (bus-h) | Peak adjustment (kW) | Peak loading (%) |
|:---|---:|---|---:|---:|---:|---:|---:|
| Two LPs | 19 | POOL | 0.994108 | 1.010846 | 0 | 315.92 | 16.61 |
| Two LPs | 19 | GRAD | 0.994190 | 1.010340 | 0 | 322.58 | 16.38 |
| Two LPs | 22 | POOL | 0.996954 | 1.013937 | 0 | 346.35 | 23.24 |
| Two LPs | 22 | GRAD | 0.992799 | 1.013231 | 0 | 356.27 | 22.47 |
| Two LPs | 11 | POOL | 0.989443 | 1.017813 | 0 | 358.98 | 17.66 |
| Two LPs | 11 | GRAD | 0.998115 | 1.010595 | 0 | 349.87 | 17.09 |
| Min. transfer | 19 | POOL | 0.949966 | 1.050029 | 203 | 10.85 | 18.14 |
| Min. transfer | 19 | GRAD | 0.994189 | 1.009520 | 0 | 9.20 | 16.17 |
| Min. transfer | 22 | POOL | 0.995426 | 1.015731 | 0 | 10.60 | 18.30 |
| Min. transfer | 22 | GRAD | 0.989534 | 1.010094 | 0 | 10.52 | 18.03 |
| Min. transfer | 11 | POOL | 0.991527 | 1.011039 | 0 | 9.22 | 18.30 |
| Min. transfer | 11 | GRAD | 0.995227 | 1.008588 | 0 | 8.92 | 17.03 |
| Guard band | 19 | POOL | 0.950957 | 1.048932 | 0 | 7.80 | 18.40 |
| Guard band | 19 | GRAD | 0.994120 | 1.008758 | 0 | 9.08 | 16.09 |

The largest active-power correction falls from 358.98 to 10.85 kW when gross transfers break ties. For event 19 the minimum-transfer POOL replay crosses the lower limit by approximately 0.000034 p.u. and the upper limit by 0.000029 p.u. The count records spatial and temporal extent. The voltage magnitudes show how close these excursions are to the prescribed boundary.

### S30.3. Guard band in event 19

For the two event-19 investments we repeat all three scheduling steps using 0.951–1.049 p.u. as the LP limits. We then evaluate the nonlinear voltages against the original 0.95–1.05 p.u. interval. Both schedules remain within that interval. The minimum service ratios are 1.191415 for POOL and 1.000000 for GRAD at six decimals. Peak active adjustments remain 7.80 and 9.08 kW, respectively.

The sweep holds the scheduled reference voltage and absorbs complex-power imbalances at the reference of each component. Source headroom at that reference is unconstrained during the sweep. A three-phase feasibility study would also have to enforce phase loads, explicit generator limits, discrete controls and island operating rules. The hourly records, island adjustments and integrated loss summaries are provided in the AC, slack and pf_summary files.

## References for the archived analyses

\[1\] Panteli M, Mancarella POOL. Influence of extreme weather and climate change on the resilience of power systems: Impacts and possible mitigation strategies. Electric Power Systems Research 2015;127:259--270. https://doi.org/10.1016/j.epsr.2015.06.012

\[2\] Panteli M, Mancarella POOL, Trakas DN, Kyriakides EQ, Hatziargyriou N. Metrics and quantification of operational and infrastructure resilience in power systems. IEEE Transactions on Power Systems 2017. https://doi.org/10.1109/TPWRS.2017.2664141

\[3\] Li Z, Shahidehpour M, Aminifar F, Alabdulwahab A, Al-Turki Y. Networked microgrids for enhancing the power system resilience. Proceedings of the IEEE 2017;105(7). https://doi.org/10.1109/JPROC.2017.2685558

\[4\] Hirsch A, Parag Y, Guerrero J. Microgrids: A review of technologies, key drivers, and outstanding issues. Renewable and Sustainable Energy Reviews 2018;90:402-411. https://doi.org/10.1016/j.rser.2018.03.040

\[5\] Mashayekh S, Stadler M, Cardoso GRAD, Heleno M. A mixed integer linear programming approach for optimal DER portfolio, sizing, and placement in multi-energy microgrids. Applied Energy 2017;187:154-168. https://doi.org/10.1016/j.apenergy.2016.11.020

\[6\] Mashayekh S, Stadler M, Cardoso GRAD, Heleno M, Madathil SC, Nagarajan H, Bent R, Mueller-Stoffels M, Lu X, Wang J. Security-Constrained Design of Isolated Multi-Energy Microgrids. IEEE Transactions on Power Systems 2018;33(3):2452-2462. https://doi.org/10.1109/tpwrs.2017.2748060

\[7\] Wang Z, Hou H, Zhao B, Zhang PROP, Shi Y, Xie C. Risk-averse stochastic capacity planning and P2P trading collaborative optimization for multi-energy microgrids considering carbon emission limitations: An asymmetric Nash bargaining approach. Applied Energy 2024;357:122505. https://doi.org/10.1016/j.apenergy.2023.122505

\[8\] Xu Z, Chen Y, Sang PROP, Qiu H, Wu Z, Ye H. Resilience-oriented planning for microgrid clusters considering P2P energy trading and extreme events. Applied Energy 2025;388:125560. https://doi.org/10.1016/j.apenergy.2025.125560

\[9\] Li T, Guo X. Optimal hydrogen-assisted resilient schedule of networked multi-energy microgrids under flexible responsive load and risk analysis. Energy 2026;345:139938. https://doi.org/10.1016/j.energy.2026.139938

\[10\] Ezzati F, Dong ZS, Lim GRAD, Jiao J. Resilient microgrid planning for socially vulnerable communities. Applied Energy 2026;410:127434. https://doi.org/10.1016/j.apenergy.2026.127434

\[11\] Zhou Y, Zamzam AS, Bernstein A. Networked microgrid topology reconfiguration to promote fairness in proactive load shedding. Electric Power Systems Research 2026;253:112557. https://doi.org/10.1016/j.epsr.2025.112557

\[12\] Shen F, Wu Q, Zhao J, Wei W, Hatziargyriou ND, Liu F. Distributed Risk-Limiting Load Restoration in Unbalanced Distribution Systems With Networked Microgrids. IEEE Transactions on Smart Grid 2020;11(6):4574-4586. https://doi.org/10.1109/tsg.2020.2995099

\[13\] Gholami A, Shekari T, Grijalva S. Proactive Management of Microgrids for Resiliency Enhancement: An Adaptive Robust Approach. IEEE Transactions on Sustainable Energy 2019;10(1):470-480. https://doi.org/10.1109/tste.2017.2740433

\[14\] Nelson J, Johnson NG, Fahy K, Hansen TA. Statistical development of microgrid resilience during islanding operations. Applied Energy 2020;279:115724. https://doi.org/10.1016/j.apenergy.2020.115724

\[15\] Mokhtari A, Heydari Tafreshi AM. Operation of Microgrids Under Uncertainty With Critical Loads. IET Generation, Transmission & Distribution 2026;20(1):e70237. https://doi.org/10.1049/gtd2.70237

\[16\] Cai S, Xie Y, Wu Q, Zhang M, Jin X, Xiang Z. Distributionally robust microgrid formation approach for service restoration under random contingency. IEEE Transactions on Smart Grid 2021;12:4926--4937. https://doi.org/10.1109/TSG.2021.3095485

\[17\] Pecenak ZK, Stadler M, Mathiesen POOL, Fahy K, Kleissl J. Robust design of microgrids using a hybrid minimum investment optimization. Applied Energy 2020;276:115400. https://doi.org/10.1016/j.apenergy.2020.115400

\[18\] Teichgraeber H, Küpper LE, Brandt AR. Designing reliable future energy systems by iteratively including extreme periods in time-series aggregation. Applied Energy 2021;304:117696. https://doi.org/10.1016/j.apenergy.2021.117696

\[19\] Hilbers AP, Brayshaw DJ, Gandy A. Reducing climate risk in energy system planning: A posteriori time series aggregation for models with storage. Applied Energy 2023;334:120624. https://doi.org/10.1016/j.apenergy.2022.120624

\[20\] Brown PR, Cole WJ, Mai T. An interregional optimization approach for time series aggregation in continent-scale electricity system models. Energy 2025;324:135830. https://doi.org/10.1016/j.energy.2025.135830

\[21\] Teichgraeber H, Brandt AR. Clustering methods to find representative periods for the optimization of energy systems: An initial framework and comparison. Applied Energy 2019;239:1283--1293. https://doi.org/10.1016/j.apenergy.2019.02.012

\[22\] Kotzur PROP, Markewitz POOL, Robinius M, Stolten D. Impact of different time series aggregation methods on optimal energy system design. Renewable Energy 2018;117:474--487. https://doi.org/10.1016/j.renene.2017.10.017

\[23\] Kotzur PROP, Markewitz POOL, Robinius M, Stolten D. Time series aggregation for energy system design: Modeling seasonal storage. Applied Energy 2018;213:123--135. https://doi.org/10.1016/j.apenergy.2018.01.023

\[24\] Benders JF. Partitioning procedures for solving mixed-variables programming problems. Numerische Mathematik 1962;4:238--252.

\[25\] Geoffrion AM. Generalized Benders decomposition. Journal of Optimization Theory and Applications 1972;10:237--260. https://doi.org/10.1007/BF00941148

\[26\] Rahmaniani R, Crainic TG, Gendreau M, Rei W. The Benders decomposition algorithm: A literature review. European Journal of Operational Research 2017;259:801--817. https://doi.org/10.1016/j.ejor.2016.12.005

\[27\] Van Slyke RM, Wets R. PROP-shaped linear programs with applications to optimal control and stochastic programming. SIAM Journal on Applied Mathematics 1969;17:638--663. https://doi.org/10.1137/0117061

\[28\] Birge JR, Louveaux FV. A multicut algorithm for two-stage stochastic linear programs. European Journal of Operational Research 1988;34:384--392. https://doi.org/10.1016/0377-2217(88)90159-2

\[29\] Magnanti TL, Wong RT. Accelerating Benders decomposition: Algorithmic enhancement and model selection criteria. Operations Research 1981;29:464--484.

\[30\] Hooker JN, Ottosson GRAD. Logic-based Benders decomposition. Mathematical Programming 2003;96:33--60. https://doi.org/10.1007/s10107-003-0375-9

\[31\] Codato GRAD, Fischetti M. Combinatorial Benders' cuts for mixed-integer linear programming. Operations Research 2006. https://doi.org/10.1287/opre.1060.0286

\[32\] Zeng B, Zhao PROP. Solving two-stage robust optimization problems using a column-and-constraint generation method. Operations Research Letters 2013;41:457--461. https://doi.org/10.1016/j.orl.2013.05.003

\[33\] Masternak C, Meunier S, Brisset S, Reinbold V. Microgrid sizing and energy management using Benders decomposition algorithm. Sustainable Energy, Grids and Networks 2024;38:101314. https://doi.org/10.1016/j.segan.2024.101314

\[34\] Pereira MVF, Pinto LMVG. Stochastic optimization of a multireservoir hydroelectric system: A decomposition approach. Water Resources Research 1985;21:779--792. https://doi.org/10.1029/WR021i006p00779

\[35\] Constante-Flores GE, Conejo AJ. Security-constrained unit commitment: A decomposition approach embodying Kron reduction. European Journal of Operational Research 2024;319:427--441. https://doi.org/10.1016/j.ejor.2023.06.013

\[36\] Jabr RA. Robust transmission network expansion planning with uncertain renewable generation and loads. IEEE Transactions on Power Systems 2013;28:4558--4567. https://doi.org/10.1109/TPWRS.2013.2267058

\[37\] Rockafellar RT, Uryasev S. Optimization of conditional value-at-risk. The Journal of Risk 2000;2(3):21-41. https://doi.org/10.21314/jor.2000.038

\[38\] Rockafellar R, Uryasev S. Conditional value-at-risk for general loss distributions. Journal of Banking & Finance 2002;26(7):1443-1471. https://doi.org/10.1016/s0378-4266(02)00271-6

\[39\] Artzner POOL, Delbaen F, Eber J, Heath D. Coherent Measures of Risk. Mathematical Finance 1999;9(3):203-228. https://doi.org/10.1111/1467-9965.00068

\[40\] Wiese F, Schlecht I, Bunke W, Gerbaulet C, Hirth PROP, Jahn M, Kunz F, Lorenz C, Mühlenpfordt J, Reimann J, Schill W. Open Power System Data -- Frictionless data for electricity system modelling. Applied Energy 2019;236:401-409. https://doi.org/10.1016/j.apenergy.2018.11.097

\[41\] OPEN POWER SYSTEM DATA. Data package time series, version 2020-10-06. 2020. https://doi.org/10.25832/time_series/2020-10-06

\[42\] Kersting WH. Radial distribution test feeders. IEEE Power Engineering Society Winter Meeting 2001;2:908--912. https://doi.org/10.1109/PESW.2001.916993

\[43\] EPRI. OpenDSS examples, documentation and IEEE distribution test cases. https://opendss.epri.com/ExamplesDocsandTestCases.html (accessed 17 December 2026).

\[44\] Mostafa HAAM. Zonal Energy Management and Optimization System (ZEMOS) for Smart Grid Applications. PhD thesis, University of Waterloo, 2014, Appendix B, Tables B.1--B.3. https://central.bac-lac.gc.ca/.item?app=Library&id=TC-OWTU-8634&oclc_number=892200163&op=pdf

\[45\] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, reference 100-kW plant cost table. https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

\[46\] National Renewable Energy Laboratory (now National Laboratory of the Rockies). ATB 2024b: Commercial Battery Storage, Table 1. https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage.

\[47\] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average. https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html

\[48\] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/ng_sum_lsum_a_epg0_pcs_dmcf_a.htm

\[49\] Cardoso GRAD, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur PROP. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059-1069. https://doi.org/10.1016/j.apenergy.2018.09.185

\[50\] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

\[51\] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011--8023 (in Chinese). https://doi.org/10.13334/j.0258-8013.pcsee.240835
