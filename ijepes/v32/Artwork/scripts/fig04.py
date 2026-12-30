from _style import *
d=read('04');d=d[d.level>=0]
f=fig(3.04);title(f,.008,'Severity on 359 planning days','A',.934);title(f,.535,'Days above a local limit','B',.934)
a=f.add_axes([.085,.19,.378,.548]);b=f.add_axes([.673,.217,.314,.513])
Z={k:d[d.rule==k].sort_values('level') for k in d.rule.unique()}
assert np.allclose(Z['GC'].train_worst,Z['GE'].train_worst)
x=Z['GC'].ceiling.to_numpy()
a.axvspan(x[2]-.084,x[2]+.084,color='#D5E1E6',zorder=0)
a.axhline(1,c=SL,ls=(0,(3,2)),lw=.9)
a.text(304.9,1.115,'Limit',ha='right',color=SL,fontsize=7.7)
for k,col,ma,style,lab,sz in [('PC',BL,'o','-','Pooled CVaR',6.1),('PE',OR,'s','--','Pooled EENS',3.4),('GC',TE,'D','-','Zonal, both',4.25)]:
 v=Z[k].train_worst.to_numpy()
 a.plot(x,v,lw=1.4,color=col,marker=ma,linestyle=style,label=lab,mew=.85,mec=col,mfc=WH if k=='PC' else col,ms=sz,zorder=3)
a.annotate('1.805',(x[2],Z['PC'].train_worst.iloc[2]),(301.16,2.35),fontsize=7.8,weight='bold',color=BL,arrowprops=dict(arrowstyle='-',color=SL,lw=.7,shrinkB=4))
a.set(xticks=[299,300,301,302,303,304],yticks=[0,1,2,3],xlim=(298.12,305.04),ylim=(-.18,3.52),xlabel='Planning cost ceiling (CU)',ylabel='Maximum zonal ratio')
grid(a);a.ticklabel_format(style='plain',axis='x',useOffset=False)
a.legend(loc='upper center',bbox_to_anchor=(.51,1.259),ncol=3,fontsize=7.05,columnspacing=.88,handlelength=1.6,handletextpad=.4)
b.set(xlim=(-.51,4.51),ylim=(6.3,-.6))
keys=['PC','PE','GC'];labels=['Pooled CVaR','Pooled EENS','Zonal, both']
for i,(tag,txt) in enumerate([('train','Planning'),('2017','2017')]):
 b.text(-.58,-.14+3.56*i,txt,color=SL,fontsize=7.7,ha='left',va='bottom',weight='bold',transform=b.get_yaxis_transform())
 for j,k in enumerate(keys):
  y=j+i*3.56
  assert np.all(Z['GC'][tag].values==Z['GE'][tag].values)
  for z,v in enumerate(Z[k][tag].values):
   c=mpl.colors.to_hex(mpl.colors.LinearSegmentedColormap.from_list('scale',['#F2F5F8','#99B8CD','#1E507A'])(float(v)/17))
   b.add_patch(pat.Rectangle((z-.49,y-.48),.98,.96,fc=c,ec='white',lw=.6))
   b.text(z,y,str(v),va='center',ha='center',color=WH if v>=12 else NAV,weight='bold',fontsize=8)
b.set_yticks([0,1,2,3.56,4.56,5.56],labels*2,fontsize=7.45)
b.set_xticks(range(5),[f'{v:.1f}' for v in x],fontsize=7.05)
b.spines[:].set_visible(False);b.tick_params(length=0);b.set_xlabel('Planning cost ceiling (CU)')
save(f,'04')
