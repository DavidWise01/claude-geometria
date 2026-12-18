# Competing life-like automata on a torus. State: 0 empty, 1..4 = species. Moore neighbourhood, periodic.
# THE ONE SHARED LAW (all four rules compete under it):
#   survival: a live cell of species k stays iff the TOTAL number of live neighbours (any species) is in S_k
#   birth:    an empty cell is born as species k iff k holds a STRICT plurality of its live neighbours
#             and the total number of live neighbours is in B_k; a tie for the plurality stays empty
import numpy as np, itertools
RULES={'Life':((3,),(2,3)),'HighLife':((3,6),(2,3)),'DayNight':((3,6,7,8),(3,4,6,7,8)),'Morley':((3,6,8),(2,4,5))}
NAMES=list(RULES)
SHIFTS=[(dy,dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy,dx)!=(0,0)]
def counts(G):
    """per-species neighbour counts, shape (5,N,N); index 0 unused"""
    C=np.zeros((5,)+G.shape,np.int8)
    for dy,dx in SHIFTS:
        R=np.roll(np.roll(G,dy,0),dx,1)
        for k in range(1,5): C[k]+=(R==k)
    return C
def step(G,rulemap):
    """rulemap[k] = (B,S) for species k (1..4)"""
    C=counts(G); tot=C[1:].sum(0)
    best=C[1:].max(0); nbest=(C[1:]==best).sum(0); arg=C[1:].argmax(0)+1
    new=np.zeros_like(G)
    for k in range(1,5):
        B,S=rulemap[k]
        new[(G==k)&np.isin(tot,S)]=k
        new[(G==0)&(arg==k)&(nbest==1)&(best>0)&np.isin(tot,B)]=k
    return new
def seed(N,perm,rng,dens=(0.25,0.375,0.5)):
    """4 quads (perm assigns species to quads TL,TR,BL,BR), each cut into 3 vertical sectors of different density"""
    G=np.zeros((N,N),np.int8); h=N//2; w=h//3
    for q,(y0,x0) in enumerate(((0,0),(0,h),(h,0),(h,h))):
        for s in range(3):
            blk=rng.random((h,w))<dens[s]; G[y0:y0+h,x0+s*w:x0+(s+1)*w][blk]=perm[q]
    return G
def run(N,perm,rulemap,seedv,T,every=10):
    rng=np.random.default_rng(seedv); G=seed(N,perm,rng); hist=[]
    for t in range(T+1):
        if t%every==0: hist.append([int((G==k).sum()) for k in range(1,5)])
        if t<T: G=step(G,rulemap)
    return G,np.array(hist)
