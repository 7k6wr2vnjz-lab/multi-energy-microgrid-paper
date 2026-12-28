from _style import *
d=read('08');assert len(d)==496
z=d.pivot(index=['investment','rule'],columns='hours',values='passes')
f=fig(3.75);a=f.add_axes([.167,.15,.458,.68]);b=f.add_axes([.740,.207,.241,.564])
title(f,.012,'Outage duration and service limits','A');title(f,.675,'Loss ratios at 48 h','B')
for i,k in enumerate(P):
 for j,r in enumerate(P[1:]):
  y=i*3+j;v=np.where(z.loc[k,'POOL'].values==0,2,1-z.loc[k,r].values)
  bb=np.r_[0,np.flatnonzero(np.diff(v))+1,len(v)]
  for l,h in zip(bb[:-1],bb[1:]):
   c=[TE,'#F0BC63',NAV][v[l]]
   a.barh(y,h-l,left=l+35.5,color=c,height=.89,edgecolor='white',lw=.2)
   if h-l>=6:a.text((l+h)/2+35.5,y,f'{l+36}–{h+35}',ha='center',va='center',color=NAV if v[l]==1 else WH,fontsize=7.25)
  a.text(35.0,y,r,ha='right',va='center',fontsize=7.7)
 a.text(28.8,i*3+1,k,color=cols[i],weight='bold',ha='right',va='center',fontsize=8.15)
 if i:a.axhline(3*i-.5,c=WH,lw=1.7)
a.set(ylim=(11.6,-.6),xlim=(35.5,66.5),xticks=[36,40,44,48,52,56,60,64,66],yticks=[],xlabel='Interruption duration (h)');a.spines['left'].set_visible(False)
legend(f,[pat.Patch(fc=c,label=k)for c,k in zip([TE,'#F0BC63',NAV],['Pass','Local excess','Total excess'])],.884,.336)
m=d[d.hours==48].pivot(index='investment',columns='rule',values='ratio').loc[P,P].values
matrix(b,m);b.text(.5,1.155,'Evaluation rule',transform=b.transAxes,ha='center',color=SL)
b.set_xlabel('Rows = investments',labelpad=9,fontsize=8.4)
save(f,'08')
