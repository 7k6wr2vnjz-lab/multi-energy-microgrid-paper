from _style import *
d=read('S04');f=fig(2.93)
for j,(key,label) in enumerate([('chronological-2019-20','Replay · 302 days'),('external-2015','Hindcast · 68 days')]):
 title(f,.012+j*.5,label,'AB'[j]);a=f.add_axes([.171+j*.425,.128,.38,.656]);r=d[d.window==key]
 for i,p in enumerate(['Original-Y','Annual-base','Annual-extended']):
  for k,s in enumerate(['base','extended','extended-gas80']):
   v=r[(r.plan==p)&(r.stress==s)].iloc[0];x=v.failures/v.days
   a.add_patch(pat.Rectangle((k-.5,i-.5),1,1,fc=plt.cm.Blues(.05+.9*x**.5),ec=WH,lw=1.45))
   a.text(k,i,f'{int(v.failures)} days\n{x:.1%}',va='center',ha='center',color=WH if x>.33 else NAV,fontsize=8.15)
 a.set(xlim=(-.5,2.5),ylim=(2.5,-.5),xticks=range(3),xticklabels=['Base','Extended','Ext. + Gas80'])
 if not j:a.set_yticks(range(3),['Original Y','Annual base','Annual extended'])
 else:a.set_yticks([])
 a.tick_params(length=0);a.spines[:].set_visible(False);a.xaxis.tick_top()
f.text(.55,.044,'Days above the member allowance',ha='center',color=SL)
save(f,'S04')
