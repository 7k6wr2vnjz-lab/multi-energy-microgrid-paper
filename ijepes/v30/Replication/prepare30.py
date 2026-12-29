from pathlib import Path
import pandas as pd,numpy as np,sys,io,json,hashlib
p=Path(sys.argv[1]);Path('r30').mkdir(exist_ok=True)
cols=lambda de:[i+'_'+j for i in [de,'ES','FR'] for j in ['load_actual_entsoe_transparency','solar_generation_actual','wind_onshore_generation_actual']]
def read(f,de):
 df=pd.read_csv(f,usecols=['utc_timestamp']+cols(de),index_col='utc_timestamp')
 df.index=pd.to_datetime(df.index,utc=True);return df[cols(de)]
anchor=read(p,'DE_LU').loc['2019-10-01'];factor=np.array([6,9,2,7,7,2.5,8,5,3])/np.where(np.arange(9)%3==0,anchor.mean(),anchor.max())
hist=pd.read_csv('verification/work/revision/data/profiles.csv',index_col=0);hist.index=pd.to_datetime(hist.index,utc=True)
assert abs(hist.loc['2019-10-01'].values-anchor.values*factor).max()<1e-8;print('anchor diff',abs(hist.loc['2019-10-01'].values-anchor.values*factor).max(),factor)
df=read(p,'DE').loc['2017']
assert len(df)==8760 and df.index.is_unique
print(df.isna().sum(),df.min(),df.max())
for c in df.columns[::3]:
 a=df[c];print(c,'spikes',sum((a>2*a.shift(1))&(a>2*a.shift(-1))))
df.to_csv('r30/opsd2017.csv')
df=df*factor;df.columns=hist.columns
dates=df.index.normalize();df=df.loc[df.notna().all(axis=1).groupby(dates).transform('all')]
assert df.min().min()>=0;print('days',len(df)//24)
df.to_csv('r30/year.csv')
Path('r30/factors.json').write_text(json.dumps(factor.tolist()))
