# H059-H061 post-processing (V1-V3 in PREDICTIONS-v0+33.txt, written before the runs).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def pen(d,strict=True):
    # v0+33: the window ends at the FIRST one-ring sample. The v0+31 refusal (3 lost samples) let a ring be lost for one
    # sample and a different peak be picked up after it: slow gap 9 read +4.27 that way (+4.95 at step 315, one ring at
    # 330, a new peak at -4.27 at 345). strict=False is the v0+32 window, kept to compare.
    s0=-1 if d['dZ'][0]<0 else 1; n=len(d['t']); stop=next((i for i in range(1,n) if not d['two'][i]),n) if strict else n
    idx=[i for i in range(stop) if d['two'][i] and d['dZc'][i] is not None]
    p=max(-s0*d['dZc'][i] for i in idx); i=min(idx,key=lambda k:abs(d['dZc'][k]))
    return {'penetration':round(p,3),'crossings':crossings(d['t'],d['dZc'],d['two']),'t_closest':d['t'][i],'head':round(abs(d['dRc'][i]),3),'i':i}
reg=lambda q:'never' if q<-2 else ('reach' if q<=0 else 'cross')
out={}
S=[]
for g in (8.5,9,9.5,10):
    r={'gap':g}|pen(J('h059-slow-gap-%g'%g)); r['regime']=reg(r['penetration']); S.append(r)
for r in S: f=pen(J('h051-quarter-gap-%g'%r['gap']))['penetration']; r['fast_penetration']=f; r['fast_regime']=reg(f)   # strict on both sides
out['slow']=S; out['V1']=S[0]['regime']=='never' and S[-1]['regime']=='cross'
out['slow_same_regimes_as_fast']=all(r['regime']==r['fast_regime'] for r in S)
R=[]
for g in (9,10,11,12):
    r={'gap':g,'unscaled':round(g/1.5,3)}|pen(J('h060-resolved-gap-%g'%g)); r['pen_unscaled']=round(r['penetration']/1.5,3); r['regime']=reg(r['pen_unscaled']); R.append(r)
out['resolved']=R; out['V2']=any(r['regime']!='cross' for r in R) and any(r['regime']=='cross' for r in R)
cr=[r['unscaled'] for r in R if r['regime']=='cross']; nc=[r['unscaled'] for r in R if r['regime']!='cross']
out['resolved_switch']=[max(nc) if nc else None, min([c for c in cr if not nc or c>max(nc)],default=None)]
X=[]; SC={s['gap']:s for s in J('h055-v32')['scaled']}
for g,g96 in ((17,12.75),(20,15)):
    r={'gap':g,'unscaled':g/2}|pen(J('h061-x2-gap-%g'%g)); r['pen_unscaled']=round(r['penetration']/2,3); r['pen96_unscaled']=SC[g96]['pen_over_1.5']; r['diff']=round(r['pen_unscaled']-r['pen96_unscaled'],3); X.append(r)
out['x2']=X; out['V3']=all(abs(r['diff'])<0.5 for r in X)
# the strict window applied back to every earlier run measured with the loose one
BACK={}
for n in ['h051-quarter-gap-%g'%g for g in (8.5,8.75,9,9.25,9.5,9.75,10,10.25,10.5,10.75,11)]+['h053-core15-gap-8','h053-core15-gap-9','h053-core25-gap-10','h053-core25-gap-11',
          'h057-core25-gap-11.5','h057-core25-gap-12','h057-core25-gap-12.5']+['h055-scaled-gap-%g'%g for g in (12.75,13.125,13.5,13.875,14.25,14.625,15,15.375,15.75)]+['h047-fine-'+k for k in ('gap-7','gap-8','gap-9','gap-9.5','gap-10','gap-12','gap-14','re300-gap-9','re300-gap-10','unequal-gap-9','unequal-gap-10','unequal-gap-12')]:
    d=J(n); a=pen(d,False)['penetration']; b=pen(d,True)['penetration']; BACK[n]={'loose':a,'strict':b,'changed':abs(a-b)>1e-9}
out['backcheck']=BACK
import numpy as np
qg=[8.5,8.75,9,9.25,9.5,9.75,10,10.25,10.5,10.75,11]; qs=[BACK['h051-quarter-gap-%g'%g]['strict'] for g in qg]
rg=[reg(x) for x in qs]; out['h051_strict']=dict(zip([str(g) for g in qg],qs))
out['h051_reach_step']=[max(g for g,r in zip(qg,rg) if r=='never'),min(g for g,r in zip(qg,rg) if r!='never')]
out['h051_cross_step']=[max(g for g,r in zip(qg,rg) if r!='cross'),min(g for g,r in zip(qg,rg) if r=='cross')]
out['h051_regime_breaks']=sum(1 for a,b in zip(rg,rg[1:]) if ['never','reach','cross'].index(b)<['never','reach','cross'].index(a))
P47=J('h047-penetration')['rows']; hs=np.array([r['head_half_max'] for r in P47]); ps=np.array([BACK['h047-fine-'+r['event']]['strict'] for r in P47])
rk=lambda a:np.argsort(np.argsort(a)); out['h047_spearman_strict']=round(float(np.corrcoef(rk(hs),rk(ps))[0,1]),3); out['h047_spearman_loose']=J('h047-penetration')['spearman']
out['backcheck_changed']=[k for k,v in BACK.items() if v['changed']]
json.dump(out,open(os.path.join(EV,'h059-v33.json'),'w'))
for k in ('slow','resolved','x2'):
    for r in out[k]: print(k,{q:r[q] for q in r if q not in ('i',)})
print({k:v for k,v in out.items() if k not in ('slow','resolved','x2')})
