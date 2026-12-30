"""Recompute V32 numerical comparisons from exported files using the Python standard library.
These checks verify stored solutions, summaries, paired counts and analytical bounds.
A fresh optimization run is required to independently validate LP optimality.
"""
from pathlib import Path
from collections import Counter
from itertools import product
import csv,json,math
if not __debug__:raise RuntimeError('Use Python without -O')
D=Path('r32')
def csvfile(path):
    with Path(path).open(newline='',encoding='utf-8') as fi:return list(csv.DictReader(fi))
def rows(stem):return csvfile(D/(stem+'.csv'))
def read(stem):return json.loads((D/(stem+'.json')).read_text())
def near(x,y,tol=1.e-6):assert abs(float(x)-float(y))<=tol,(x,y)
def columns(ls,key):return [float(r[key]) for r in ls]
def bydate(a):return {r['date']:float(r['grade']) for r in a}
T=1.000005
sizes={'train':359,'later':302,'2017':363}
days=['2019-01-15','2019-01-16','2019-01-17']
def annual():
    ref=None
    for name,counts in [('P',(7,5,18)),('G',(0,0,10)),('PC',(3,0,12)),('PE',(3,0,12)),('GC',(0,0,10)),('GE',(0,0,10))]:
        r=rows('ann_'+name)
        assert len(r)==len(bydate(r))==1024 and Counter(a['sample'] for a in r)==sizes
        ids={(a['sample'],a['date']) for a in r}
        if ref is None:ref=ids
        assert ids==ref
        for tag,n in zip(sizes,counts):
            v=[a for a in r if a['sample']==tag]
            assert sum(x>T for x in columns(v,'grade'))==n
        for a in r:
            failed=float(a['grade'])>T
            assert failed==bool(a['pool_if_failed'])
            status='pass' if not failed else ('system' if float(a['pool_if_failed'])>T else 'local')
            assert status==a['status']
        if len(name)==1:continue
        z=read('ann_'+name)
        near(z['cost'],124779.4145323,1e-5);near(z['cap'],z['cost'],1e-5)
        assert len(z['train'])==359 and z['residual']<1e-6 and len(z['econ'])==12
        near(sum(z['econ'].values()),365)
        near(max(z['train']),z['t']);near(z['achieved'],z['t'])
        near(z['t'],{'PE':.0497138099,'PC':.4971380993,'GE':.1,'GC':1}[name])
        near(sum(k[3] for k in z['K']),9.791924368,2e-6)
        near(z['K'][1][3],.57840258 if name[0]=='P' else 1.43527248)
        q=read('ann_'+name[0]+'C')
        for u,v in zip(z['K'],q['K']):
            for x,y in zip(u,v):near(x,y)
        if name[0]=='P':
            assert [a['date'] for a in r if a['sample']=='train' and a['status']!='pass']==days
            b=rows('bounds_'+name)
            assert [a['date'] for a in b]==days
            for a,lb in zip(b,[1.775,1.279,1.238]):
                near(a['lower_bound'],lb,.00051);near(a['optimum'],z['t'])
                assert float(a['error'])<1e-6 and float(a['cost'])<=z['cap']+2.e-5
                assert float(a['relaxed_risk'])<=z['t']+1.01e-7
                assert float(a['lower_bound'])<=bydate(r)[a['date']]+1e-6
    print('PASS six annual designs, 6,144 date checks, six alternative-optimum lower bounds')
    for name,expect in [('ann_', (3.938,4.044,14.401,14.678)),('reference',(3.907,3.988,14.314,14.323))]:
        scores=[]
        for key in ['PC','GC']:
            r=rows(name+key) if name=='ann_' else csvfile('r31/day/'+key+'_2.csv')
            v=[a for a in r if a['sample']=='2017' and float(a['grade'])>T]
            assert len(v)==(12 if key=='PC' else 10)
            assert sum(float(a['pool_if_failed'])>T for a in v)==7
            scores.append(bydate(v))
        p,g=scores
        assert p.keys()-g.keys()=={'2017-12-04','2017-12-05'} and g.keys()<=p.keys()
        assert all(g[k]>p[k] and k.startswith('2017-01-') for k in g)
        actual=[max(v.values()) for v in scores]+[sum(x-1 for x in v.values()) for v in scores]
        for a,b in zip(actual,expect):near(a,b,.00051)
    print('PASS 2017 breach dates, types and severities in both cost models')
