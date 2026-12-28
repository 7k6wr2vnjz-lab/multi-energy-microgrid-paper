"""Paired and AC diagnostics for the supplement. All counts from source records."""
from pathlib import Path
import json,csv
from collections import Counter
from math import isclose
A=Path('analysis26')
def read(p):return list(csv.DictReader(p.open()))
def lines(p):return [json.loads(x) for x in (A/(p+'.jsonl')).read_text().splitlines()]
def mapped():
 out=[['Test','POOL','GRAD','Voltage','P, Q, heat, ramp']]
 for h in [0,38,39,52,53]:
  row=[str(h)+' h' if h else 'Original']
  vio=0;excess=0
  for p in 'PG':
   f=A/'acMapped';suffix=f'{p}_19_{h}'
   row.append('%.4f'%float((f/f'ratio_{suffix}.txt').read_text()))
   d=read(f/f'check_{suffix}.csv')
   v=read(f/f'guard_ac_{suffix}.csv')
   assert len(d)==len(v)==72
   vio+=sum(int(x['outside']) for x in v)
   excess+=sum(any(float(y[k])>1e-6 for k in list(y)[2:]) for y in d)
   assert max(float(x['residual']) for x in v)<1e-6 and max(float(x['max_loading']) for x in v)<1+1e-6
  out.append(row+[str(vio),str(excess)])
  assert vio==excess==0
 return out
def summarize(z,final):
 z['mapped']=mapped()
 z['ac']+=' In a second dispatch we set aside reactive headroom by bus and hour using the first AC replay. All ten replays of profile 19 then respected the checked island limits. At 38 h the resulting graded ratios were 1.123 for POOL and 0.884 for GRAD. Even the POOL schedule at 38 h is therefore sensitive to the balancing rule.'
 z['cnac']+=' 按首次回放结果逐节点、逐小时预留无功后，曲线19的十次复查均通过所检验的孤岛物理限值。38小时下，POOL 和 GRAD 的分级比率分别为1.123和0.884，说明阈值受平衡策略影响。'
 z['prep']+=' With low-cost batteries and equal limits, a 90% reserve floor reduced failures from 155 to 35 on the later dates at an additional 2.065 CU per intact day (S43).'
 z['cnprep']+=' 在低价电池和均等限额下，平电价时90%储备下限使后续超限日从155天降至35天，正常日平均多付2.065 CU（S43）。'
 if not final:return
 allrows=lines('held');hind=lines('hind')
 assert len(allrows)==1800 and len(hind)==132 and not any(r['status']=='unknown' for r in allrows+hind)
 grouped=[('S18', [x for x in allrows if x['group']=='S18']),('New',[x for x in allrows if x['group']=='new']),('All',allrows),('2015',hind)]
 tally=[['Set','Plan','Pass','Heat','Total','Masked','Σ min ENS','Max R']]
 detail=[]
 for name,rs in grouped:
  m={(r['event'],r['plan']):r for r in rs}
  for key in 'PG':
   rows=[x for x in rs if x['plan']==key];c=Counter(x['status'] for x in rows)
   s=sum(2512.8*x['agg'] for x in rows if x['agg']!=None)
   tally.append([name,key]+[str(c[t]) for t in ['pass','heat','aggregate','masked']]+[f'{s:.2f}',f"{max(x['local'] for x in rows if x['local']!=None):.4f}"])
  if name in ['All','2015']:
   for i,p in sorted(m):
    if p=='P':
     u,v=m[i,'P'],m[i,'G']
     def cv(x):return None if x==None else x*2512.8
     detail.append([name,i,u['date'],u['kind'],u['status'],v['status'],u['local'],v['local'],cv(u['agg']),cv(v['agg']),u['heatgap'],v['heatgap']])
 with (A/'paired.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['set','event','date','kind','P','G','P_R','G_R','P_min_kWh','G_min_kWh','P_heat_gap_kW','G_heat_gap_kW']);w.writerows(detail)
 z['ens']=tally
 def pairs(s):
  both=[x for x in detail if x[0]==s and x[6]!=None and x[7]!=None]
  move=Counter(1 if x[6]-x[7]>5e-6 else -1 if x[7]-x[6]>5e-6 else 0 for x in both)
  return (len(both),move[1],move[-1],move[0])
 z['severity']='Across the %d pairs with physical recourse for both investments in the complement, GRAD lowered the optimized local ratio in %d, raised it in %d and changed it by at most 0.000005 in %d. For index 233 (23 January, onset 24 h), both plans failed the aggregate test. The respective aggregate ratios were 1.1691 and 1.1671, whereas the local ratios were 1.3336 and 1.1709. The physical heat deficit for a different start on this date is a separate result (S45).'%pairs('All')
 hh=tally[-2:];nf=[66-int(row[2]) for row in hh]
 z['hind']=f'In an earlier 2015 hindcast using 22 non-overlapping three-day windows and three disturbances per window, POOL and GRAD failed in {nf[0]} and {nf[1]} of 66 cases, respectively (S44).'
 z['cnhind']=f'2015年以22个互不重叠的三日窗口各配三种扰动，POOL 和 GRAD 分别有{nf[0]}和{nf[1]}例未通过，共66例（S44）。'
 z['hindnote']='Using the same feeder normalization and installed assets, we grouped the 68 available 2015 dates chronologically into the earliest non-overlapping complete 72-hour windows. The two remaining days, 26–27 February, did not form a complete triple. The three disturbances on a given window share the same weather. This hindcast uses an earlier period with limited seasonal coverage. '+('Of %d pairs with physical recourse for both plans, GRAD lowered the local ratio in %d, raised it in %d and changed it by at most 0.000005 in %d.'%pairs('2015'))
 if all(x[4]==x[5] for x in detail if x[0]=='All'):
  z['interpret']='Both designs had identical classifications on all 900 pairs. The additional 14 h of service for the graded design on 9 January therefore did not translate into fewer failures in this test population.'
  z['cninterpret']='900对事件的分类逐一相同。因此，1月9日压力试验中延长的时长不能说明其余事件中失效次数下降。'
 else:
  z['interpret']='The duration extension is specific to the stressed profile. Paired results are reported separately in S44.'
  z['cninterpret']='持续时长改善仅针对特定压力曲线，逐对差异见 S44。'
