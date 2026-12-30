**Earlier benchmark instructions.** Equation, figure and table numbers on this page refer to V31. The current artwork is for V32. Rebuild the graphical abstract with figdata32.py after the annual run.

# Zonal service limits in networked microgrid planning

This package accompanies the V31 author-review manuscript. It is an extension of the public benchmark at [commit 7da3bdc](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/tree/7da3bdcc60de7b8d57d54373969aa6f906499ae7/ijepes/v30/Replication). The link identifies earlier material only. The new results are supplied in this archive.

## Inspect the numerical evidence without a solver

Open a terminal in this directory. Use Python 3 with assertions enabled. The checks read the stored outputs, including the observations behind each count. They do not establish optimality independently of the supplied LP calculations.

~~~sh
python3 -B verify30.py
python3 -B verify31.py
~~~

The V30 check covers the previously released controls. The V31 check verifies the four planning criteria, the individual lower bounds, the tie test, the extra portfolio choices and all phase classifications. The hash manifest permits a separate integrity check with `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux.

## Locate each comparison

| Article or supplement | Files and interpretation |
|---|---|
| Fig. 1 and S1 | The earlier release and the allocation tables in the figure sources. Each sample has its own optimized common shares. |
| Figs. 2–3 | Conversion and network definitions from the earlier model. The drawing scripts use the input tables supplied here. |
| Table 4, Fig. 4 and S2–S3 | Public daily and feeder solutions, earlier matched design and the newly estimated capacities in r31/day. The latter use the reference cost in CU. |
| Table 5 | r30/annual.csv and r30/dailyP, E, L and G. Fixed charges in the ann_cost field exclude dispatch. Full cost includes dispatch. The operating sample is specified separately for the investment and the repricing. |
| Fig. 5 and S4 | r30/sweep.csv covers three dates and factors. r31/weather.csv covers one common six-hour stress on each of 1,024 dates. r31/switch.csv lists the cases on which matched and zonal outcomes differ. |
| Table 6, Fig. 6, S5 and S10 | r30/bat and r31/mix. The last iteration gives the final hourly optimum for each scenario. Each JSONL line is an event check. The native rule is imposed at investment. The common limits are used at evaluation. |
| Fig. 7, S6 and S11–S12 | r30/ac.csv contains the original 72-hour duration tests at onset 3. The new design uses 96 hours. r31/phases.csv has one record for each combination of date, onset, duration and plan. r31/phase_counts.csv and r31/grid.csv give the grouped and intact results. r31/alternate contains additional diagnostic dispatches. |
| S7–S8 | r30/overlap.csv, r30/feeder2017.csv and the earlier pinned controls. An outage and its two companion types share a weather window. |
| S9–S10 | r31/budget.csv summarizes the 24 capacity decisions. r31/optimal_ties.csv gives the separate restricted lower bounds on zonal performance. |

P, E, L and G used alone refer to POOL, EQ, PROP and GRAD. M is the matched aggregate-CVaR solution. U is uniform CHP expansion. In a two-letter criterion, the first letter P or G sets the spatial rule and E or C sets conditional EENS or CVaR. Level −1 minimizes cost at fixed service. Levels 0–4 minimize risk at the five ceilings. The final level breaks zero-risk ties by minimizing J. All models put the same cost risk on the anchor day.

In r31/day, grade is the minimum attainable peak normalized zonal CVaR at fixed capacity. In r31/weather the loss is deterministic and the grid is down from 16:00 through 21:59 UTC. The ratio for the pooled test need only be computed when the zonal test fails. A blank in that column denotes no separate solve. Pooled loss then satisfies its limit by summation and subadditivity. The status codes pass, local, total and heat distinguish a local pass, a zonal breach despite pooled adequacy, a system shortage and insufficient heat to admit a dispatch. Flags on the power-flow calculations are separate. A successful joint check requires a passing service test and a successful AC check. An unsuccessful check is specific to the tested dispatch.

## Rebuild in a clean working directory

Use a fresh copy of the public [v25 model archive](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/releases/tag/v25) with the [v26 overlay](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/tree/8934bf795b0e93f766a4389f1cb25f745897e99d/ijepes/v26/Replication). Do not run a new experiment on top of the frozen results. Some scripts reuse checkpoint files. The tested environment used CPython 3.13.12, SciPy 1.18.1 with HiGHS, Apple silicon and macOS. The supplemental one-writer lock in mix31.py uses the POSIX fcntl module. On Windows use WSL. The full feeder replay is compute intensive. Use one or two workers on a memory-limited machine.

The following example assumes that SRC refers to this unpacked archive and OVERLAY to a local copy of the pinned v26 Replication directory. Invoke the commands from a separate empty directory. The raw OPSD time series must be obtained from its provider under the applicable terms. Its source is [Open Power System Data, 2020-10-06](https://doi.org/10.25832/time_series/2020-10-06). No provider CSV is bundled here.

~~~sh
set -e
gh release download v25 -R 7k6wr2vnjz-lab/multi-energy-microgrid-paper -p IJEPES_v25_Replication.zip
python3 -c 'import hashlib,pathlib; assert hashlib.sha256(pathlib.Path("IJEPES_v25_Replication.zip").read_bytes()).hexdigest()=="87ab3d888c9f128340ed81f8ac12de89d09f9698a79775582ed94c56afd1c793"'
unzip -q IJEPES_v25_Replication.zip
cd IJEPES_v25_Replication
python3 -B verify25.py --hash
cp -R "$OVERLAY"/. .
cp "$SRC"/*30.py "$SRC"/*31.py "$SRC"/dispatch_methods.csv .
cp -R "$SRC"/r30 .
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r "$SRC"/requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
curl -fL --retry 3 https://data.open-power-system-data.org/time_series/2020-10-06/time_series_60min_singleindex.csv -o opsd.csv
python3 prepare30.py opsd.csv
python3 daily31.py 2
python3 bounds31.py
python3 weather31.py 1
for profile in lag lag_b warm; do
  for policy in P G; do python3 mix31.py "$profile" "$policy"; done
done
python3 phase31.py normal
python3 norm31.py
python3 replay31.py 2
python3 reserve31.py
python3 diagnostic31.py
python3 heat31.py
python3 spillage31.py
python3 collect31.py
python3 verify31.py
cp -R "$SRC"/Artwork .
python3 figdata31.py Artwork/source_data
(cd Artwork && python3 scripts/run_all.py 01 02 03 04 05 06 07)
~~~

The commands rebuild V31 using the archived V30 benchmark. For a full reconstruction of that benchmark use the additional steps in BASELINE.md. The 2017 scaled file is generated by prepare30.py from the 2017 country series and the 2019 bidding-zone anchor. See Supplement S7 for exclusions and geographic differences.

## Reproduce the island tests

The dispatch_methods.csv file identifies the implementation used on each interval. Both implementations solve the same primary and secondary objectives. At zero storage, hourly heat and fuel bounds can make the ramp constraint redundant. In short31.py, a full-horizon loss minimization first identifies candidate hours. A separate dispatch with zero critical curtailment and a second zero-curtailment dispatch after reserving reactive power are required before omitting any hour. Every omitted hour is reinserted for both nonlinear sweeps, including checks at restored grid connections. The nonnegative contribution of these hours gives a relaxation bound attained by reinsertion. The final tie-break on gross flow may select different schedules when the LP has alternative optima. For a direct full-interval run, replace replay31.py with `python3 phase31.py 2 19 21 23 25` on an empty set of island records.

The linear screening limits are 0.951 to 1.049 p.u. The nonlinear check uses 0.95 to 1.05 p.u. The loading field is a fraction of branch rating. The voltage count is in bus-hours and power residuals are in kW or kvar. reserve31.py adds one conservative symmetric control for each flagged replay. diagnostic31.py repeats the full-interval solve and retains the tightest directional limit found so far for up to four rounds. Neither script changes the original observations or the denominator in Fig. 7. The procedure is a replay of feasible linear schedules, not an AC optimal power flow.

The elapsed solver times are machine dependent. Alternative dispatches and small numerical shifts can affect reference corrections. Review the recorded margins if a classification changes. The cases are paired stress tests, not independent outage observations.
