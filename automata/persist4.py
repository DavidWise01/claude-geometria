# Recommendation 2 (v0+17): persistence FREE OF AREA. Score = the step a rule dies out, nothing else, cap 3000.
# The board must be hard enough that no rule reaches the cap, or the cap becomes a tie again (tombstone 94).
# Two arenas, both declared here; the gate picks the FIRST that passes, in this order:
#   quadrant : candidate in one quadrant, Day&Night in three, all seeded denser (0.6, 0.7, 0.8)
#   mixed    : one soup over the whole 64^2 board, each cell candidate with p 0.1, Day&Night with p 0.4
# Gate: B/S scores 1; Life and all 18 one-digit mutants die before the cap; at least 10 distinct scores.
import sys, json, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from persist2 import DN, fmt, flips
CAP=3000
def board(arena,q,s,seed0):
    rng=np.random.default_rng(5500+q*10+s+seed0)
    if arena=='quadrant': p=[2,2,2,2]; p[q]=1; return seed(64,p,rng,dens=(0.6,0.7,0.8))
    r=rng.random((64,64)); G=np.zeros((64,64),np.int8); G[r<0.1]=1; G[(r>=0.1)&(r<0.5)]=2; return G
def score(rule,arena,seed0=0):
    tot=0; rm={1:rule,2:DN,3:DN,4:DN}
    for q in range(4):
        for s in range(2):
            G=board(arena,q,s,seed0); v=CAP
            for t in range(1,CAP+1):
                G=step(G,rm)
                if not (G==1).any(): v=t; break
            tot+=v
    return tot/8
def gate(arena):
    bad=score(((),()),arena); life=score(RULES['Life'],arena); muts={n:score(r,arena) for n,r in flips(RULES['Life'])}
    vals=list(muts.values())+[life]
    return {'known_bad':bad,'life':life,'mutants':muts,'at_cap':sum(v>=CAP for v in vals),'distinct':len(set(vals)),
            'pass':bad==1.0 and sum(v>=CAP for v in vals)==0 and len(set(vals))>=10}
if __name__=='__main__':
    t0=time.time(); out={'cap':CAP,'gates':{}}
    for arena in ('quadrant','mixed'):
        g=gate(arena); out['gates'][arena]=g; print(arena,'| B/S',g['known_bad'],'| Life',g['life'],'| at cap',g['at_cap'],'| distinct',g['distinct'],'| pass',g['pass'],flush=True)
        if g['pass']: out['arena']=arena; break
    if 'arena' in out:
        A=out['arena']; lin=[]
        for L in range(3):
            rng=np.random.default_rng(930+L); champ=RULES['Life']; hist=[fmt(champ)]; fits=[]
            for gn in range(15):
                fl=flips(champ); cand=[fl[i][1] for i in rng.choice(len(fl),3,replace=False)]; sd=1000*(gn+1)
                cs=score(champ,A,sd); sc=[score(c,A,sd) for c in cand]; b=int(np.argmax(sc))
                if sc[b]>cs: champ,cs=cand[b],sc[b]
                hist.append(fmt(champ)); fits.append(cs)
            lin.append({'chain':[hist[0]]+[x for i,x in enumerate(hist[1:],1) if x!=hist[i-1]],'final':hist[-1],'fitness_first':fits[0],'fitness_last':fits[-1]})
            print('lineage',L,'->',' > '.join(lin[-1]['chain']),'|',fits[0],'->',fits[-1],flush=True)
        out['lineages']=lin
    out['seconds']=round(time.time()-t0,1); json.dump(out,open('automata/persist4.json','w'))
