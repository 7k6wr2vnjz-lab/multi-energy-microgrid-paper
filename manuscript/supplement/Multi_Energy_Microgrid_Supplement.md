# Supplementary material: Resilience planning for critical-service areas in interconnected multi-energy microgrids

Yuankai Zhang

School of Engineering Science, University of Chinese Academy of Sciences, Beijing, China

**Version note.** Sections S1–S14 retain the earlier raw-data analyses and archival labels for traceability. The quality-controlled 302-date replay and new numerical experiments are reported in S15–S18 below and supersede raw-data replay counts in the main manuscript. Training data were unchanged.

This supplement provides the dual-cut formulation, original daily reference ablations (including legacy full-scan, CNY representative-day economics, battery price and seasonal stress tests), and the previous 1,000-event active-power audit. Vars, objectives and scenario assumptions follow the explicitly labeled reference model; equation, figure and table identifiers of preserved V5 material are archival identifiers, not main-paper cross-references.

Supporting analyses and reproducibility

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

### S2. Legacy network scaling and reference economic assumptions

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

### S3. Historical full-scan screening ablation

The coupled lower bound identifies the majority of failures in the original daily reference case, but its exceptions are informative. It detects all 13 failing October dates for the electricity-only-priced design E; nevertheless the design H that relies on the coupled bound alone still violates three October dates. On the chronological test, the coupled screen detects 102 of design F's 103 infeasible days (Fig. 4). For 18 December 2019, the relaxed value is 0.6423 kWh while the exact dispatch value is 0.9100 kWh. The difference arises because the interval relaxation permits the most favorable allowable starting state and boundary supply simultaneously, whereas dispatch must maintain a physically consistent time series. This example motivates the complete check at termination instead of treating a passing screening result as proof of resilience.

The October and year cases insert two dates and attain the same final objective as the complete-scan controls. Table 3 records the number of exact daily minimax checks under these historical algorithms.

**Table 3. Calls to the daily minimax problem**

| **Set** | **Full scan** | **Screen first** | **Days added** | **Objective (CNY)** |
|:-------------|:--------------|--------------:|------------:|----------------:|
| October | 90            |               30 |              2 |            282.3076 |
| Year    | 1,074         |              358 |              2 |            300.4590 |

### S4. Battery sensitivity and chronological preparation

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

### S5. Legacy full-scan network-scale ablation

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

### S6. Original CNY representative-day investment scenario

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

### S7. Additional seasonal, longer-outage and 2015 stress tests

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

### S8. Supplementary exact-cut comparison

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

### S9. Archived 1,000-event active-power audit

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

Four investment problems share the same physical equations, investment limits, candidate data, normal-operation proxy and total loss allowance. P uses only the collective service constraint. E allocates the allowance equally; L allocates it proportionally to reference critical demand; G uses weights proportional to reference critical demand multiplied by a relative loss-allowance coefficient. The assignments represent a hypothetical priority policy, fixed by existing member/hub order; they are not the location of surveyed hospitals or measured facility load. The common standard in the following audits is G.

### S14.1. Conditional daily CVaR

The reference critical-load vector (kW) is 4.62819874, 5.76411034, 8.79884929. The total outage-conditioned CVaR allowance is 2 kWh; G uses multipliers 0.50, 0.75, 1.00. All 359 training dates include the economic anchor and 358 candidate dates. All four native plans satisfy their own respective planning standard on those dates. The same independent 302-date window is used for the post-investment audit.

| Policy | Local allowances (kWh) | Objective (CU) | Active candidate blocks | Exact separator calls | Training masked failures | Independent masked failures | Independent pooled failures | Maximum independent G ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | Collective only | 298.50672041 | 2 | 357 | 7 | 8 | 1 | 4.53889809 |
| E | 0.666667, 0.666667, 0.666667 | 300.45901721 | 2 | 356 | 4 | 0 | 1 | 4.24506739 |
| L | 0.482326, 0.600705, 0.916969 | 300.42787621 | 3 | 355 | 3 | 0 | 1 | 4.38951195 |
| G | 0.299831, 0.560129, 1.140040 | 300.42092826 | 3 | 355 | 0 | 0 | 1 | 4.51824198 |

