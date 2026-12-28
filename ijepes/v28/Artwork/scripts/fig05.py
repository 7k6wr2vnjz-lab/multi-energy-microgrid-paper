from _style import *
d=read('05');f=fig(3.32)
for j,(t,k1,k2,h,lim,l1,l2,unit) in enumerate([('POOL under graded limits','POOL_system','POOL_worst',1,2.16,'System','Worst zone','Minimum loss ratio'),('Equal limits at each microgrid','Y_member_kWh','Net2_member_kWh',2/3,1.44,'Full year','Net peak','Worst-member CVaR (kWh)')]):
 r=d[d[k2]>h+1e-6].copy();assert len(r)==[8,10][j];r=r.sort_values('date')
 a=f.add_axes([.093+j*.495,.17,.386,.64]);title(f,.01+.50*j,t,'AB'[j]);y=np.arange(len(r))
 a.axvspan(h,lim,color='#FCF2EA');a.axvline(h,c=OR,lw=1,ls='--');a.hlines(y,r[k1],r[k2],lw=1.4,color='#99ACBA')
 a.scatter(r[k1],y,marker='o',s=24,fc=WH,ec=BL,lw=1.3,zorder=3,clip_on=False)
 a.scatter(r[k2],y,marker='D',s=20,color=OR,zorder=4)
 a.set_yticks(y,pd.to_datetime(r.date).dt.strftime('%d %b'));a.set_ylim(len(r)-.5,-.5);a.set_xlim(0,lim);a.tick_params(axis='y',length=0,pad=7);a.spines['left'].set_visible(False)
 a.set_xticks([0,.5,1,1.5,2] if j==0 else [0,.33,2/3,1,1.33],['0','0.5','1','1.5','2'] if not j else ['0','0.33','2/3','1','1.33'])
 a.set_xlabel(unit);grid(a,'x')
 legend(f,[item(l1,BL,'o','',WH),item(l2,OR,'D',''),item('Limit',OR,'','--')],.86,.26+.49*j)
save(f,'05')
