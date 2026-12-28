"""Compute reporting tables, refuse incomplete final runs."""
import json,sys,glob,csv
from collections import Counter
from pathlib import Path
A=Path('analysis26')
def get(p):return json.loads((A/p).read_text())
def read(p):return list(csv.DictReader(open(A/p)))
def records(p):return [json.loads(l) for l in (A/(p+'.jsonl')).read_text().splitlines()]
def budget():
 table=[['Plan','Dates','A pooled','B by day','C common','D graded']]
 for pol,name in [('P','POOL'),('G','GRAD'),('E','EQ')]:
  for g,label,n in [('train','Planning',359),('later','Replay',302),('2015','2015',68)]:
   f=f'share_{pol}_{g}';rows=read(f+'.csv')
   assert len(rows)==n
   b=get(f+'.json')[-1];assert b['max_excess']<=1e-6
   vals=[max(float(r[k]) for r in rows) for k in ['pooled','free','fixed']]
   vals.insert(2,b['sum'])
   assert all(v<=u+1e-5 for v,u in zip(vals,vals[1:]))
   table.append([name,label]+[f'{x:.4f}' for x in vals])
 return table
def prep():
 table=[['Policy','P','G','L*','L* CU/day']]
 for k,n in [('foresight','Foresight'),('tou','Time of use'),('flat','Flat'),('50','50%'),('70','70%'),('80','80%'),('90','90%')]:
  row=[n]
  for p in ['P','G','cheap']:
   r=read(f'prep_{p}_{k}.csv');assert len(r)==370 and all(i['status'] in ['pass','exceed'] and float(i['res'])<=1e-6 for i in r)
   row.append(' / '.join(str(sum(i['sample']==g and i['status']=='exceed' for i in r)) for g in ['later','2015']))
  table.append(row+['—' if k=='foresight' else f"{sum(float(i['cost']) for i in r[:302])/302:.3f}"])
 return table
def ac():
 rows=[]
 for folder in ['ac','acReserve']:
  for file in sorted((A/folder).glob('check*.csv')):
   r=read(file.relative_to(A));assert len(r)==72
   info=file.stem.split('_');_,p,ev,h=info
   out=[folder,p,ev,h]
   for k in list(r[0])[2:]:
    y=[float(t[k]) for t in r];out.extend([max(y),sum(v>1e-6 for v in y)])
   v=read(str(file.relative_to(A)).replace('check_','guard_ac_'))
   out.extend([sum(int(t['outside']) for t in v),max(float(t['max_loading']) for t in v)])
   ratio=file.with_name(file.name.replace('check_','ratio_').replace('csv','txt'))
   out.append(ratio.read_text() if ratio.exists() else '')
   rows.append(out)
 assert len(rows)==32
 with open(A/'summaryAC.csv','w') as f:
  w=csv.writer(f);w.writerow(['mode','plan','event','duration','Pmax','nP','heatmax','nH','Qmax','nQ','rampmax','nR','voltage','loading','reserve_ratio']);w.writerows(rows)
 return rows
def held():
 data={(x['event'],x['plan']):x for x in records('held')};assert len(data)==1800 and all(x['status']!='unknown' for x in data.values())
 table=[['Pairs','Plan','Pass','Heat','Total','Masked','Max R','Σ excess']]
 for group in ['S18','new','all']:
  for p in 'PG':
   r=[x for (i,k),x in data.items() if k==p and (group=='all' or x['group']==group)]
   assert len(r)=={'S18':90,'new':810,'all':900}[group]
   c=Counter(x['status'] for x in r);vals=[x['local'] for x in r if x['local']!=None]
   table.append([str(len(r)),p]+[str(c[t]) for t in ['pass','heat','aggregate','masked']]+[f'{max(vals):.4f}',f'{sum(max(v-1,0) for v in vals):.4f}'])
 ids=sorted(i for i,p in data if p=='P')
 pairs=Counter((data[i,'P']['status']=='pass',data[i,'G']['status']=='pass') for i in ids)
 counts=[pairs[a,b] for a,b in [(1,1),(0,1),(1,0),(0,0)]]
 with open(A/'exceptions.csv','w') as f:
  w=csv.writer(f);w.writerow(['event','date','kind','plan','status','aggregate','local','heatgap','zone','hour'])
  for i in ids:
   for p in 'PG':
    x=data[i,p]
    if x['status']!='pass':w.writerow([x[k] for k in ['event','date','kind','plan','status','agg','local','heatgap','zone','hour']])
 return table,counts