def allocations():
    d=read('dual');j=read('common')
    near(sum(d['joint']),3.581284665)
    for a,b in zip(d['joint'],j['frozen'][1]):near(a,b)
    for v in zip(*d['dual']):near(sum(v),1);assert min(v)>=-1.e-6
    for obj in ['separate','binary']:near(sum(d[obj]),sum(d['joint']))
    for name,counts in [('frozen',[0,0,11]),('joint',[0,0,10])]:
        a=[v for v in rows('frozen') if v['case']==name]
        assert len(a)==len(set(v['date'] for v in a))==1024
        for tag,n in zip(sizes,counts):assert sum(float(v['ratio'])>T for v in a if v['sample']==tag)==n
    z=rows('prefix');assert len(z)==len({(a['rule'],a['date']) for a in z})==2048
    for key in ['PC','GC']:
        r=bydate(rows('ann_'+key))
        for a in [v for v in z if v['rule']==key]:
            near(a['known'],a['shared'],1.e-8);near(a['shared'],r[a['date']])
            assert float(a['residual'])<1.e-6
        for v in [a for a in rows('mechanism') if a['rule']==key and a['site']=='2' and a['date'] in days]:
            h=int(v['last'])-int(v['first'])+1
            k=read('ann_'+key)['K'][1]
            near(v['chp'],.35*h*k[0])
            near(v['battery'],min(.5*h,.76)*k[3])
            gap=max(0,float(v['critical'])-sum(float(v[x]) for x in ['renewable','chp','battery']))
            near(gap,v['isolated_ens']);near(gap*2/3,v['site_risk'])
            near(gap*2/3/float(v['budget']),r[v['date']])
    print('PASS common allocation, transfer, isolated-site balance and 2,048 shared decisions')
def plots():
    a=csvfile('Artwork/source_data/fig06.csv')
    assert len(a)==2304 and {(x['policy'],int(x['zone']),int(x['end_hour'])) for x in a}==set(product(['POOL','EQ','PROP','GRAD'],range(1,9),range(1,73)))
    portfolio=rows('feeder_capacity')
    assert len(portfolio)==len({(x['case'],x['plan'],x['zone']) for x in portfolio})==80
    v=rows('event19')
    for r in v:
        for p in ['POOL','GRAD']:
            b=[x for x in a if x['policy']==p and x['zone']==r['zone']]
            assert len(b)==72
            near(sum(columns(b,'ENS_kWh')),r[p+'_ENS'])
            k,=[q for q in portfolio if q['case']=='base' and q['plan']==p[0] and q['zone']==r['zone']]
            near(k['CHP_kW'],r[p+'_CHP'])
            for x in b:near(x['CHP_kW'],k['CHP_kW'])
        for col in ['ENS','CHP']:near(float(r['GRAD_'+col])-float(r['POOL_'+col]),r['change_'+col])
    near(sum(columns(v,'POOL_ENS')),2515.31,.005)
    near(sum(columns(v,'GRAD_ENS')),2512.8,.005)
    ga=csvfile('Artwork/source_data/figGA.csv')
    assert {(x['rule'],x['date']) for x in ga}==set(product(['PC','GC'],days))
    for x in ga:
        key=x['rule'];z=read('ann_'+key)
        near(x['battery_total'],sum(k[3] for k in z['K']));near(x['battery2'],z['K'][1][3])
        near(x['ratio'],bydate(rows('ann_'+key))[x['date']]);near(x['cost'],z['cost'])
    print('PASS figure inputs, event 19 and all 80 zonal equipment rows')
