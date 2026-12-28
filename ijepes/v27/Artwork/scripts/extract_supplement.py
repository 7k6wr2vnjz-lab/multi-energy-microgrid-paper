from pathlib import Path
import json,os,hashlib,numpy as np,pandas as pd,shutil
root=Path(__file__).resolve().parents[1]
w=Path(os.getenv('PROJECT_HISTORY',str(Path.home()/'Documents/Codex/2026-12-17/new-chat')))/'work'
a=w/'revision';b=a/'data';c=w/'revision_v8';e=w/'revision_v6';g=w/'revision_v10';h=w/'revision_v11';m=w/'revision_v14_science';z=w.parent/'outputs'
s=root/'source_data'
key=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
pics=[a/'figures'/('Fig'+v+'.png') for v in ['07_data_preparation','08_scalability','09_annual_economics','10_stress_hindcast']]+[z/'v8_assets/Figure_12.png',z/'v11_assets/Figure_05.png',z/'v11_assets/Figure_13.png',a/'figures/Fig03_profiles_calibration.png']+sorted((z/'v14_assets').glob('Fig_S2*.png'))
rows=[]
for i,u in enumerate(pics,1):
 assert key(u)==key(Path(os.environ['S26'])/f'Figures/Supplement/Figure_S{i:02}.png')
 rows.append([i,u.relative_to(w.parent),key(u),key(u.with_suffix('.pdf'))])
pd.DataFrame(rows,columns=['figure','historical_path','png_sha256','pdf_sha256']).to_csv(root/'history.csv',index=False)
def get(path):return json.loads(path.read_text())
def save(x,k):pd.DataFrame(x).to_csv(s/f'figS{k}.csv',index=False)
prof=pd.read_csv(b/'profiles.csv',index_col=0);prof.index=pd.to_datetime(prof.index,utc=True)
v=prof.loc['2020-07-07','3_load']/get(b/'base.json')['public_data_source']['scales'][2]['load_kW_per_source_MW']/1000
save({'hour':np.arange(24),'GW':v,'RTE':[49.208 if j==17 else np.nan for j in range(24)]},'01a')
t=pd.read_csv(b/'timing.csv').query("name=='L' and shift==0");u=pd.read_csv(b/'flat.csv').query("name=='L'")
save([dict(price=n,soc=x.charge.mean()*100,failures=sum(x.Mfix>2/3+1e-6)) for n,x in [('TOU',t),('Flat',u)]],'01b')
save(pd.read_csv(a/'benchmark_summary.csv')[['n','top','method','wall_s','calls','peak_rss_mib']],'02')
save(pd.read_csv(a/'representative_days.csv')[['date','weight_days']],'03a')
r=[]
for k in ['base','extended']:
 j=get(a/f'Annual-{k}.json');r.append(dict(plan=k,capital=j['annual_capital'],operation=j['annual_operation'],**dict(zip(['CHP','Boiler','HP','Battery','Thermal'],np.sum(j['K'],axis=0)))))
save(r,'03b');save(pd.read_csv(a/'annual_replay_summary.csv'),'04')
k=get(c/'pooled_plan.json');km=get(e/'coarse/voltage_interval.json')
save([dict(plan=lab,cost=v['objective'],**dict(zip('12345678',np.array(v['K'])[:,0]))) for lab,v in [('POOL',k),('PROP',km)]],'05ab')
save(pd.read_csv(c/'member_audit.csv')[['portfolio','rho']],'05c')
plans=get(b/'all_designs.json');plans['G']=get(b/'gas_design.json')
r=pd.read_csv(h/'corrected_replay_summary.csv');r=r[r.kind=='legacy'].set_index('name').loc[['D','P','E','H','F','Peak2','Net2','Y','G'],['fail_A','masked','max_M']].reset_index()
r['cost']=[plans[n]['J']for n in r.name];save(r,'06')
d=[get(h/f'sens_{k}.json')for k in ['priority_strict','compound_half','priority_mild','compound_double']];base=get(g/'daily_G_screen_plan.json')
save([dict(g=gg,allowance=x['budget'][0],cost=x['objective'],mass=mm,mass_cost=v['objective']) for gg,x,mm,v in zip([.25,.5,.75],[d[0],base,d[2]],[.5,1,2],[d[1],base,d[3]])],'07ab')
save([dict(fixed=x['original_portfolio']['max_ratio'],new=x['reoptimized']['max_ratio']) for x in d],'07c')
save([dict(rate=rate,storage=v[3],chp=v[0])for rate,v in [(0.5,np.array(get(e/'half_battery_cost_3h.json')['K']).sum(0)),(1,np.array(km['K']).sum(0))]],'07d')
save(prof.loc['2019-10-01'],'08a');save(pd.read_csv(b/'calibration.csv'),'08b')
shutil.copy(s/'fig10bc.csv',s/'figS09.csv')
delta=get(g/'diagnostic_P_event19.json')['ens'][3]-get(g/'diagnostic_G_event19.json')['ens'][3]
prem=get(g/'feeder_G_plan.json')['objective']-get(g/'feeder_P_plan.json')['objective']
save([dict(difference=delta,premium=prem)],'10')
save(pd.read_csv(m/'duration_replay_summary.csv')[['duration_h','policy','pooled_feasible','common_graded_feasible','minimax_ratio']],'11')
save(pd.read_csv(m/'scale72_summary.csv'),'12')
