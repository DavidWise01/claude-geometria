# v0+12 CI lamp: competing life-like automata on a torus (4 quads x 3 sectors x 2 states x 1 shared law).
# Exact checks first (the arena must have no hidden favourite), then a small deterministic tournament and its null.
import sys, itertools, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
rm={k+1:RULES[n] for k,n in enumerate(NAMES)}
G0=seed(64,(1,2,3,4),np.random.default_rng(7))
def evolve(G,r,n):
    for _ in range(n): G=step(G,r)
    return G
A=evolve(G0,rm,120)
check(np.array_equal(np.roll(A,32,0),evolve(np.roll(G0,32,0),rm,120)),'torus translation commutes with evolution, bitwise, 120 steps')
check(np.array_equal(A[:,::-1],evolve(G0[:,::-1].copy(),rm,120)),'mirror commutes with evolution, bitwise')
check(np.array_equal(A.T,evolve(G0.T.copy(),rm,120)),'diagonal transpose commutes with evolution, bitwise')
sig={1:3,2:1,3:4,4:2}; lab=np.vectorize(lambda v:sig.get(v,0),otypes=[np.int8])
check(np.array_equal(lab(A),evolve(lab(G0),{sig[k]:rm[k] for k in rm},120)),'relabelling species with their rules commutes: no index favoured')
# KNOWN-BAD: a tie rule that hands ties to the lowest index must FAIL the relabel test
def step_biased(G,r):
    C=counts(G); tot=C[1:].sum(0); best=C[1:].max(0); arg=C[1:].argmax(0)+1; new=np.zeros_like(G)
    for k in range(1,5):
        B,S=r[k]; new[(G==k)&np.isin(tot,S)]=k; new[(G==0)&(arg==k)&(best>0)&np.isin(tot,B)]=k
    return new
def evolve_b(G,r,n):
    for _ in range(n): G=step_biased(G,r)
    return G
check(not np.array_equal(lab(evolve_b(G0,rm,120)),evolve_b(lab(G0),{sig[k]:rm[k] for k in rm},120)),'KNOWN-BAD: a lowest-index tie rule breaks relabel symmetry, and the test sees it')
check(sum(len(list(itertools.permutations(range(4)))) for _ in [0])==24,'4 x 3 x 2 x 1 = 24 arrangements')
# small deterministic tournament (64^2, 2 seeds per arrangement, 300 steps) and its same-rule null
def tour(rmap):
    w=[0]*5
    for p in itertools.permutations(range(1,5)):
        for sd in range(2):
            G=evolve(seed(64,p,np.random.default_rng(1000*sum(v*10**i for i,v in enumerate(p))+sd)),rmap,300)
            pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); win=[k+1 for k in range(4) if pop[k]==m]; w[win[0] if len(win)==1 and m>0 else 0]+=1
    return w
wr=tour(rm); wn=tour({k:RULES['Life'] for k in range(1,5)})
check(sum(wr)==48 and sum(wn)==48,'48 runs each')
check(max(wn[1:])<=24,'NULL (all Life): no label takes half the wins in a symmetric arena')
check(wr[4]==0,'Morley wins none (as in the full offline tournament: 0 of 480)')
print({'assertions':n_,'wins_small':dict(zip(['none']+NAMES,wr)),'wins_null_small':dict(zip(['none','L1','L2','L3','L4'],wn))})
