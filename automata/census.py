# Turn "open space" into a mechanism. Arena: Life (1) and HighLife (2) one quadrant each, two quadrants EMPTY,
# 12 placements x SEEDS, 96^2, 600 steps.
# INVASION: cells of each rule inside the originally-empty quadrants, every 50 steps.
# CENSUS at 600: each component (seam-joined) is isolated on a 48^2 torus with its own rule and classified within 60
# steps: still (unchanged after 1 step), oscillator (returns in place, period <= 30), ship (same shape displaced),
# dies (empties), active (none of these).
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from shapes import components, canon
SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 10; N=96
def classify(cells,rule):
    M=48; G=np.zeros((M,M),np.int8); c=cells-cells.min(0)
    if c.max()>=M-6: return 'active'
    G[c[:,0]+M//2-c[:,0].max()//2, c[:,1]+M//2-c[:,1].max()//2]=1; rm={1:rule,2:rule,3:rule,4:rule}
    s0=canon(np.argwhere(G==1),M); pos0=set(map(tuple,np.argwhere(G==1))); X=G
    for t in range(1,61):
        X=step(X,rm); cs=np.argwhere(X==1)
        if len(cs)==0: return 'dies'
        if t==1 and set(map(tuple,cs))==pos0: return 'still'
        if t<=30 and set(map(tuple,cs))==pos0: return 'oscillator'
        if t<=30 and canon(cs,M)==s0: return 'ship'
    return 'active'
def main():
    global SEEDS
    t0=time.time(); inv={1:np.zeros(13),2:np.zeros(13)}; cen={1:{},2:{}}; cells_by={1:{},2:{}}; games=0
    for gi,p in enumerate(sorted(set(itertools.permutations((1,2,3,3))))):
        empty=np.zeros((N,N),bool); h=N//2
        for q,(y0,x0) in enumerate(((0,0),(0,h),(h,0),(h,h))):
            if p[q]==3: empty[y0:y0+h,x0:x0+h]=True
        for sd in range(SEEDS):
            G=seed(N,p,np.random.default_rng(3100+sd*17+sum(v*10**i for i,v in enumerate(p)))); G[G==3]=0
            rm={1:RULES['Life'],2:RULES['HighLife'],3:RULES['Life'],4:RULES['Life']}
            for t in range(601):
                if t%50==0:
                    for k in (1,2): inv[k][t//50]+=int(((G==k)&empty).sum())
                if t<600: G=step(G,rm)
            for k,name in ((1,'Life'),(2,'HighLife')):
                for c in components(G==k):
                    cl=classify(c,RULES[name]); cen[k][cl]=cen[k].get(cl,0)+1; cells_by[k][cl]=cells_by[k].get(cl,0)+len(c)
            games+=1
    res={'games':games,'invasion_every50':{'Life':(inv[1]/games).round(1).tolist(),'HighLife':(inv[2]/games).round(1).tolist()},
         'census_components':{'Life':cen[1],'HighLife':cen[2]},'census_cells':{'Life':cells_by[1],'HighLife':cells_by[2]},'seconds':round(time.time()-t0,1)}
    print(json.dumps(res,indent=1)); json.dump(res,open('automata/census.json','w'))
if __name__=='__main__': main()
