# v0+18 B: what in a blinker's surroundings decides whether it lives? Same arena, seeds and HighLife-peak step as
# automata/census3.py. Every 3-cell straight component (a blinker) in the empty quadrants at the peak; CROWD = live
# cells of any rule in the 7x7 box around its centre, minus its own 3; SURVIVED = all 3 cells (same phase: 150 is
# even) still that rule 150 steps later. Survival by crowd band for each rule. If the bands agree, crowding explains
# the gap; then the gap is HighLife's blinkers sitting in bigger crowds.
import sys, json, itertools, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from shapes import components
N=96; LAG=150; BANDS=[(0,0),(1,2),(3,5),(6,9),(10,49)]
if __name__=='__main__':
    R={'Life':[],'HighLife':[]}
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
            inv={t:int(((S==2)&empty).sum()) for t,S in snaps.items()}; tp=min(max(inv,key=lambda t:(inv[t],-t)),600-LAG)
            S=snaps[tp]; L=snaps[tp+LAG]; live=(S>0)
            for k,nm in ((1,'Life'),(2,'HighLife')):
                for c in components((S==k)&empty):
                    if len(c)!=3: continue
                    ys=set(c[:,0]%N); xs=set(c[:,1]%N)
                    if not (len(ys)==1 or len(xs)==1): continue
                    cy,cx=sorted(c.tolist())[1]; box=np.roll(np.roll(live,3-cy,0),3-cx,1)[:7,:7]
                    crowd=int(box.sum())-3; surv=bool(all(L[y%N,x%N]==k for y,x in c))
                    R[nm].append([crowd,surv])
    out={'bands':BANDS,'by_band':{},'mean_crowd':{},'n':{}}
    for nm,rows in R.items():
        a=np.array(rows); out['n'][nm]=len(rows); out['mean_crowd'][nm]=round(float(a[:,0].mean()),2)
        out['by_band'][nm]=[[int(((a[:,0]>=lo)&(a[:,0]<=hi)).sum()),int((((a[:,0]>=lo)&(a[:,0]<=hi))&(a[:,1]==1)).sum())] for lo,hi in BANDS]
        out['survival'] = out.get('survival',{}); out['survival'][nm]=round(float(a[:,1].mean()),3)
    # standardised: HighLife's band rates on Life's crowd mix
    lb=out['by_band']['Life']; hb=out['by_band']['HighLife']; nl=sum(x[0] for x in lb)
    out['highlife_rates_on_life_mix']=round(sum(lb[i][0]/nl*(hb[i][1]/hb[i][0] if hb[i][0] else 0) for i in range(len(BANDS))),3)
    print(json.dumps(out,indent=1)); json.dump(out,open('automata/blinkers.json','w'))
