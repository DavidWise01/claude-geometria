# "What wins" instead of "which rule wins". Arena: the open-space game that explained the HighLife paradox
# (rule A and rule B one quadrant each, two quadrants left empty), every placement of {A,B,empty,empty} (12) x SEEDS,
# 64^2 torus, 400 steps; score = who of A/B ends with more cells.
# (1) LOCAL OPTIMUM: Life against each of its 18 one-digit mutants (flip one of B0..B8, S0..S8).
#     B0 is a built-in null: the shared law needs a live neighbour to give birth, so B0 can never fire -> must be ~50/50.
# (2) EVOLUTION: 3 lineages from Life; each generation the champion plays 3 one-digit mutants in the four-quadrant
#     arena (24 arrangements cycled, 6 games/generation); the rule with most wins becomes champion. 60 generations.
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
def fmt(r): return 'B'+''.join(map(str,r[0]))+'/S'+''.join(map(str,r[1]))
def flips(r):
    out=[]
    for i in range(9):
        B=tuple(sorted(set(r[0])^{i})); out.append(('B%d'%i,(B,r[1])))
    for i in range(9):
        S=tuple(sorted(set(r[1])^{i})); out.append(('S%d'%i,(r[0],S)))
    return out
def duel(A,B,seeds,N=64,T=400,base=0):
    w=[0,0,0]; rm={1:A,2:B,3:A,4:A}
    for p in sorted(set(itertools.permutations((1,2,3,3)))):
        for sd in range(seeds):
            G=seed(N,p,np.random.default_rng(base+sd*101+sum(v*10**i for i,v in enumerate(p)))); G[G==3]=0
            for _ in range(T): G=step(G,rm)
            a,b=int((G==1).sum()),int((G==2).sum()); w[0 if a==b else (1 if a>b else 2)]+=1
    return w
t0=time.time(); LIFE=RULES['Life']; loc=[]
for name,m in flips(LIFE):
    w=duel(LIFE,m,5,base=4000); loc.append({'flip':name,'mutant':fmt(m),'tie_life_mut':w}); print(name,fmt(m),w,flush=True)
lin=[]
for L in range(3):
    rng=np.random.default_rng(800+L); champ=LIFE; hist=[fmt(champ)]
    for g in range(60):
        fl=flips(champ); picks=[fl[i][1] for i in rng.choice(len(fl),3,replace=False)]; cand=[champ]+picks
        rm={k+1:cand[k] for k in range(4)}; wins=[0]*5
        perms=list(itertools.permutations(range(1,5)))
        for j in range(6):
            p=perms[(g*6+j)%24]; G=seed(64,p,np.random.default_rng(L*100000+g*10+j))
            for _ in range(400): G=step(G,rm)
            pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop)
            if m>0 and pop.count(m)==1: wins[pop.index(m)+1]+=1
        best=max(range(1,5),key=lambda k:(wins[k],k==1))      # ties keep the champion
        champ=cand[best-1]; hist.append(fmt(champ))
    lin.append(hist); print('lineage',L,'->',hist[-1],'| distinct champions',len(set(hist)),flush=True)
json.dump({'local':loc,'lineages':lin,'seconds':round(time.time()-t0,1)},open('automata/mutants.json','w')); print('done',round(time.time()-t0,1),'s')
