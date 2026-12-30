# Reproducing the zonal service experiments

The results in `r30` and `hourly_AC.zip` cover the new experiments. The case definitions, original controls and earlier observations are pinned below. No original hourly OPSD file is included in this directory. Article references and equation numbers refer to the accompanying V30 manuscript.

## Check the published evidence

From this folder run `python3 verify30.py`. The checker uses the standard library, reads the frozen CSV and JSON files, and raises an exception for inconsistent counts, maxima or tolerances. Assertions must be on. To check the hourly margins as well, use a disposable copy and extract `hourly_AC.zip` there. The files it creates are under r30/ac and r30/acMapped. Run `python3 summarize30.py ac` followed by `python3 verify30.py`. Independent regeneration requires the inputs below.

## Rebuild from the sources

Use an empty working directory. Set SRC to the absolute path of this Replication folder. The base models and prior case records are part of the public [v25 release](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/releases/tag/v25) and [v26 overlay](https://github.com/7k6wr2vnjz-lab/multi-energy-microgrid-paper/tree/8934bf795b0e93f766a4389f1cb25f745897e99d/ijepes/v26/Replication). The following shell commands use a checkout of the V30 branch with the sibling v26 directory present. The v25 archive must have SHA-256 `87ab3d888c9f128340ed81f8ac12de89d09f9698a79775582ed94c56afd1c793`.

```sh
set -e
gh release download v25 -R 7k6wr2vnjz-lab/multi-energy-microgrid-paper -p IJEPES_v25_Replication.zip
python3 -c 'import hashlib,pathlib; assert hashlib.sha256(pathlib.Path("IJEPES_v25_Replication.zip").read_bytes()).hexdigest()=="87ab3d888c9f128340ed81f8ac12de89d09f9698a79775582ed94c56afd1c793"'
unzip -q IJEPES_v25_Replication.zip
cd IJEPES_v25_Replication
python3 -B verify25.py --hash
cp -R "$SRC"/../../v26/Replication/. .
cp "$SRC"/*30.py .
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r "$SRC"/requirements.txt
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
curl -fL --retry 3 https://data.open-power-system-data.org/time_series/2020-10-06/time_series_60min_singleindex.csv -o opsd.csv
python3 prepare30.py opsd.csv
python3 daily30.py M P E L G
python3 controls30.py
python3 sweep30.py
python3 overlap30.py
python3 year30.py 3
python3 battery30.py P
python3 battery30.py G
for h in $(seq 1 66); do python3 ac30.py "$h"; done
python3 summarize30.py daily ac year bat
python3 verify30.py
mkdir -p plots30
python3 figdata30.py plots30
cp r30/ac.csv plots30/fig07.csv
```

The reference environment used CPython 3.13.12 and SciPy HiGHS on Apple silicon. Use one worker in year30.py if memory is limited. Some scripts resume cached solutions. Start with a clean working directory after changing any inputs or code. Equivalent optima can give different reference corrections across platforms. Diagnose a changed threshold from the raw residuals before using it. The operating data come from [Open Power System Data, version 2020-10-06](https://doi.org/10.25832/time_series/2020-10-06). Obtain these data from the provider subject to its attribution and usage terms. The preparation script reads the full single-index file. The original calculation used the same provider's 2017 rows plus the 2019 anchor and checked all nine scaled anchor series against the base model.

## Evidence map

| Location in article | Evidence and model |
|---|---|
| Fig. 1 and S1 | v26 analysis26/share_* and joint.json. Each sample has its own common allocation. |
| Figs. 2–3 | Equipment and feeder tables in Artwork/source_data. The base model in verification/work/revision_v5 and revision_v6 defines the balanced feeder. |
| Table 4, Fig. 4 and S2 | v25 revision_v10 daily_* and feeder_* plans, revision_v11 replay_policy_*, plus r30/dailyM, tie.json, uniform.json and extra.csv. M is the matched benchmark. U is uniform expansion. |
| Table 5 | dailyP, dailyE, dailyL, dailyG and annual.csv. The four daily files with these letters use seasonal costs. M uses the original benchmark. Replay in annual.csv is all-day repricing. |
| S3, Fig. 5 and S4 | v26 analysis26/prep_* and r30/sweep.csv. The sweep varies four physical factors on three days. |
| Fig. 6 and S5 | Artwork/source_data/fig06.csv gives hourly loss and fuel-input ratings. r30/bat stores two hourly master solutions and all 200 event checks. |
| Fig. 7 and S6 | ac30.py runs the two v26 dispatch and power-flow routines at each duration. See r30/ac.csv and hourly_AC.zip. P, heat, Q and ramp are upper violations, volt counts bus-hours, load is a fraction. Earlier onset tests are in analysis26 and the v25 multi_event25 outputs. |
| Table 6 and S7 | overlap.csv joins the v25 training audit to v26 analysis26/paired.csv. feeder2017.csv reports 720 rows in 120 disjoint weather windows. An empty ratio after a heat failure is undefined. |
| S8 | Earlier serial C&CG runs and scale controls in the v25 archive. Performance measurements are machine-dependent. |

P, E, L and G denote POOL, EQ, PROP and GRAD. The 2017 profiles are strictly for evaluation. All events within a three-day window share the same profiles. Counts over the factorial sweep and sums of energy over outages are unweighted.
