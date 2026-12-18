# v0+13 CI lamp: the four follow-ups, checked small and exact.
import sys, itertools, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; import torus3d as T3
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
LIFE=RULES['Life']; B0=((0,3),(2,3))
G0=seed(64,(1,2,3,3),np.random.default_rng(4)); G0[G0==3]=0
def ev(G,rm,n,f=step):
    for _ in range(n): G=f(G,rm)
    return G
check(np.array_equal(ev(G0,{1:LIFE,2:LIFE,3:LIFE,4:LIFE},200),ev(G0,{1:LIFE,2:B0,3:LIFE,4:LIFE},200)),'B0 is inert under the shared law: Life vs B03/S23 is bitwise Life vs Life, 200 steps')
def step_any(G,rm):   # KNOWN-BAD law: births allowed with zero live neighbours (no plurality required)
    C=counts(G); tot=C[1:].sum(0); best=C[1:].max(0); nb=(C[1:]==best).sum(0); arg=C[1:].argmax(0)+1; new=np.zeros_like(G)
    for k in range(1,5):
        B,S=rm[k]; new[(G==k)&np.isin(tot,S)]=k; new[(G==0)&(((arg==k)&(nb==1)&(best>0))|((best==0)&(k==2)))&np.isin(tot,B)]=k
    return new
check(not np.array_equal(ev(G0,{1:LIFE,2:LIFE,3:LIFE,4:LIFE},20,step_any),ev(G0,{1:LIFE,2:B0,3:LIFE,4:LIFE},20,step_any)),'KNOWN-BAD: a law that lets birth fire on zero neighbours makes B0 live, and the bitwise test sees it')
g=T3.seed3(12,(1,2,3,4),np.random.default_rng(3)); rm3={k+1:T3.SETS['set2'][n] for k,n in enumerate(T3.SETS['set2'])}
A=g.copy(); B=np.roll(g,6,0); C=g[::-1].copy(); sig={1:3,2:1,3:4,4:2}; lab=np.vectorize(lambda v:sig.get(v,0),otypes=[np.int8]); L=lab(g)
for _ in range(30): A=T3.step3(A,rm3); B=T3.step3(B,rm3); C=T3.step3(C,rm3); L=T3.step3(L,{sig[k]:rm3[k] for k in rm3})
check(np.array_equal(np.roll(A,6,0),B),'3-torus: shift commutes, bitwise'); check(np.array_equal(A[::-1],C),'3-torus: mirror commutes, bitwise')
check(np.array_equal(lab(A),L),'3-torus: relabel species with their rules commutes, bitwise')
def duel_small(A_,B_,seeds=2):
    w=[0,0,0]; rm={1:A_,2:B_,3:A_,4:A_}
    for p in sorted(set(itertools.permutations((1,2,3,3)))):
        for sd in range(seeds):
            G=seed(48,p,np.random.default_rng(sd*101+sum(v*10**i for i,v in enumerate(p)))); G[G==3]=0
            G=ev(G,rm,250); a,b=int((G==1).sum()),int((G==2).sum()); w[0 if a==b else (1 if a>b else 2)]+=1
    return w
wb=duel_small(LIFE,((1,3),(2,3))); check(wb[2]>wb[1],'an expanding mutant (B13/S23) beats Life in open space')
print({'assertions':n_,'small_open_space_Life_vs_B13':wb})
