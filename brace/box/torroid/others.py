# (torroid) `sid` · sec 3 "others != not self", measured two ways on the competing automata.
# 1. NOT SELF: the complement of a one-species board (every live cell dead, every dead cell live). A rule treats its
#    not-self exactly like its self iff stepping the complement gives the complement of the step. Checked bitwise for
#    each of the four rules alone, 64^2, 50 random boards.
# 2. OTHERS: under the shared law every species counts OTHER species' cells in its totals (survival and birth). Variant
#    "others = not self": each species counts only its OWN cells, so another species' cell is to it exactly what an empty
#    cell is (occupied cells still cannot be born into; birth goes to the unique species whose own count is in its B).
#    The same 2D tournament as automata/dims.py (144^2, 24 arrangements x 2 seeds, 300 steps), law vs variant.
import sys, os, json, itertools, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0,os.path.join(ROOT,'automata')); from engine import RULES, NAMES, step, counts, seed; import dims
def complement_ok(rule,trials=50,N=64):
    rm={k:rule for k in range(1,5)}; rng=np.random.default_rng(7)
    for _ in range(trials):
        G=(rng.random((N,N))<rng.uniform(0.1,0.9)).astype(np.int8)
        if not np.array_equal(1-step(G,rm),step((1-G).astype(np.int8),rm)): return False
    return True
def step_own(G,rm):
    C=counts(G); new=np.zeros_like(G); elig=np.zeros((5,)+G.shape,bool)
    for k in range(1,5):
        B,S=rm[k]; new[(G==k)&np.isin(C[k],S)]=k; elig[k]=(G==0)&(C[k]>0)&np.isin(C[k],B)
    n=elig[1:].sum(0); arg=elig[1:].argmax(0)+1
    new[(n==1)]=arg[(n==1)]
    return new
def tournament(stepf,T=300,SEEDS=2,N=144):
    rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; w={k:0 for k in ['none']+NAMES}; alive=[0]*5
    for p in itertools.permutations(range(1,5)):
        for sd in range(SEEDS):
            G=dims.seedd(2,N,p,np.random.default_rng(6000+sd*7+sum(v*10**i for i,v in enumerate(p))))
            for _ in range(T): G=stepf(G,rm)
            pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); w['none' if (m==0 or pop.count(m)>1) else NAMES[pop.index(m)]]+=1; alive[sum(x>0 for x in pop)]+=1
    return {'wins':w,'alive_hist':alive}
if __name__=='__main__':
    t0=time.time(); out={'complement_symmetric':{n:complement_ok(RULES[n]) for n in NAMES}}; print(out,flush=True)
    out['law']=tournament(step); print('law',out['law'],flush=True)
    out['others_as_not_self']=tournament(step_own); print('others = not self',out['others_as_not_self'],flush=True)
    out['seconds']=round(time.time()-t0,1); json.dump(out,open(os.path.join(HERE,'others.json'),'w'))