The common G minimax separator minimizes the maximum individual CVaR/allowance ratio for the same dispatch. If it exceeds one numerically, an independent pooled minimization checks whether collective feasibility is possible. A masked failure requires pooled feasibility and simultaneous local infeasibility; feasibility uses a ratio tolerance of 5e-6. Means below are the CVaR values of the dispatch returned by the common minimax LP, not separately minimized quantities for each member.

| Policy | Member 1 mean CVaR (Wh) | Member 2 mean CVaR (Wh) | Member 3 mean CVaR (Wh) |
| --- | --- | --- | --- |
| P | 12.12890183 | 37.15792892 | 75.62821132 |
| E | 7.01794885 | 13.11057513 | 26.68419299 |
| L | 4.52784039 | 8.46958121 | 17.23829331 |
| G | 3.28000438 | 8.39322949 | 17.08289326 |

For G, ranked exact block selection yields five active candidate blocks, 376 separator calls, and objective 300.4209282597; energy-balance guidance yields three blocks, 355 calls and the same objective. Already enforced blocks are omitted from the final exact separation pass. All candidates and the anchor are audited after investment. No hardware-speed comparison is made from the concurrent V10 runs.

### S14.2. Hourly feeder matched investment

The 8-zone reference critical power (kW) is 723.0, 453.0, 222.0, 108.0, 168.0, 84.0, 228.0, 108.0. Total critical ENS allowance is 2,512.8 kWh per constructed event. Graded loss multipliers are 0.50, 0.75, 1.00, 0.50, 0.75, 1.00, 0.50, 0.75. All cases retain the original hourly feeder constraints and 72-hour energy linkage. P and L use the previously certified V9 hourly optima; E and G are separately optimized with the two previously identified active events 23 and 19 and exactly verified under their native standards. A restricted-master optimum feasible on the full 100-event candidate set certifies the full finite-set optimum. This is a matched investment comparison rather than a cold-start timing comparison.

| Policy | Local allowances (kWh) | Annual objective (USD) | Native feasible events | Common G failures | Failed event / optimal ratio |
| --- | --- | --- | --- | --- | --- |
| P | Collective only | 2829001.60357931 | 100/100 | 1 | 19 / 1.19141508 |
| E | 314.1000, 314.1000, 314.1000, 314.1000, 314.1000, 314.1000, 314.1000, 314.1000 | 2829691.21282177 | 100/100 | 2 | 13 / 1.58190345, 19 / 3.19965278 |
| L | 867.6000, 543.6000, 266.4000, 129.6000, 201.6000, 100.8000, 273.6000, 129.6000 | 2829102.44173771 | 100/100 | 1 | 19 / 1.32020057 |
| G | 657.1729, 617.6334, 403.5750, 98.1669, 229.0561, 152.7041, 207.2412, 147.2504 | 2829187.14242937 | 100/100 | 0 | None |

The common-budget audit first tests feasibility and evaluates the optimal normalized minimax ratio for failures. A blank ratio in the CSV denotes a certified feasible LP for which exact minimax optimization was unnecessary. Feasibility residuals are retained in the raw files; numerical fallback solves are recorded in the execution logs.

| Zone | P CHP input (kW) | E CHP input (kW) | L CHP input (kW) | G CHP input (kW) |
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

Event 19 is the previously limiting type-3 outage. A common dispatch first minimizes the maximum ratio to the graded allowance; a second LP minimizes total critical ENS while retaining that ratio within 1e-7. The first-stage optimum and second-stage zone ENS and hourly traces are recorded in the diagnostic JSON files. Zone 4 has a graded allowance of 98.16690179 kWh; its cumulative ENS in the four redispatches is 116.96, 314.10, 129.60 and 98.17 kWh for P, E, L and G. The G audit and this redispatch use the same installed capacities. Figure 15 illustrates the spatial and temporal results.

### S14.4. Data and verification

