# Capacity planning under zonal limits on critical load curtailment

Research data and code for the V32 author manuscript. The complete case-level results used for the new comparisons are in r32. The earlier public [V30 commit](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/tree/7da3bdcc60de7b8d57d54373969aa6f906499ae7/ijepes/v30/Replication) identifies the baseline. This reference does not identify a public release of the present package.

## Check the evidence offline

In the extracted folder, use Python 3 without the optimization flag. The checks use stored data and the Python standard library. They recompute counts, signs, ratios, residual tests and physical balances. Verifying solver optimality independently requires rerunning the models.

~~~sh
python3 -B verify30.py
python3 -B verify31.py
python3 -B verify32.py
shasum -a 256 -c SHA256SUMS
~~~

Use sha256sum on Linux. The checksum file lists only distributed inputs, scripts and results. Source files under Artwork/scripts and Artwork/source_data regenerate the plots without solving the models. Run the following command with the pinned packages installed.

~~~sh
(cd Artwork && python3 -B scripts/run_all.py)
~~~

## Link between results and files

| Evidence | Files relative to this folder |
|---|---|
| Minimum common vector and assignment of binding dates, S14 | r32/dual.json, common.json and frozen.csv in r32. Two separate dispatch lower bounds and a 359-day feasibility check use the same capacities. |
| Table 5 and S15 | r32/ann_*.json for annual budgets and decisions. The six ann_*.csv files each contain a common evaluation on 1,024 dates. The two bounds_*.csv files contain one restricted LP per criterion and failed planning day. |
| Physical explanation and earlier weather, S16 | r32/mechanism.csv and ann_PC.csv, ann_GC.csv in r32. Benchmark counterparts use r31/day/PC_2.csv and GC_2.csv. |
| Figures 3 and 6, Table 6 | Artwork/source_data/fig03.csv and fig06.csv, r32/event19.csv and r32/feeder_capacity.csv. Hourly ENS is an increment, not the cumulative curve. CHP is rated fuel input. |
| Feeder checks on 2019 profiles, Fig. 7 | r31/phases.csv and phase_counts.csv. The two reactive-limit flags remain in the main counts. See r31/alternate for other dispatches. |
| Earlier weather, S7 and S17 | r30/feeder2017.csv contains the disjoint-window service experiment. The new timing experiment is separate. See r32/holdout.csv, intact.csv and normal_*.json in r32. |
| Same-budget CHP expansion, S17 | r32/expansion.json and r32/island.csv. Total new input is maximized with existing equipment retained and no outage restrictions. The isolated-zone bound rounds that optimum upward to 1.63 kW and gives all of it to the island. |
| Common pre-outage decisions, S18 | r32/prefix.csv records two paired dispatch objectives per date and design. The capacities were held fixed. |
| Cross-evaluation of annual designs, S19 | r32/cross.csv gives one optimized dispatch value per investment, criterion and planning date. Each column of the reported comparison uses its own optimal dispatch. The four reverse bounds on 24 January are in r32/reverse.csv. |

P or G used alone means minimum-cost POOL or GRAD. In two-letter codes, P/G denotes aggregate/zonal planning and E/C denotes conditional mean/90% CVaR. In the annual files, grade is the minimum worst zonal CVaR ratio under the fixed priority limits. A value above 1.000005 fails. Local means the aggregate cap is still attainable. System or total means the pooled redispatch fails. Missing pooled values on a pass indicate an unnecessary extra solve.

The holdout key is branch, date, start in hours, duration in hours, and plan. The four January 2017 profiles use all Wednesdays and have event codes 100 to 103. A positive heat gap above tolerance rules out dispatch, with the other fields empty. Otherwise ac_ok checks nonlinear residuals, loading, voltage, active and reactive capacity, heat and ramps after redispatch. Passed requires both service and electrical feasibility. Only the 648 heat-feasible schedules underwent the island AC sweep. The 648 paired cases reuse four weather profiles. Pass fractions are descriptive and must not be used as outage probabilities.

## Rebuild V32 separately

Use a clean POSIX working directory. The reconstruction uses the public [V25 model release](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/releases/tag/v25), the pinned [V26 overlay](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/tree/8934bf795b0e93f766a4389f1cb25f745897e99d/ijepes/v26/Replication) and [OPSD time series, 2020-10-06](https://doi.org/10.25832/time_series/2020-10-06). The original provider CSV is obtained from OPSD. The 2017 country profiles and later German bidding-zone series differ geographically. See S7.

The environment used CPython 3.13.12, SciPy 1.18.1 with HiGHS and Apple silicon. The Python package versions are in requirements.txt. In BASELINE31.md, follow the shell example from the download through prepare30.py. Keep SRC pointing to this extracted replication package. To rerun older calculations too, continue that example to the end. BASELINE.md documents the earlier V30 workflow.

For just the V32 calculations, use the supplied r31 records and Artwork as shown below. Skip both directory copies if you already rebuilt the older results. Start without r32. The second command-line argument for hold32.py sets the worker count. Its preparation step creates local temporary dispatch caches, including Python pickle files. Use only caches produced by your own clean run. No pickle files are distributed.

~~~sh
set -e
cp -R "$SRC"/r31 .
cp -R "$SRC"/Artwork .
cp "$SRC"/*32.py .
python3 -B annual32.py 2
python3 -B dual32.py
python3 -B mechanism32.py
python3 -B prefix32.py 2
python3 -B cross32.py 2
python3 -B reverse32.py
python3 -B hold32.py prepare 2
python3 -B hold32.py run 2
python3 -B expand32.py
python3 -B island32.py
python3 -B figdata32.py Artwork/source_data
python3 -B verify32.py
(cd Artwork && python3 -B scripts/run_all.py)
~~~

The island replays can take considerably longer than daily solves. A repeated retained set of hours shares one LP solve. A separate feasible zero-loss solution is required before dropping any hour, both before and after reserving reactive capacity. Zero storage and the range of CHP inputs make the island ramp limit redundant in this reduction. All hours are reinserted before checking nonlinear power flow and the transitions to the connected schedule. Different LP tie-breaks may change the selected reference corrections. Use the stored tolerances and per-case residuals to investigate any changed outcome.