def joint():
 j=get('joint.json');rr=read('joint.csv')
 assert len(rr)==729
 s='We also minimized the original anchor cost over capacities and a common nonnegative allocation summing to 2 kWh. The restricted master retained the anchor, 15 and 24 January and added any date with a positive slack above tolerance. An exact 359-date check gave an objective of %.4f CU and allowances (%s) kWh. '%(j['objective'],', '.join(f'{x:.4f}' for x in j['budgets']))
 for g,n in [('planning',359),('later',302),('earlier',68)]:
  r=[x for x in rr if x['sample']=={'planning':'train','earlier':'2015'}.get(g,g)];assert len(r)==n
  s+=f"On the {n} {g} days this plan failed its own contract on {sum(float(x['excess'])>1e-6 for x in r)} days and the prescribed graded test on {sum(float(x['grade'])>1.000005 for x in r)} days. "
 return s
def mix():
 table=[['Case','Plan','USD/yr','CHP','Boiler','Pump','Battery','Thermal']]
 for name in ['base','gas150','fuel80','bat50']:
  for pol in 'PG':
   t=get(f'mix/{name}_{pol}.json');table.append([name,pol,f"{t['objective']:,.0f}"]+[f'{max(x,0):.2f}' for x in t['total']])
 return table
def prepared():
 table=[['Policy','P','G','L*','P / G CU']]
 for k,n in [('foresight','Foresight'),('tou','Time of use'),('flat','Flat'),('50','50%'),('70','70%'),('80','80%'),('90','90%')]:
  row=[n];costs=[]
  for p in ['P','G','cheap']:
   r=read(f'prep_{p}_{k}.csv')
   row.append(' / '.join('%.3f'%max(float(i['ratio']) for i in r if i['sample']==g) for g in ['later','2015']))
   if p!='cheap' and k!='foresight':costs.append('%.3f'%(sum(float(i['cost']) for i in r if i['sample']=='later')/302))
  table.append(row+[' / '.join(costs) or '—'])
 return table