The V10 reproduction directory includes the four full daily audits (each 661 records), four hourly candidate-set audits (each 100 records), individual capacity plans, stagewise diagnostics, the source-based computation scripts, and a machine-readable verified summary. The original V9 model and data remain unchanged. Run the verification script after extracting the source package to recalculate the results and assert native feasibility, common failure counts and agreement of the two graded daily optima.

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

\[45\] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, reference 100-kW plant cost table. https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

\[46\] National Renewable Energy Laboratory (now National Laboratory of the Rockies). ATB 2024b: Commercial Battery Storage, Table 1. https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage.

\[47\] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average. https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html

\[48\] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/ng_sum_lsum_a_epg0_pcs_dmcf_a.htm

\[49\] Cardoso G, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur L. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059-1069. https://doi.org/10.1016/j.apenergy.2018.09.185

\[50\] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

\[51\] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011--8023 (in Chinese). https://doi.org/10.13334/j.0258-8013.pcsee.240835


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
| policy | P | 0 | 8 | 8 | 1.9759747 |
| policy | E | 0 | 0 | 0 | 0.6762969 |
| policy | L | 0 | 0 | 0 | 0.0915786 |
| policy | G | 0 | 0 | 0 | 0.0070661 |

Fuel-availability replay and location increments (1.053199 kW CHP per tested location) are archived in local_fuel_summary.json and the associated CSVs. The Y portfolio fails 0 dates at full availability and 128 at 80% fuel availability; the derating-designed G legacy portfolio passes all 302 dates at both availability levels.

Each perturbed case reoptimizes on the historical candidate dates and replays the optimized and fixed reference portfolios on 302 dates. No failures occur for either portfolio under the four tested perturbations.

| Perturbation | Priority multipliers | Allowances kWh | Conditional probability vector | Reoptimized CU | Fixed G max ratio | Reoptimized max ratio |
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
| P | 233752 | 189867 | 2829001.60357931 | 2829001.60357931 | 7.45e-09 | 0.00e+00 | 6.31e-11 | 4.26e-14 |
| E | 233752 | 189888 | 2829691.21282177 | 2829691.21282176 | 7.45e-09 | 4.66e-10 | 4.92e-11 | 5.68e-14 |
| L | 233752 | 189888 | 2829102.44173771 | 2829102.44173771 | 6.98e-09 | 0.00e+00 | 4.66e-11 | 7.11e-14 |
| G | 233752 | 189888 | 2829187.14242937 | 2829187.14242936 | 7.45e-09 | 0.00e+00 | 2.62e-10 | 5.68e-14 |

Source: precision_P/E/L/G.json.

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

The original 100 hourly investment events are excluded. From the remaining constructed event pool, three prespecified seeds select disjoint 30-event samples, each with ten events of each of three stress types. Two fixed hourly portfolios P and G are independently audited by exact dispatch using the common grade allowance. Time windows may overlap; they are not independent observed disasters.

| Seed | Policy | Events | Graded fail | Physical fail | Pooled fail | Masked fail | Max violating ratio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1101 | G | 30 | 1 | 0 | 1 | 0 | 1.170910 |
| 1101 | P | 30 | 1 | 0 | 1 | 0 | 1.333600 |
| 2202 | G | 30 | 0 | 0 | 0 | 0 | — |
| 2202 | P | 30 | 0 | 0 | 0 | 0 | — |
| 3303 | G | 30 | 0 | 0 | 0 | 0 | — |
| 3303 | P | 30 | 0 | 0 | 0 | 0 | — |

The common failure, event 233 (2019-01-23, type 3), is aggregate inadequacy for both designs. A separate pooled objective dispatch confirms this classification.

| Policy | Min total ENS (kWh) | Total allowance (kWh) | Pooled ratio | Minimax graded ratio | Primal residual |
| --- | --- | --- | --- | --- | --- |
| G | 2932.704348 | 2512.800000 | 1.167106 | 1.170910 | 4.41e-13 |
| P | 2937.765591 | 2512.800000 | 1.169120 | 1.333600 | 4.16e-13 |

Source: event_sampling_indices.json (or the archived index file), event_sampling.csv, event_sampling_summary.csv and heldout_diagnostic.json.
