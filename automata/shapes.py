# Pattern shapes on a torus: 8-connected components of one species, JOINED ACROSS THE SEAMS, and a canonical shape
# (the component's cells unwrapped and translated to the origin; translation-only, so a glider's phases are 4 shapes).
import numpy as np
from scipy import ndimage
EIGHT=np.ones((3,3),int)
def components(M):
    """M: boolean (N,N) on a torus. Returns list of arrays of (y,x) cells, one per seam-joined component."""
    N=M.shape[0]; lab,n=ndimage.label(M,structure=EIGHT); par=list(range(n+1))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    def u(a,b):
        if a and b:
            ra,rb=f(a),f(b)
            if ra!=rb: par[ra]=rb
    for x in range(N):
        for dx in (-1,0,1):
            u(lab[0,x],lab[N-1,(x+dx)%N]); u(lab[x,0],lab[(x+dx)%N,N-1])
    groups={}
    for y,x in zip(*np.nonzero(M)): groups.setdefault(f(lab[y,x]),[]).append((y,x))
    return [np.array(v) for v in groups.values()]
def canon(cells,N):
    """unwrap a seam-crossing component by BFS through torus neighbours, then translate to the origin"""
    S={tuple(c) for c in cells}; start=tuple(cells[0]); pos={start:(0,0)}; stack=[start]
    while stack:
        y,x=stack.pop(); py,px=pos[(y,x)]
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                q=((y+dy)%N,(x+dx)%N)
                if q in S and q not in pos: pos[q]=(py+dy,px+dx); stack.append(q)
    P=np.array(list(pos.values())); P-=P.min(0); return frozenset(map(tuple,P))
def shapes(G,k):
    N=G.shape[0]; return [canon(c,N) for c in components(G==k)]
if __name__=='__main__':
    N=16; G=np.zeros((N,N),np.int8); G[[0,0,N-1,N-1],[0,N-1,0,N-1]]=1     # a 2x2 block straddling the corner
    comps=components(G==1); assert len(comps)==1 and len(canon(comps[0],N))==4, 'corner block must be ONE component of 4 cells'
    lab,n=ndimage.label(G==1,structure=EIGHT); assert n==4, 'KNOWN-BAD: a non-wrapping labeller splits it into 4'
    print('corner block: seam-joined labeller 1 component; plain labeller',n,'(known-bad caught)')
