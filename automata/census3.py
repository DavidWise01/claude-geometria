# Recommendation 3 (v0+16): split v0+15's retention gap (HighLife keeps 10.3% of its peak cells, Life 19.7%) by the
# class of the shape each cell sat in at HighLife's peak. Same arena, seeds and peak rule as automata/census2.py.
# For each rule and class: cells at the peak, and how many are still that rule 150 steps later.
# Control: summing the classes must give back census2's totals exactly (1539 of 14879; 2273 of 11519).
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from shapes import components; from census import classify
N=96; LAG=150
if __name__=='__main__':
    t0=time.time(); R={'Life':{},'HighLife':{}}
    for p in sorted(set(itertools.permutations((1,2,3,3)))):
        empty=np.zeros((N,N),bool); h=N//2
        for q,(y0,x0) in enumerate(((0,0),(0,h),(h,0),(h,h))):
            if p[q]==3: empty[y0:y0+h,x0:x0+h]=True
        rm={1:RULES['Life'],2:RULES['HighLife'],3:RULES['Life'],4:RULES['Life']}
        for sd in range(10):
            G=seed(N,p,np.random.default_rng(3100+sd*17+sum(v*10**i for i,v in enumerate(p)))); G[G==3]=0; snaps={}
            for t in range(601):
                if t%10==0: snaps[t]=G.copy()
                if t<600: G=step(G,rm)
            inv={t:int(((S==2)&empty).sum()) for t,S in snaps.items()}; tp=max(inv,key=lambda t:(inv[t],-t)); tp=min(tp,600-LAG)
            S=snaps[tp]; L=snaps[tp+LAG]
            for k,name in ((1,'Life'),(2,'HighLife')):
                for c in components((S==k)&empty):
                    cl=classify(c,RULES[name]); kept=int((L[c[:,0],c[:,1]]==k).sum()); a=R[name].setdefault(cl,[0,0]); a[0]+=len(c); a[1]+=kept
    tot={n:[sum(v[0] for v in R[n].values()),sum(v[1] for v in R[n].values())] for n in R}
    res={'by_class':R,'totals':tot,'control_matches_census2':tot=={'Life':[11519,2273],'HighLife':[14879,1539]},'seconds':round(time.time()-t0,1)}
    for n in R:
        for cl,(a,b) in sorted(R[n].items()): print(n.ljust(9),cl.ljust(11),a,b,f'{100*b/a:.1f}%')
    print('totals',tot,'control',res['control_matches_census2']); json.dump(res,open('automata/census3.json','w'))
