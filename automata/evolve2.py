# Evolution under two other meanings of winning (area made the rules greedy, v0+13).
#   persistence: steps a rule keeps at least one live cell, summed over the generation's games (cap T each)
#   variety:     distinct pattern SHAPES (seam-joined, translation-canonical) a rule leaves at the end, summed over games
# Same arena and procedure as automata/mutants.py: champion + 3 one-digit mutants, four quadrants, 64^2, 400 steps,
# 6 games per generation (24 arrangements cycled), 60 generations, 3 lineages from Life. Ties keep the champion.
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from shapes import shapes
def fmt(r): return 'B'+''.join(map(str,r[0]))+'/S'+''.join(map(str,r[1]))
def flips(r):   # copied from automata/mutants.py, which runs its whole experiment on import (no main guard)
    return [('B%d'%i,(tuple(sorted(set(r[0])^{i})),r[1])) for i in range(9)]+[('S%d'%i,(r[0],tuple(sorted(set(r[1])^{i})))) for i in range(9)]
FIT=sys.argv[1]; t0=time.time(); lin=[]
for L in range(3):
    rng=np.random.default_rng(900+L); champ=RULES['Life']; hist=[fmt(champ)]; fits=[]
    for g in range(60):
        fl=flips(champ); cand=[champ]+[fl[i][1] for i in rng.choice(len(fl),3,replace=False)]; rm={k+1:cand[k] for k in range(4)}; score=[0]*5
        perms=list(itertools.permutations(range(1,5)))
        for j in range(6):
            p=perms[(g*6+j)%24]; G=seed(64,p,np.random.default_rng(L*100000+g*10+j+77)); alive=[0]*5
            for t in range(400):
                G=step(G,rm)
                if FIT=='persistence':
                    for k in range(1,5): alive[k]+=bool((G==k).any())
            for k in range(1,5): score[k]+=alive[k] if FIT=='persistence' else len(set(shapes(G,k)))
        best=max(range(1,5),key=lambda k:(score[k],k==1)); champ=cand[best-1]; hist.append(fmt(champ)); fits.append(score[best])
    lin.append({'chain':[hist[0]]+[x for i,x in enumerate(hist[1:],1) if x!=hist[i-1]],'final':hist[-1],'fitness_last':fits[-1],'fitness_first':fits[0]})
    print(FIT,'lineage',L,'->',hist[-1],'| changes',len(lin[-1]['chain'])-1,'| fitness',fits[0],'->',fits[-1],flush=True)
json.dump({'fitness':FIT,'lineages':lin,'seconds':round(time.time()-t0,1)},open(f'automata/evolve_{FIT}.json','w'))
