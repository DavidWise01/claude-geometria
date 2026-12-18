# The same tournament on a 3-torus. 24^3, 26-neighbour Moore, the same shared law (survival on the TOTAL, birth to a strict
# plurality, ties stay empty). 4 quads = four x-y columns; 3 sectors = three z-slabs at densities 0.15, 0.25, 0.35.
# Rules (AMBER: chosen). set1: A B5/S45, B B6/S567, C B5/S56, D B45/S5 (D swept every board in the probe).
# set2, declared after seeing that: D2 B6/S56 in place of D, so every rule needs 5+ neighbours to give birth.
import sys, json, itertools, time, numpy as np
SETS={'set1':{'A':((5,),(4,5)),'B':((6,),(5,6,7)),'C':((5,),(5,6)),'D':((4,5),(5,))},
      'set2':{'A':((5,),(4,5)),'B':((6,),(5,6,7)),'C':((5,),(5,6)),'D2':((6,),(5,6))}}   # set2 declared AFTER set1's D swept the board
WHICH=sys.argv[3] if len(sys.argv)>3 else 'set1'; R3=SETS[WHICH]; N3=list(R3)
SH=[(a,b,c) for a in (-1,0,1) for b in (-1,0,1) for c in (-1,0,1) if (a,b,c)!=(0,0,0)]
def step3(G,rm):
    C=np.zeros((5,)+G.shape,np.int8)
    for s in SH:
        R=np.roll(G,s,(0,1,2))
        for k in range(1,5): C[k]+=(R==k)
    tot=C[1:].sum(0); best=C[1:].max(0); nb=(C[1:]==best).sum(0); arg=C[1:].argmax(0)+1; new=np.zeros_like(G)
    for k in range(1,5):
        B,S=rm[k]; new[(G==k)&np.isin(tot,S)]=k; new[(G==0)&(arg==k)&(nb==1)&(best>0)&np.isin(tot,B)]=k
    return new
def seed3(N,perm,rng,dens=(0.15,0.25,0.35)):
    G=np.zeros((N,N,N),np.int8); h=N//2; t=N//3
    for q,(x0,y0) in enumerate(((0,0),(0,h),(h,0),(h,h))):
        for s in range(3):
            blk=rng.random((h,h,t))<dens[s]; G[x0:x0+h,y0:y0+h,s*t:(s+1)*t][blk]=perm[q]
    return G
if __name__=='__main__':
    N=24; T=int(sys.argv[2]) if len(sys.argv)>2 else 150; SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 3; t0=time.time()
    rm={k+1:R3[n] for k,n in enumerate(N3)}
    G0=seed3(N,(1,2,3,4),np.random.default_rng(1)); A=G0.copy(); B=np.roll(G0,12,2); Cm=G0[:,:,::-1].copy()
    for _ in range(40): A=step3(A,rm); B=step3(B,rm); Cm=step3(Cm,rm)
    sym={'shift_z':bool(np.array_equal(np.roll(A,12,2),B)),'mirror_z':bool(np.array_equal(A[:,:,::-1],Cm))}
    def tour(rmap):
        w=[0]*5; alive=[]
        for p in itertools.permutations(range(1,5)):
            for sd in range(SEEDS):
                G=seed3(N,p,np.random.default_rng(5000+sd*7+sum(v*10**i for i,v in enumerate(p))))
                for _ in range(T): G=step3(G,rmap)
                pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); w[pop.index(m)+1 if (m>0 and pop.count(m)==1) else 0]+=1; alive.append(sum(x>0 for x in pop))
        return w,alive
    wr,ar=tour(rm); print('3D real',dict(zip(['none']+N3,wr)),flush=True)
    wn,an=tour({k:R3['A'] for k in range(1,5)}); print('3D null (all A)',wn,flush=True)
    out={'set':WHICH,'rules':{k:['B'+''.join(map(str,v[0])),'S'+''.join(map(str,v[1]))] for k,v in R3.items()},'N':N,'T':T,'seeds':SEEDS,'symmetry_bitwise':sym,'wins_real':dict(zip(['none']+N3,wr)),'wins_null':dict(zip(['none','L1','L2','L3','L4'],wn)),
         'alive_hist_real':{n:ar.count(n) for n in range(5)},'seconds':round(time.time()-t0,1)}
    print(json.dumps(out)); json.dump(out,open(f'automata/torus3d_{WHICH}.json','w'))