def make(final):
 z={'prepared':prepared(),'budtable':budget(),'preptable':prep(),'joint':joint() if (A/'joint.json').exists() else 'Joint investment check pending.','mix':mix() if len(list((A/'mix').glob('*.json')))==8 else None}
 if final:assert (A/'joint.json').exists() and z['mix']
 z['shares']='For these same assets, the minimum common budget fell from 3.581 kWh in planning to 1.107 kWh on replay. Only microgrid 2 required a positive allowance in the replay minimizer. Under the prescribed graded shares the replay instead required 3.952 kWh (Fig. 1).'
 z['cnshares']='同一套资产在规划期需要3.581 kWh的跨日通用预算，在后续回放期只需1.107 kWh，后者集中在第2区。按规定分级份额，回放则需要3.952 kWh。'
 z['prep']='Under common pre-outage schedules, flat pricing raised POOL failures from eight to eleven, while GRAD passed all 302 days. In 68 earlier days, GRAD failed on twelve days under flat pricing and four with a 90% reserve floor (Fig. 3).'
 z['cnprep']='故障前统一调度下，平电价使总量方案从8天失效增至11天，分级方案仍全部通过。在2015年的68天中，分级方案在平电价下失守12天，加90%储能下限后为4天（图3）。'
 z['end']='For the pooled assets, every planning date could meet a total allowance of 2 kWh. Even with complete freedom to set local priorities, committing to a single allocation across dates required 3.581 kWh. Two dates established the lower bound. This distinction matters when a utility must promise service before the location of a shortage is known.'
 z['cnend']='总量方案的每个规划日均能满足2 kWh总预算。若需预先承诺一套全年共用的分区额度，即使自由选择份额也至少需要3.581 kWh。两个日期共同确定该下界。'
 z['sweep']='With a common start at hour 3, only 9 and 30 January showed masked failure within 66 h. On 30 January it began at 40 h and persisted through 66 h. On 23 January a heat shortage precluded dispatch from 8 h. The other seven profiles passed. Moving the start on 9 January shifted the first local failure from 36 to 44 h (Table 6).'
 z['cnsweep']='起点固定为第3小时时，仅1月9日和30日出现总量达标而分区失守。30日从40小时持续至66小时。23日从8小时起受供热能力限制。其余七个日期通过。1月9日改变起点使局部失效阈值在36至44小时之间变化。'
 z['ac']='Tightening linear voltage limits to 0.951–1.049 p.u. removed voltage breaches in all twelve replays. Yet assigning the AC mismatch to the island reference CHP exceeded its reactive limit by up to 10.19 kvar for POOL in event 19. Hence the duration results describe linear recourse. They do not certify AC operation (S46).'
 z['cnac']='线性电压限制收紧至0.951–1.049标幺后，12次交流回放均无电压越限。但将平衡需求交给孤岛参考 CHP 后，事件19中 POOL 的无功越限最高10.19 kvar。时长结果只能解释为线性调度边界。'
 z['acext']='The largest excess over the reference CHP reactive limit was 10.19 kvar for POOL in event 19. The corresponding GRAD excess was 0.247 kvar. This concerns a particular reference and dispatch tie-break. It does not establish that all AC redispatches fail.'
 if (A/'acReserve/check_G_19_53.csv').exists():
  ar=ac();assert len(ar)==32
  z['acext']+=' As a stress test we withheld 15 kvar at each island reference during the outage, a deliberately conservative allowance above the largest observed excess. For event 19, the graded ratios rose to 9.573 and 9.189 for POOL and GRAD. This restriction removes scarce local reactive support. It is neither an estimated requirement nor an AC feasibility certificate. The EQ schedule still has a heat deficit of 0.222 kW after active correction. Full hourly margins appear in summaryAC.csv.'
 elif final:raise RuntimeError('AC runs not complete')
 z['bridge']='Duration verification in progress.'
 if (A/'durations.csv').exists():
  rows=read('durations.csv');assert len(rows)==1812
  cert=read('normal.csv');assert len(cert)==20 and max(float(r['res']) for r in cert)<1e-6
  z['bridge']='For the two CHP-only portfolios we verified monotonicity rather than assuming it. At the last outage hour t the input f lies between 1.15 H(t)/0.45 and 0.60 K, with H denoting normal heat demand. We solved for a normal 72-hour dispatch with zero critical curtailment and the additional bounds 0.10 K ≤ f⁰(t+1) ≤ 0.50 K + 1.15 H(t)/0.45 for every possible restoration hour. All twenty profile–portfolio problems passed. These bounds enforce the 0.50 K ramp in either direction for any feasible preceding outage input. Other variables have no inter-hour coupling because installed storage is zero. Any feasible longer interruption can therefore be shortened by retaining the common prefix and appending this normal schedule. Componentwise losses cannot increase. This proves the ordering for these portfolios only. We re-solved endpoints and both sides of each transition, checked the heat bound at every hour and classified all 1,812 integer duration–portfolio combinations across 14 distinct profile–onset pairs. A separate pointwise audit agreed on every checked combination. On 23 January the first physical failure is at 8 h. No electrical threshold is inferred from an empty dispatch set.'
  statuses={(int(r['event']),r['plan'],int(r['onset']),int(r['hours'])):r['status'] for r in rows}
  z['bridge']+=' The separate audit contains %d directly checked combinations.'%len(records('sweep'))
  for r in records('sweep'):assert statuses[r['event'],r['plan'],r['onset'],r['hours']]==r['status']
 elif final:raise RuntimeError('Missing duration validation')
 if final:
  table,(both,onlyG,onlyP,neither)=held();z['heldtable']=table
  pp,gg=table[-2:];np,ng=900-int(pp[2]),900-int(gg[2])
  z['held']=f"Among 900 window–disturbance pairs excluded from investment optimization, POOL and GRAD missed the graded standard in {np} and {ng} cases, respectively, counting heat infeasibility. Local failure despite aggregate compliance occurred in {pp[5]} and {gg[5]} cases (S44)."
  z['cnheld']=f"在900个未参与投资的组合中，计入供热不可行后，POOL、GRAD 分别有{np}、{ng}例未达标，其中总量达标而分区未达标的分别为{pp[5]}、{gg[5]}例。"
  z['pairtext']=f'Both investments passed in {both} pairs. GRAD alone passed in {onlyG}, POOL alone in {onlyP}, and neither passed in {neither}. In S18 the same pair failed the total limit for both plans, with no masked failures. Max R and the sum of positive ratio excesses use physically feasible pairs for each plan. These are dimensionless diagnostics. Unresolved cases: 0.'
 else:
  z.update(held='[Paired comparison pending.]',cnheld='［配对实验核验中］',pairtext='Pending checks.',heldtable=[['Pairs','Plan','Outcome'],['—','—','Pending']])
 from extra26 import summarize
 summarize(z,final)
 if final and np==ng==neither and pp[5]==gg[5]=='0' and pp[3:5]==gg[3:5]:
  z['held']=f'Across 900 window–disturbance pairs excluded from investment optimization, the pooled and priority-based investments failed on the same {np} cases. Heat supply was insufficient in {pp[3]} and total unserved energy exceeded the limit in {pp[4]}. Neither design exhibited a local failure with aggregate compliance.'
  z['cnheld']=f'在未用于投资优化的900个窗口与扰动组合中，总量方案和分级方案在相同的{np}例中失效，其中{pp[3]}例供热不可行，{pp[4]}例总失供量超限。两方案均未出现总量达标而分区失守。'
 z['abstract']='A feeder-wide limit on unserved energy does not specify which districts can rely on service. We quantify the cost of promising local service before the location of a shortfall is known. Holding capacities fixed, we compare the least loss budget with daily adjustment of local allowances, a single allocation across dates, and prescribed priority shares. In three interconnected electricity–heat microgrids, the pooled investment met a 2 kWh risk limit on each of 359 planning days. A single allocation required at least 3.581 kWh, even with freely chosen shares. Two dates determined this lower bound. On 302 later days the minimum common budget fell to 1.107 kWh, yet prescribed priority shares required 3.952 kWh. We also tested an eight-zone network derived from the IEEE 123-node feeder. '+z['held']+' On a separate stressed profile, the pooled design first failed locally at 39 h while total loss remained acceptable through 52 h under linear dispatch. These thresholds were sensitive to reactive reserve requirements. The value of local limits depends on when their allocation must be fixed, how the system is prepared and which disruptions are tested.'
 z['cnabstract']='馈线总失供预算无法说明各区能获得怎样的保障。固定容量，比较逐日调整、跨日共用和预设优先份额三种局部额度。在三个互联电热微电网的359个规划日上，总量投资逐日满足2 kWh风险预算，但固定一套额度至少需要3.581 kWh，两个日期共同确定下界。后续302天的最低共用预算为1.107 kWh，预设分级份额则需要3.952 kWh。进一步采用IEEE 123节点衍生的八区馈线。'+z['cnheld']+'在另设的一条压力曲线上，线性模型下总量方案从39小时起分区失守，总量至52小时仍达标。阈值受无功预留影响。保障效果取决于确定份额的时间、故障准备和所选情景。'
 assert len(z['abstract'].split())<=250
 Path('results26.json').write_text(json.dumps(z,indent=2,ensure_ascii=False))
if __name__=='__main__':make('--preview' not in sys.argv)
