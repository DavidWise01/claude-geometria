# Recommendation 3 (v0+17): which oscillators does each rule build in open space, and which keep?
# Same arena, seeds and HighLife-peak step as automata/census3.py. Every component classified 'oscillator' there is
# re-run alone (48^2 torus, its own rule) to find its PERIOD and its canonical shape; kept = its cells that are still
# that rule 150 steps later in the real game. Control: the oscillator totals must equal census3's (Life 839/377,
# HighLife 333/105).
import sys, json, itertools, time, hashlib, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from shapes import components, canon; from census import classify
N=96; LAG=150
def period(cells,rule):
    M=48; G=np.zeros((M,M),np.int8); c=cells-cells.min(0); G[c[:,0]+M//2-c[:,0].max()//2, c[:,1]+M//2-c[:,1].max()//2]=1
    pos0=set(map(tuple,np.argwhere(G==1))); X=G; rm={k:rule for k in range(1,5)}
    for t in range(1,31):
        X=step(X,rm)
        if set(map(tuple,np.argwhere(X==1)))==pos0: return t
    return None
def name(cells):
    k=canon(cells,96); return hashlib.blake2b(repr(k).encode(),digest_size=3).hexdigest()
if __name__=='__main__':
    t0=time.time(); T={'Life':{},'HighLife':{}}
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
            S=snaps[tp]; L=snaps[tp+LAG]
            for k,nm in ((1,'Life'),(2,'HighLife')):
                for c in components((S==k)&empty):
                    if classify(c,RULES[nm])!='oscillator': continue
                    key=f'p{period(c,RULES[nm])}|{len(c)}c|{name(c)}'; a=T[nm].setdefault(key,[0,0,0]); a[0]+=1; a[1]+=len(c); a[2]+=int((L[c[:,0],c[:,1]]==k).sum())
    tot={n:[sum(v[1] for v in T[n].values()),sum(v[2] for v in T[n].values())] for n in T}
    byp={n:{} for n in T}
    for n in T:
        for k,v in T[n].items():
            pp=k.split('|')[0]; a=byp[n].setdefault(pp,[0,0,0]); a[0]+=v[0]; a[1]+=v[1]; a[2]+=v[2]
    res={'shapes':T,'by_period':byp,'totals':tot,'control_matches_census3':tot=={'Life':[839,377],'HighLife':[333,105]},'seconds':round(time.time()-t0,1)}
    for n in T:
        print(n,'by period',byp[n]); print('  top shapes',sorted(T[n].items(),key=lambda x:-x[1][1])[:6])
    print('totals',tot,'control',res['control_matches_census3']); json.dump(res,open('automata/oscillators.json','w'))
