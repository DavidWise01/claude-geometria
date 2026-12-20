# H063-H066 post-processing (W1-W4 in PREDICTIONS-v0+34.txt, written before the runs).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def pen(d):   # the strict window of v33.py: ends at the first one-ring sample
    s0=-1 if d['dZ'][0]<0 else 1; n=len(d['t']); stop=next((i for i in range(1,n) if not d['two'][i]),n)
    idx=[i for i in range(stop) if d['two'][i] and d['dZc'][i] is not None]
    p=max(-s0*d['dZc'][i] for i in idx); i=min(idx,key=lambda k:abs(d['dZc'][k]))
    return {'penetration':round(p,3),'crossings':crossings(d['t'],d['dZc'],d['two']),'t_closest':d['t'][i],'stop_t':d['t'][stop] if stop<n else None}
def pen_cont(d,K=3.0):
    # v0+34 continuity window: follow the rings across a dropout if, when two rings are found again, the separation has
    # moved by no more than K x the median one-sample change so far (the same rings, briefly dimmed below the tracker's
    # 25% strength cut); stop at the dropout if it jumped (a splice: a different peak picked up). K = 3 is my choice (AMBER).
    import statistics
    s0=-1 if d['dZ'][0]<0 else 1; T=len(d['t']); keep=[]; i=0
    while i<T:
        if d['two'][i] and d['dZc'][i] is not None: keep.append(i); i+=1; continue
        if i==0: i+=1; continue
        nxt=next((j for j in range(i+1,T) if d['two'][j] and d['dZc'][j] is not None),None)
        steps=[abs(d['dZc'][b]-d['dZc'][a]) for a,b in zip(keep,keep[1:]) if b==a+1]
        med=statistics.median(steps) if steps else None
        if nxt is None or med is None or not keep or abs(d['dZc'][nxt]-d['dZc'][keep[-1]])>K*med: break
        i=nxt
    p=max(-s0*d['dZc'][k] for k in keep)
    return {'penetration':round(p,3),'last_t':d['t'][keep[-1]]}
reg=lambda q:'never' if q<-2 else ('reach' if q<=0 else 'cross')
out={}
# W2: H052 every-step windows, strict, against the strict 10-step values
B=J('h059-v33')['backcheck']; W=[]
for k in ('gap-9','gap-9.5','re300-gap-9','unequal-gap-9','unequal-gap-10'):
    a=pen(J('h052-step-'+k))['penetration']; b=B['h047-fine-'+k]['strict']; W.append({'event':k,'every_step':a,'ten_step':b,'diff':round(a-b,3),'regime_step':reg(a),'regime_ten':reg(b)})
out['step']=W; out['W2']=all(abs(w['diff'])<0.3 for w in W)
# W4: splice test across the first dropout of each changed run
import statistics
CH=J('h059-v33')['backcheck_changed']; S=[]
for n in CH:
    d=J(n); T=len(d['t']); i=next((i for i in range(1,T) if not d['two'][i]),None)
    nxt=next((j for j in range(i+1,T) if d['two'][j] and d['dZc'][j] is not None),None) if i is not None else None
    steps=[abs(d['dZc'][j+1]-d['dZc'][j]) for j in range(0,i-1) if d['two'][j] and d['two'][j+1] and d['dZc'][j] is not None and d['dZc'][j+1] is not None]
    med=statistics.median(steps) if steps else None; jump=abs(d['dZc'][nxt]-d['dZc'][i-1]) if nxt is not None else None
    gap_samples=(nxt-i) if nxt is not None else None
    S.append({'run':n,'dropout_t':d['t'][i],'refound_t':d['t'][nxt] if nxt is not None else None,'before':d['dZc'][i-1],'after':d['dZc'][nxt] if nxt is not None else None,'jump':round(jump,3) if jump is not None else None,
              'median_step':round(med,3) if med else None,'ratio':round(jump/med,1) if (jump is not None and med) else None,'samples_lost':gap_samples,
              'splice':bool(jump is not None and med and jump>3*med)})
