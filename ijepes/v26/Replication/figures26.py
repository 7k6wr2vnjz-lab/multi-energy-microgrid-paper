"""Regenerate manuscript figures 1–3 and graphical abstract from source data."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch as Box
import numpy as np,pandas as pd
A=Path('analysis26');out=Path('plots26');out.mkdir(exist_ok=True)
N='#123752';B='#2869A0';G='#007A73';T='#CD542B';K='#4A5D68';gray='#D9E3E6'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.labelcolor':N,'text.color':N,'xtick.color':K,'ytick.color':K,'axes.edgecolor':gray,'axes.spines.top':False,'axes.spines.right':False,'legend.frameon':False,'pdf.fonttype':42,'svg.fonttype':'none','axes.linewidth':.7,'axes.axisbelow':True})
def save(f,name):
 for ext in ['svg','pdf','png']:f.savefig(out/(name+'.'+ext),dpi=450,bbox_inches='tight',pad_inches=.08)
 plt.close(f)
def title(a,s):a.set_title(s,loc='left',fontsize=9.2,fontweight='bold',pad=10,color=N)
def share():
 import json
 f,(a,b)=plt.subplots(1,2,figsize=(7.15,2.52),gridspec_kw={'width_ratios':[1.24,1]});f.subplots_adjust(wspace=.34)
 title(a,'a   Cost of fixing a service contract')
 title(b,'b   Where the allowance is needed')
 groups=['train','later','2015'];labels=['Planning\n359 days','Replay\n302 days','Hindcast\n68 days']
 vals=[];bs=[]
 for name in groups:
  t=pd.read_csv(A/('share_P_'+name+'.csv'))
  data=json.load(open(A/('share_P_'+name+'.json')))[-1]
  vals.append([t.pooled.max(),data['sum'],t.fixed.max()]);bs.append(np.maximum(0,data['b']))
 assert np.allclose([v[1] for v in vals],[3.58128466,1.1068003,4.74589794])
 z=np.array(vals)
 for j,(c,lab) in enumerate(zip([B,G,T],['Pooled','Common, free','Graded'])):
  x=np.arange(3)+.285*(j-1);a.bar(x,z[:,j],color=c,label=lab,width=.245)
  for q,y in zip(x,z[:,j]):a.text(q,y+.13,f'{y:.2f}',ha='center',fontsize=5.7)
 a.set_ylim(0,9);a.set_xticks(range(3),labels,fontsize=7);a.set_ylabel('Minimum total allowance (kWh)')
 a.axhline(2,color=K,lw=.75,ls='--');a.grid(axis='y',color=gray,alpha=.55)
 a.legend(loc='upper center',bbox_to_anchor=(.49,-.185),ncol=3,fontsize=7,columnspacing=.8,handlelength=1,handletextpad=.4)
 base=np.zeros(3)
 for j,(c,lab) in enumerate(zip([N,'#378B9A','#F2BB66'],['MG 1','MG 2','MG 3'])):
  v=np.array(bs)[:,j];b.bar(range(3),v,bottom=base,width=.66,color=c,label=lab)
  for i,h in enumerate(v):
   if h>.15:b.text(i,base[i]+.5*h,f'{h:.2f}',fontsize=6.7,color='white' if j<2 else N,ha='center',va='center')
  base+=v
 b.set_ylim(0,5.2);b.set_xticks(range(3),labels,fontsize=7);b.set_ylabel('Common allocation (kWh)');b.grid(axis='y',color=gray,alpha=.6)
 b.legend(loc='upper center',bbox_to_anchor=(.49,-.185),ncol=3,fontsize=7,columnspacing=.65,handlelength=1,handletextpad=.4)
 save(f,'Figure_01')
def network():
 f,a=plt.subplots(figsize=(7.2,2.63));a.axis('off');a.set_xlim(0,11);a.set_ylim(0,4.4)
 def node(x,y,label,c=N,w=1.4):
  a.add_patch(Box((x-w/2,y-.24),w,.48,boxstyle='round,pad=0.02,rounding_size=0.05',edgecolor=c,facecolor='white',lw=1.05,zorder=3))
  a.text(x,y,label,fontsize=7.5,color=c,ha='center',va='center',zorder=4)
 def arrow(x,y,u,v,c=N,bi=False):
  a.annotate('',xy=(u,v),xytext=(x,y),arrowprops=dict(arrowstyle='<->' if bi else '->',lw=1.15,color=c,shrinkA=1,shrinkB=1))
 a.text(0,4.15,'a   Interconnection',fontweight='bold',fontsize=9.5)
 a.text(3.93,4.15,'b   Energy conversion within one microgrid',fontweight='bold',fontsize=9.5)
 a.axvline(3.57,lw=.7,c=gray)
 for x,y,t in [(1.63,3.48,'Grid'),(.65,2,'MG 1'),(2.62,2,'MG 2'),(1.63,.57,'MG 3')]:node(x,y,t,B,1.1)
 for x in [.65,2.62]:arrow(1.63,3.2,x,2.28,B);arrow(x,1.72,1.63,.85,B,True)
 arrow(1.23,2,2.04,2,T,True)
 a.text(1.63,1.43,'4 kW / tie',fontsize=7,ha='center')
 a.text(1.63,.02,'Grid import up to 20 kW per site',ha='center',fontsize=7)
 node(4.55,2.25,'Gas',K,1.13);node(6.25,2.75,'CHP',K,1.08);node(6.25,1.18,'Boiler',K,1.08)
 arrow(5.13,2.37,5.69,2.75,K);arrow(5.13,2.1,5.69,1.18,K)
 for y,c in [(3.3,B),(.65,T)]:a.plot([5.95,10.45],[y,y],lw=1.8,c=c)
 arrow(6.25,3.01,6.25,3.32,B);arrow(6.25,.92,6.25,.63,T)
 a.plot([6.82,7.28],[2.75,2.75],c=T,lw=1.1);arrow(7.28,2.75,7.28,.64,T)
 for x,y,t,c in [(6.87,3.05,'0.35',B),(7.55,2.23,'0.45',T),(6.76,.77,'0.90',T)]:a.text(x,y,t,color=c,fontsize=7,ha='center')
 node(8.55,1.98,'Heat pump',G,1.45);arrow(8.55,3.3,8.55,2.26,B);arrow(8.55,1.71,8.55,.62,T)
 a.text(8.72,1.22,'COP 3',fontsize=7,color=G)
 for y,c,t in [(3.3,B,'Battery'),(.65,T,'Heat store')]:
  node(10.22,2.53 if y>1 else 1.42,t,c,1.37);arrow(10.22,y,10.22,2.8 if y>1 else 1.15,c,True)
 a.text(8.3,3.55,'Power • grid, renewables and ties',ha='center',color=B,fontsize=7.7)
 a.text(8.3,.22,'Heat • local demand and rejection',ha='center',color=T,fontsize=7.7)
 save(f,'Figure_02')
def prepare():
 policies=['foresight','tou','flat','50','70','80','90'];labels=['Full foresight','Time of use','Flat tariff','SOC ≥ 50%','SOC ≥ 70%','SOC ≥ 80%','SOC ≥ 90%']
 f,aa=plt.subplots(1,3,figsize=(7.15,2.55),sharey=True);f.subplots_adjust(wspace=.22)
 for j,(a,p,l) in enumerate(zip(aa,['P','G','cheap'],['a   POOL','b   GRAD','c   Low battery cost'])):
  title(a,l);a.set_xlim(0,118);a.set_xticks([0,50,100]);a.set_yticks(range(7),labels);a.tick_params(length=0,pad=4);a.grid(axis='x',color=gray,alpha=.6)
  for i,(s,n,c,lab) in enumerate([('later',302,B,'Later days (302)'),('2015',68,T,'2015 days (68)')]):
   counts=[]
   for u in policies:
    d=pd.read_csv(A/f'prep_{p}_{u}.csv');d=d[d['sample']==s];assert len(d)==n and set(d.status)<=set(['pass','exceed'])
    counts.append((d.status=='exceed').sum())
   y=np.arange(7)+.175*(2*i-1);vals=np.array(counts)*100/n
   a.barh(y,vals,height=.28,color=c,label=lab)
   for yy,x,num in zip(y,vals,counts):a.text(x+1.3,yy,str(num),fontsize=6.5,va='center',color=c)
 aa[0].invert_yaxis();aa[1].set_xlabel('Days exceeding the limit (%)')
 aa[1].legend(ncol=2,fontsize=7.3,loc='upper center',bbox_to_anchor=(.5,-.22))
 save(f,'Figure_03')
def abstract():
 f,(a,b)=plt.subplots(1,2,figsize=(8,2.78),gridspec_kw={'width_ratios':[1,1.45]});f.subplots_adjust(wspace=.28)
 data=pd.read_csv('new_results/cross_summary.csv').iloc[:4];assert list(data.failures)==[0,5,6,8]
 title(a,'One investment, four service tests');a.barh(range(4),data.failures,color=[B,G,G,T],height=.56)
 a.set_yticks(range(4),['Pooled','Equal','Proportional','Graded']);a.set_xlim(0,9.5);a.set_xticks([0,2,4,6,8]);a.invert_yaxis()
 for j,v in enumerate(data.failures):a.text(v+.22,j,str(v),va='center',fontweight='bold')
 a.set_xlabel('Failed days out of 302');title(b,'One profile, two failure thresholds')
 d=pd.read_csv('analysis24/duration.csv');b.axhline(1,c=K,ls='--',lw=.9);b.axvspan(38.5,52.5,color='#FDEAD8')
 for i,j,c,l in [('POOL','GRAD',T,'Pooled plan • graded test'),('GRAD','GRAD',G,'Graded plan • graded test'),('POOL','POOL',B,'Pooled plan • pooled test')]:
  z=d[(d.investment==i)&(d.rule==j)&(d.hours<=57)];b.plot(z.hours,z.ratio,color=c,label=l,lw=1.6)
 b.set_xticks([36,39,45,49,53,57]);b.tick_params(axis='x',labelsize=7);b.set_xlabel('Outage duration (h) • 9 Jan 2019, onset 03:00');b.set_ylabel('Minimum loss / allowance');b.legend(loc='upper left',fontsize=6.6);b.set_ylim(.45,1.95)
 save(f,'Graphical_Abstract')
if __name__=='__main__':share();network();prepare();abstract()
