# IJEPES v26 · replication and evidence guide

Start here. The earlier README and START_HERE files describe historical versions. Keep them unchanged to preserve the v25 checksums. This private author-review archive contains the v25 inputs as delivered plus the v26 overlay. No public redistribution is implied.

## Quick verification

From the extracted directory containing this file, use Python with assertions enabled. Run the hash checks before regenerating anything. The v25 input archive SHA-256 is 87ab3d888c9f128340ed81f8ac12de89d09f9698a79775582ed94c56afd1c793.

    python3 -B verify25.py --hash
    python3 -B verify26.py --hash

The checks use the standard library. The second verifier reads individual records and recalculates classifications separately from the reporting code. It checks the population partition, unit thresholds, indexed start hours, transition brackets, common budgets, daily experiments, residuals and paired counts. The stored full-precision files take precedence over printed rounding.

## Regeneration in a disposable copy

Use CPython 3.13.12, arm64 macOS and the pinned requirements.txt. HiGHS is called through SciPy 1.18.1. Set OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and VECLIB_MAXIMUM_THREADS to 1. Rebuild with the original v25 files in place. Move the supplied analysis26 folder aside first, preserving the evidence. Never mix cached results across changed inputs, scripts, solver versions or tolerances. The commands run from this directory.

    python3 -m pip install -r requirements.txt
    python3 -B daily26.py inc
    python3 -B legacy26.py
    python3 -B daily26.py prep
    python3 -B share26.py
    python3 -B invest26.py
    python3 -B audit26.py held 3
    python3 -B hind26.py
    python3 -B bridge26.py
    python3 -B point26.py
    python3 -B tests26.py
    python3 -B ac26.py
    python3 -B reserve26.py
    python3 -B mapped26.py
    python3 -B mix26.py
    python3 -B summarize26.py
    python3 -B verify26.py
    python3 -B figures26.py

The original measurements used three paired-audit workers and a separate single-process hindcast. Use fewer workers by changing the last argument of the held command if memory is limited. Results may differ in tied schedules and computation times. A failing check requires examination of the original statuses. Do not silently replace unknowns with infeasibility. To repeat an interrupted run keep only complete JSON lines from the same model. The two held-out commands can resume unchanged valid results. The pointwise audit expects a new output file.

## Evidence map

| Article or supplement | Files in analysis26 unless otherwise specified | Interpretation |
|---|---|---|
| Fig. 1, S42 | share_* CSV and JSON, joint.csv and joint.json | A, B, D are maxima of pooled, free and fixed. C is the last feasible common-vector sum. The master witnesses give a lower bound, the all-date check an upper bound. |
| Fig. 2 | figures26.py | Schematic of the daily conversion and exchange model. |
| Fig. 3, S4, S43 | legacy.csv, prep_* | Historical traces and modified common histories are different tests. cheap denotes L*, unrelated to the load-proportional feeder policy L. |
| S35c | inc.csv and inc.json | Minimum single-site fuel-input addition, lower-bound date and two validations. |
| Table 6, S40, S45 | breaks.csv, durations.csv, normal*, bridge.jsonl, sweep.jsonl, rechecks.json | hi+1 means right-censored. direct denotes a bridge query. The independent pointwise sample can overlap bridge queries. Other statuses are derived from the splice proof plus hourly heat checks. |
| S18, S44 | held.jsonl, hind.jsonl, paired.csv, exceptions.csv | Window IDs 0–999 exclude the 100 planning IDs in the complement. IDs 1000–1065 identify the separate earlier hindcast. Paired CSV includes all non-passes. exceptions covers the complement only. |
| S46 | ac, acReserve, acMapped, summaryAC.csv, mix | 20 original or duration replays and 12 uniform reserve tests in summaryAC. The additional 10 mapped cases are in acMapped. Suffix 0 denotes original onset and duration. |
| Figs. 4–10 and S13 | plots, plots24, legacy scripts and Review/Figure_provenance.csv in the manuscript tree | Main figures 9 and 10 use archived 10 and 11. S13 uses archived 8. Historical S1–S12 were extracted losslessly from the prior supplement. Separate vector originals were unavailable. |
| Graphical abstract | new_results/cross_summary.csv, analysis24/duration.csv | Daily counts under four rules and a single linear feeder-duration profile. |

P and G are frozen POOL and GRAD capacities. Local and total ratios use a threshold of 1.000005. heatgap is a signed peak heat deficit in kW. When the local optimum is below 1e-9, the total optimum lies between zero and that value. The recorded zero is a lower bound. Thermal infeasibility leaves both ratios undefined. The 2,512.8 kWh denominator applies to feeder cases only. The S18 index source is verification/work/revision_v11/event_sampling_indices.json. Raw logs use zero-based hours and one-based heat-zone labels. Timing fields are elapsed seconds, not comparative benchmarks.

## Editorial build

results26.json is generated by summarize26.py and extra26.py. Use no preview flag for final outputs. For manuscript generation install python-docx 1.2.0, pypandoc_binary 1.17 and typst 0.15.2. Set S to the absolute ijepes/v25 source directory in the manuscript repository and V to a fresh absolute output directory. Install the bundled Pandoc executable on PATH. Run build26.py followed by proof26.py from this directory after figures26.py. The proof renderer uses Times New Roman, Songti SC, Arial and fallback fonts. It writes intermediate files in ../proof. Word and PDF pagination can differ. The Chinese companion uses English tables and reference entries. Do not upload internal drafts or unconfirmed declarations.