out['splices']=S; out['n_splice']=sum(s['splice'] for s in S); out['n_changed']=len(S); out['W4']=out['n_splice']>=12
# the continuity window, applied to every run the strict window touched and to the v0+33 runs
ALL=list(B.keys())+['h059-slow-gap-%g'%g for g in (8.5,9,9.5,10)]+['h060-resolved-gap-%g'%g for g in (9,10,11,12)]+['h061-x2-gap-17','h061-x2-gap-20']
C={}
for n in ALL:
    d=J(n); C[n]={'loose':B[n]['loose'] if n in B else None,'strict':B[n]['strict'] if n in B else pen(d)['penetration'],'cont':pen_cont(d)['penetration']}
out['cont']=C
qg=[8.5,8.75,9,9.25,9.5,9.75,10,10.25,10.5,10.75,11]; rg=[reg(C['h051-quarter-gap-%g'%g]['cont']) for g in qg]
out['h051_cont']={str(g):C['h051-quarter-gap-%g'%g]['cont'] for g in qg}; out['h051_cont_regimes']=dict(zip([str(g) for g in qg],rg))
out['slow_cont']={str(g):[C['h059-slow-gap-%g'%g]['cont'],C['h051-quarter-gap-%g'%g]['cont']] for g in (8.5,9,9.5,10)}
out['slow_same_cont']=all(reg(a)==reg(b) for a,b in out['slow_cont'].values())
# W3: the resolved switch at 128^3 (2x)
X3=[]
for g,u in (('13.3333333',6.667),('14.6666667',7.333)):
    d=J('h065-x2-gap-'+g); a=pen(d); c=pen_cont(d); X3.append({'gap':float(g),'unscaled':u,'strict':a['penetration'],'cont':c['penetration'],'cont_unscaled':round(c['penetration']/2,3),'regime':reg(c['penetration']/2),'crossings':a['crossings'],
        'r96':C['h060-resolved-gap-%d'%(10 if u<7 else 11)]['cont']/1.5})
out['x2switch']=X3; out['W3']=X3[0]['regime']!='cross' and X3[1]['regime']=='cross'
# W1: 160^3 at 2.5x, gap 25
d=J('h063-x25-gap-25'); a=pen(d); c=pen_cont(d)
out['x25']={'strict':a['penetration'],'cont':c['penetration'],'cont_unscaled':round(c['penetration']/2.5,3),'crossings':a['crossings'],'r128':round(C['h061-x2-gap-20']['cont']/2,3),'r96':round(C['h055-scaled-gap-15']['cont']/1.5,3),'r64':C['h051-quarter-gap-10']['cont']}
out['W1']=abs(out['x25']['cont_unscaled']-out['x25']['r128'])<0.5
# the three dropout maps
import numpy as np
MP={}
for n in ('h066-maps-gap-10','h066-maps-re300-gap-9','h066-maps-unequal-gap-10'):
    dm=J(n); rows=[]
    for t,M in dm['maps'].items():
        M=np.array(M); mx=M.max(); P=np.pad(M,1,mode='constant',constant_values=-1e9)
        loc=[[int(r),int(z),round(float(M[r,z]/mx),3)] for r in range(M.shape[0]) for z in range(M.shape[1]) if M[r,z]>0.1*mx and M[r,z]==P[r:r+3,z:z+3].max()]
        i=dm['t'].index(int(t)); rows.append({'t':int(t),'two':dm['two'][i],'peaks':loc,'map':M[:24].round(5).tolist()})
    MP[n]=rows
out['dropout_maps']=MP
out['dropouts_with_two_peaks']=sum(1 for rows in MP.values() for r in rows if not r['two'] and len([p for p in r['peaks'] if p[2]>0.5])>=2)
out['dropouts_total']=sum(1 for rows in MP.values() for r in rows if not r['two'])
json.dump(out,open(os.path.join(EV,'h063-v34.json'),'w'))
for w in W: print('W2',w)
for s in S: print('W4',s)
print({k:v for k,v in out.items() if k not in ('step','splices')})
