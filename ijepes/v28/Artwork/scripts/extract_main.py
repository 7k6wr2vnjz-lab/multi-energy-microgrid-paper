from pathlib import Path
import pandas as pd,numpy as np,os,json,shutil
A=Path('analysis26');O=Path(os.environ['W'])/'source_data'
def csv(x,name):x.to_csv(O/(name+'.csv'),index=False)
rows=[]
for key,nm in [('train','Planning'),('later','Replay'),('2015','2015')]:
 m=json.load(open(A/f'share_P_{key}.json'))[-1];d=pd.read_csv(A/f'share_P_{key}.csv')
 rows.append([nm,len(d),d.pooled.max(),d.free.max(),m['sum'],d.fixed.max(),*m['b']])
csv(pd.DataFrame(rows,columns='sample n A B C D MG1 MG2 MG3'.split()),'fig01')
csv(pd.DataFrame([['Grid import per site',20,'kW'],['Exchange per active tie',4,'kW'],['CHP electrical',.35,'ratio'],['CHP heat',.45,'ratio'],['Boiler',.90,'ratio'],['Heat pump',3,'COP'],['Critical fraction',.6,'ratio'],['Ordinary fraction',.4,'ratio']],columns=['parameter','value','unit']),'fig02')
rows=[]
for k in ['P','G','cheap']:
 for u in ['foresight','tou','flat','50','70','80','90']:
  d=pd.read_csv(A/f'prep_{k}_{u}.csv')
  for j,n in [('later',302),('2015',68)]:
   r=d[d['sample']==j];assert len(r)==n;rows.append([k,u,j,n,sum(r.status=='exceed')])
csv(pd.DataFrame(rows,columns='plan policy sample n fails'.split()),'fig03')
for src,dst in [('source_data/fig04','fig04'),('source_data/fig05','fig05'),('analysis19/threshold','fig06a'),('analysis19/siting','fig06b'),('source_data/fig06','fig06c'),('source_data/fig07','fig07'),('analysis24/duration','fig08'),('source_data/fig10a','fig09a'),('source_data/fig10bc','fig09bc'),('source_data/fig11_compliance','fig10a'),('source_data/fig11_priority','fig10bc'),('analysis26/paired','figGA'),('source_data/fig08','figS13')]:
 shutil.copy(src+'.csv',O/(dst+'.csv'))
