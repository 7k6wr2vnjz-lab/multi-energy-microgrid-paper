from _style import *
d=read('03');f=fig(2.92)
a=f.add_axes([.008,.018,.984,.965]);a.set(xlim=(0,100),ylim=(8.7,-1.18));a.axis('off')
def text(x,y,s,c=NAV,b=False,ha='center',sz=8.2):
 a.text(x,y,s,ha=ha,va='center',weight='bold' if b else 'normal',color=c,fontsize=sz)
labels=['Full foresight','Time of use','Flat tariff','SOC ≥ 50%','SOC ≥ 70%','SOC ≥ 80%','SOC ≥ 90%']
text(.5,-.61,'Preparation',b=True,ha='left',sz=9.4)
for j,s in enumerate(labels):
 if j%2==0:a.axhspan(j+.51,j+1.49,color=PALE,zorder=0)
 text(.55,j+1,s,ha='left')
a.axhline(3.5,color=SL,lw=.55)
for i,(p,lab,c) in enumerate([('P','POOL',BL),('G','GRAD',TE),('cheap','Low-cost battery',VI)]):
 x=17.5+27.55*i
 text(x+13,-.68,lab,c,True,sz=9.6)
 a.plot([x,x+26],[-.31]*2,c=c,lw=1.35)
 for j,(s,n) in enumerate([('later',302),('2015',68)]):
  X=x+13.4*j
  text(X+6.3,.11,'Replay (302)' if not j else '2015 (68)',SL,sz=7.8)
  r=d[(d.plan==p)&(d['sample']==s)];assert len(r)==7
  for l,num in enumerate(r.fails):
   a.barh(l+1,8.1,left=X+.45,color='#DCE6EB',height=.32)
   a.barh(l+1,8.1*num/n,left=X+.45,color=c,height=.32)
   text(X+12.4,l+1,str(num),c if num else SL,num>0,'right',8.3)
text(.55,8.2,'Bar length = share of days exceeding the limit (0–100%).    Numbers = days exceeding the limit.',SL,ha='left',sz=8)
save(f,'03')
