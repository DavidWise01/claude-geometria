# H027: the four-rule competition inside a flow. The 2D tournament of automata/dims.py (144^2, 24 arrangements x 2
# seeds, 300 steps), with the board stirred by a Kolmogorov flow u_x(y) = U sin(2 pi y / N): a steady shear that is an
# exact solution of the forced 2D Navier-Stokes equations. Advection is a permutation: each row carries a running
# displacement and is shifted one whole cell whenever that crosses 1, so no cell is created or destroyed by the flow.
# Written before running (prediction): stirring hurts Life most, because its edge is still selves that shear tears.
import sys, os, json, itertools, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,os.path.join(ROOT,'automata'))
from engine import RULES, NAMES, step; import dims
def tournament(U,N=144,T=300,SEEDS=2):
    rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; w={k:0 for k in ['none']+NAMES}; alive=[0]*5; vy=U*np.sin(2*np.pi*np.arange(N)/N); moved=0
    for p in itertools.permutations(range(1,5)):
        for sd in range(SEEDS):
            G=dims.seedd(2,N,p,np.random.default_rng(6000+sd*7+sum(v*10**i for i,v in enumerate(p)))); acc=np.zeros(N)
            for _ in range(T):
                G=step(G,rm); acc+=vy; sh=np.trunc(acc).astype(int); acc-=sh
                for y in np.nonzero(sh)[0]: G[:,y]=np.roll(G[:,y],sh[y]); moved+=1
            pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); w['none' if (m==0 or pop.count(m)>1) else NAMES[pop.index(m)]]+=1; alive[sum(x>0 for x in pop)]+=1
    return {'U':U,'wins':w,'alive_hist':alive,'row_shifts':moved}
if __name__=='__main__':
    t0=time.time(); rows=[]
    for U in (0.0,0.05,0.2,0.5):
        r=tournament(U); rows.append(r); print(r,round(time.time()-t0),flush=True)
    base=json.load(open(os.path.join(ROOT,'automata/dims.json')))['by_dim']['2']['wins']
    json.dump({'prediction':'stirring hurts Life most','rows':rows,'control_U0_equals_dims':rows[0]['wins']==base,'seconds':round(time.time()-t0,1)},open(os.path.join(os.path.dirname(HERE),'evidence','h027-kolmogorov.json'),'w'))
