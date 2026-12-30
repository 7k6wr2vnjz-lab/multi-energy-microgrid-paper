"""Rebuild annual graphical abstract data, event 19 differences and full feeder portfolios."""
from pathlib import Path
import csv,json,sys
import pandas as pd, numpy as np
q=Path('r32')
folder=Path(sys.argv[1]);source=Path('verification/work/revision_v10')
sel=[]
cross=pd.read_csv(q/'cross.csv')
for rule in ['PC','GC']:
 z=json.loads((q/f'ann_{rule}.json').read_text())
 v=pd.read_csv(q/f'ann_{rule}.csv')
 for d in ['2019-01-15','2019-01-16','2019-01-17']:
  sel.append([rule,d,v.loc[v.date==d,'grade'].iloc[0],z['K'][1][3],sum(x[3] for x in z['K']),z['cost'],2*cross.loc[(cross.plan==rule)&(cross.rule=='PC'),'ratio'].max(),v.loc[v['sample']=='train','grade'].max()])
pd.DataFrame(sel,columns=['rule','date','ratio','battery2','battery_total','cost','system_cvar','zonal_peak']).to_csv(folder/'figGA.csv',index=False)
a=pd.read_csv(folder/'fig06.csv')
e=a.groupby(['zone','policy']).ENS_kWh.sum().unstack()
k=a.groupby(['zone','policy']).CHP_kW.mean().unstack()
pd.DataFrame({'POOL_CHP':k.POOL,'GRAD_CHP':k.GRAD,'change_CHP':k.GRAD-k.POOL,'POOL_ENS':e.POOL,'GRAD_ENS':e.GRAD,'change_ENS':e.GRAD-e.POOL}).to_csv(q/'event19.csv')
rows=[]
for name in ['base','bat','lag','lag_b','warm']:
 for p in 'PG':
  path=source/f'feeder_{p}_plan.json' if name=='base' else (Path('r30/bat') if name=='bat' else Path('r31/mix')/name)/f'{p}0.json'
  K=np.array(json.loads(path.read_text())['K'])
  if name=='base': assert np.max(abs(K[:,0]-k['POOL' if p=='P' else 'GRAD'].values))<1e-6
  for i,line in enumerate(K):rows.append([name,p,i+1,*line])
pd.DataFrame(rows,columns='case plan zone CHP_kW boiler_kW HP_kW battery_kWh thermal_kWh'.split()).to_csv(q/'feeder_capacity.csv',index=False)
