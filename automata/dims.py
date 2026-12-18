# Dimension sweep: the 4-rule tournament on 2-, 3- and 4-tori with MATCHED rules and matched cell counts.
# Matching: each rule keeps the same FRACTION band of the neighbourhood. A digit k of a 2D rule (n = 8 neighbours)
# covers the fraction band [(k - 1/2)/8, (k + 1/2)/8); in n neighbours it becomes every m with m/n in that band.
# For n = 8 that returns exactly the original digits (checked). Boards: 144^2, 28^3, 12^4 (about 20 000 cells each).
# Quads along axes 0,1; sectors (densities 0.25, 0.375, 0.5) along axis 1 inside each quad in 2D, along axis 2 in 3D/4D.
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import RULES, NAMES
def scale(digits,n):
    out=set()
    for k in digits:
        lo,hi=(k-0.5)*n/8,(k+0.5)*n/8; out|={m for m in range(n+1) if lo<=m<hi}
    return tuple(sorted(out))
def rules_for(d):
    n=3**d-1; return {k+1:(scale(RULES[nm][0],n),scale(RULES[nm][1],n)) for k,nm in enumerate(NAMES)}
def stepd(G,rm,shifts):
    C=np.zeros((5,)+G.shape,np.int16)
    for s in shifts:
        R=np.roll(G,s,tuple(range(G.ndim)))
        for k in range(1,5): C[k]+=(R==k)
    tot=C[1:].sum(0); best=C[1:].max(0); nb=(C[1:]==best).sum(0); arg=C[1:].argmax(0)+1; new=np.zeros_like(G)
    for k in range(1,5):
        B,S=rm[k]; new[(G==k)&np.isin(tot,S)]=k; new[(G==0)&(arg==k)&(nb==1)&(best>0)&np.isin(tot,B)]=k
    return new
def seedd(d,N,perm,rng,dens=(0.25,0.375,0.5)):
    G=np.zeros((N,)*d,np.int8); h=N//2
    for q,(a0,b0) in enumerate(((0,0),(0,h),(h,0),(h,h))):
        for s in range(3):
            if d==2: w=h//3; sl=(slice(a0,a0+h),slice(b0+s*w,b0+(s+1)*w))
            else: t=N//3; sl=(slice(a0,a0+h),slice(b0,b0+h),slice(s*t,(s+1)*t))+(slice(None),)*(d-3)
            blk=rng.random(G[sl].shape)<dens[s]; G[sl][blk]=perm[q]
    return G
SIZES={2:144,3:28,4:12}
if __name__=='__main__':
    assert rules_for(2)=={k+1:RULES[nm] for k,nm in enumerate(NAMES)}, '2D matched rules must be the original rules'
    print('matched rules: 2D == original (exact)');
    for d in (3,4): print(d,'D',{NAMES[k-1]:('B'+','.join(map(str,v[0])),'S'+','.join(map(str,v[1]))) for k,v in rules_for(d).items()})
    T=int(sys.argv[1]) if len(sys.argv)>1 else 300; SEEDS=int(sys.argv[2]) if len(sys.argv)>2 else 2; out={}
    for d in (2,3,4):
        t0=time.time(); N=SIZES[d]; rm=rules_for(d); sh=[s for s in itertools.product((-1,0,1),repeat=d) if any(s)]
        g=seedd(d,N,(1,2,3,4),np.random.default_rng(5)); A=g.copy(); B=np.roll(g,N//2,0)
        for _ in range(20): A=stepd(A,rm,sh); B=stepd(B,rm,sh)
        sym=bool(np.array_equal(np.roll(A,N//2,0),B)); w=[0]*5; alive=[0]*5
        for p in itertools.permutations(range(1,5)):
            for sd in range(SEEDS):
                G=seedd(d,N,p,np.random.default_rng(6000+sd*7+sum(v*10**i for i,v in enumerate(p))))
                for _ in range(T): G=stepd(G,rm,sh)
                pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); w[pop.index(m)+1 if (m>0 and pop.count(m)==1) else 0]+=1; alive[sum(x>0 for x in pop)]+=1
        out[d]={'N':N,'cells':N**d,'neighbours':3**d-1,'shift_commutes':sym,'wins':dict(zip(['none']+NAMES,w)),'alive_hist':alive,'sole_survivor':alive[1],'games':sum(alive),'seconds':round(time.time()-t0,1)}
        print(d,'D',out[d],flush=True)
    json.dump({'T':T,'seeds':SEEDS,'by_dim':out},open('automata/dims.json','w'))