def feeder():
    profiles=['2017-01-'+x for x in ['04','11','18','25']]
    branches=['7-8','18-21']
    cols=['branch','date','start','hours']
    def key(v):return (v['branch'],v['date'],int(v['start']),int(v['hours']))
    cases=set(product(branches,profiles,range(0,25,3),[12,24,30,36,42,48,54,60,66]))
    f=rows('holdout')
    assert len(f)==1296 and {(key(a),a['plan']) for a in f}==set(product(cases,'PG'))
    success={p:set() for p in 'PG'}
    for a in f:
        plan=a['plan']
        if float(a['heatgap'])>1e-6:
            assert a['status']=='heat' and a['passed']=='False' and not a['ac_ok']
            continue
        assert float(a['lp_error'])<1e-6
        ok=max(float(a[k]) for k in ['mismatch','volt','pviol','qviol','heatviol','ramp'])<=1e-6 and float(a['loading'])<=1.000001
        assert ok and a['ac_ok']=='True'
        if float(a['grade'])<=T:
            assert a['status']=='pass' and a['passed']=='True'
            success[plan].add(key(a))
        else:
            assert a['status']=='local' and float(a['pool_if_failed'])<=T and a['passed']=='False'
    assert success['P']<=success['G']
    diff=success['G']-success['P']
    assert Counter((x[0],x[1]) for x in diff)=={('18-21',profiles[0]):49,('18-21',profiles[1]):34}
    for p,n in zip('PG',[14,97]):
        assert Counter(x[0] for x in success[p])=={'7-8':162,'18-21':n}
        for br in branches:assert sum(a['branch']==br and a['plan']==p and a['status']=='heat' for a in f)==162
    assert sum(bool(x['grade']) for x in f)==648
    b=rows('intact');assert len(b)==8 and min(columns(b,'pmin'))>0 and max(columns(b,'pmax'))<5000 and max(columns(b,'qabs'))<3000
    assert max(columns(b,'residual'))<1e-6 and max(columns(b,'loading'))<=1 and min(columns(b,'vmin'))>=.95 and max(columns(b,'vmax'))<=1.05
    h=read('expansion')
    near(h['pool'],h['base']['objective'],.0001);near(h['cap']-h['pool'],185.54,.005)
    assert h['expansion']['objective']<=h['cap']+.001 and h['expansion']['error']<1e-6
    delta=sum(a[0]-b[0] for a,b in zip(h['expansion']['K'],h['base']['K']))
    near(delta,h['expansion']['extra_input']);assert delta<1.63
    z=rows('island')
    assert len(z)==648 and {key(a) for a in z}==cases
    for a in z:
        assert all((a[p]=='True')==(key(a) in success[p]) for p in 'PG')
        assert float(a['G_loss'])<=float(a['expanded_loss'])+1e-6
        assert float(a['expanded_loss'])<=float(a['P_loss'])+1e-6
        assert float(a['added_kW'])>=delta
    b=[a for a in z if key(a) in diff]
    for col,counts in [('P_loss',[34,14]),('expanded_loss',[34,13])]:
        assert Counter(a['date'] for a in b if float(a[col])>float(a['allowance'])*T)==dict(zip(profiles[:2],counts))
    v,=[a for a in b if key(a)==('18-21',profiles[0],12,60)]
    near(v['minimum_kW'],773.996891);near(v['expanded_loss'],384.664532)
    older=csvfile('r30/feeder2017.csv')
    a,b=[{r['event'] for r in older if r['plan']==p and r['status']=='pass'} for p in 'PG']
    assert a==b and len(a)==356
    print('PASS 648 paired feeder cases, 648 AC checks, 83 gains and 47 expansion exclusions')
def reverse():
    x=rows('cross')
    assert len(x)==2872
    dates={r['date'] for r in rows('ann_PC') if r['sample']=='train'}
    assert {(r['plan'],r['rule'],r['date']) for r in x}==set(product(['PC','GC'],['PC','GC','PE','GE'],dates))
    by={(r['plan'],r['rule'],r['date']):float(r['ratio']) for r in x}
    gg=csvfile('Artwork/source_data/figGA.csv')
    for pol,n in [('PC',.99427619868),('GC',1.43987121544)]:
        v=max(by[pol,'PC',d] for d in dates)*2
        near(v,n)
        z=bydate(rows('ann_'+pol))
        for d in dates:near(z[d],by[pol,'GC',d])
        for a in gg:
            if a['rule']==pol:
                near(v,a['system_cvar']);near(max(z[d] for d in dates),a['zonal_peak'])
        mech=[a for a in rows('mechanism') if a['date']=='2019-01-24' and a['rule']==pol]
        assert len(mech)==3
        near(sum(max(0,float(a['critical'])-sum(float(a[q]) for q in ['chp','battery','renewable'])) for a in mech)*2/3,v)
        near(2*by[pol,'PC','2019-01-24'],v)
        near(max(by[pol,'PE',d] for d in dates)*2,n/10)
    b=rows('reverse')
    assert len(b)==4 and {(q['plan'],q['rule']) for q in b}==set(product(['GC','GE'],['PC','PE']))
    for a in b:
        p=read('ann_'+a['plan'])
        assert a['date']=='2019-01-24' and float(a['error'])<1e-6
        assert float(a['cost'])<=p['cap']+.00002 and float(a['relaxed_risk'])<=p['t']+1.01e-7
        near(a['lower_bound'],by['GC',a['rule'],a['date']])
        assert float(a['lower_bound'])>read('ann_'+a['rule'])['t']+.02
    print('PASS 2,872 cross-evaluations, 24 January energy bounds, four reverse lower bounds')

if __name__=='__main__':
    annual();allocations();plots();feeder();reverse()

