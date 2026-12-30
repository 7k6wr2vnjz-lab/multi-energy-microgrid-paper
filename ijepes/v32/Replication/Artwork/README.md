# Reproducible scientific figures

From this directory run `python3 scripts/run_all.py` with the Python packages pinned in the replication archive. The output includes TrueType-embedded vector PDFs for submission, SVGs with editable labels and 600 dpi PNGs for viewing. The original machine used Arial on macOS. With other fonts, check the labels before exporting.

| Figure | Source | Quantity shown |
|---|---|---|
| 1 | fig01.csv | Daily, common and prescribed allocations, and the corresponding optimal common vector |
| 2 | fig02.csv and diagram specifications in fig02.py | Connections, switches, conversions and store directions |
| 3 | fig03.csv | Radial topology, both fault locations, equipment placement and fixed allowances |
| 4 | fig04.csv | Peak risk at each fixed cost ceiling and exceedance counts for two weather samples |
| 5 | fig05.csv, fig05b.csv | Three-day factorial test and transfer sensitivity on 1,024 chronological dates |
| 6 | fig06.csv | Zonal changes in CHP input and critical ENS, plus the two zone 4 trajectories |
| 7 | fig07.csv, fig07b.csv | Nine 36-hour starts on 9 January and counts of starts passing both service and nonlinear dispatch checks |
| Graphical abstract | figGA.csv | Battery location, peak zonal ratio and system CVaR at the matched annual cost |

For Figs. 4, 5 and 7, figdata31.py regenerates the input tables from the computational results. Run figdata32.py after figdata31.py to generate the annual graphical abstract and event 19 data. Run figdata32.py after figdata31.py to generate the annual graphical abstract and event 19 data. The other input files preserve the public benchmark data. Each file under scripts reads local specifications or data. The diagrams and plots were constructed in Matplotlib with programming assistance from OpenAI Codex. No synthetic experimental imagery was used.
