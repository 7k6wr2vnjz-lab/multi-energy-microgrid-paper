def refine(p,s):
 def cut(i,marker):
  t=p[i].text;assert marker in t,(i,marker);return t.split(marker)[0].rstrip()
 s.update({
 182:"With an exact master solution, the block method adds each date at most once. A feasible master solution already meets the constraints of all dates in the master. Exact separation over the remaining dates therefore establishes feasibility for the entire finite set. The feasible solution attains the restricted-master lower bound. In the dual method, each exact or analytical cut preserves the feasible projection. An independently verified feasible solution attaining the master bound establishes optimality to the solver tolerance.",
 183:"S2. Network size, topology and annual cost assumptions",
 184:cut(184,'The constructed networks').replace('cyclically; for','cyclically. For').replace('kW/member; equipment','kW per member. Equipment'),
 193:p[193].text.replace('These illustrative values are not site-specific vendor quotations.', 'We use these values as common assumptions for the two annual designs.').replace('CNY/kWh; lifetimes','CNY/kWh. Lifetimes'),
 194:"Starting with 12 economic days, we screen all 359 historical days and add the outage blocks required for feasibility. To measure the cost error from day selection, we dispatch each fixed portfolio on all 359 days using the same economic distribution and risk limit and multiply total cost by 365/359. We then reoptimize the extended portfolio with investment and proportional fixed O&M costs multiplied by 0.75 and 1.25 in turn.",
 197:"The original Y, annual-base and annual-extended portfolios face the same seasonal heat demand. We compare baseline outages, extended outages and extended outages with a 20% reduction in fuel input capacity during the interruption. We retain the original scaling factors for the 302 later days in 2019–2020 and the 68 OPSD days in January–March 2015. The earlier series covers Germany (DE) and the later one the DE–LU bidding zone. The hindcast thus spans a change in coverage as well as time. Heat seasonality, outage locations and probabilities are scenario inputs.",
 203:p[203].text.replace("Both designs select the same two dates, so this dramatic capacity shift is attributable to the imposed economics rather than a different stress set.","The two binding dates stay the same as the battery charge changes."),
 209:"S5. Screening versus a complete scan on ring and radial networks",
 213:"Screening reduced elapsed time by 17.5–34.8% relative to scanning every date at each iteration. At 20 members, it saved 5.75 s on the ring and 3.94 s on the radial network. Section 5.6 compares screening with fixed ranking over repeated runs.",
 217:"Longer and more widespread outages favour CHP because it supplies electricity and recovers heat for the duration of the fuel supply. In the annual model, extending the outage set raised CHP fuel input capacity from 50.27 to 54.69 kW and thermal storage from 9.43 to 10.55 kWh. Battery capacity fell from 9.41 to 6.50 kWh. Annual cost rose by 1.51%, from 124,787 to 126,665 CNY, mainly through annualized equipment costs (Fig. S3).",
 225:cut(225,'This indicates why'),
 227:cut(227,'These within-distribution comparisons'),
 267:"The 13 portfolios share the same 302 quality-controlled replay dates, giving 3,926 portfolio–date evaluations. We report A and M in kWh for the nine earlier designs and the highest optimized graded ratio for the four policy comparisons.",
 309:"Moving from PROP to GRAD increased battery energy at microgrid 1 from 0.901 to 1.098 kWh and CHP input capacity from 12.658 to 12.769 kW. The additional storage supplies the smaller, high-priority load locally during the interruption, while the higher per-unit allowance at microgrid 3 relaxes a competing constraint. S15 documents the daily risk distributions and the original replay.",
 315:"In zone 4, GRAD served 18.79062529 kWh more critical demand than POOL in event 19 under the same minimax dispatch criterion. The annual premium was USD 185.53885006. Valuing that extra service at v USD/kWh for f events per year gives 18.79062529 × f × v USD/year. At one event per year, the break-even value is USD 9.8740/kWh. A system-wide appraisal would also include changes in other zones and deduct interruption costs already counted in the objective.",
 317:"Within each network, all methods use the same candidates, objective and service requirement. We compare exact separation calls. The dual method adds cuts and the block method adds recourse variables and constraints. Section 5.6 reports repeated timings for the three block-selection methods.",
 332:cut(332,'Single-run elapsed times'),
 355:cut(355,'These are targeted checks.'),
 369:"Each batched pass returns up to four violating cuts. C&CG adds an entire dispatch block. Call counts measure the number of exact recourse solves. Section S17 compares full LPs on separate ten- and twenty-member networks.",
 373:cut(373,'It does not optimize')+" Section S46 tests generator headroom for these corrections.",
 383:cut(383,'It measures severity'),
 393:cut(393,'The 0.482 kW result').replace('dates; adding','dates. Adding').replace('2019; maximum','2019, maximum')+" At the same level of service, the full-year design therefore saves 0.2077 CU relative to the single-site addition.",
 401:cut(401,'The argument concerns')+" This scaling preserves the topology of the continuous daily model.",
 427:"START_HERE_v26.md maps the numerical experiments to the model inputs, solver scripts and analysis26 outputs. The artwork folder contains the plotting tables and one script per figure. Running scripts/run_all.py from that folder regenerates the figures directly from the tables."
 })
