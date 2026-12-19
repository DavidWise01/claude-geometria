# H030: the stirred tournament with a second flow shape. Two shear waves, u_x(y) = U sin(4 pi y / N), instead of one.
# At the same top speed U, two waves shear twice as hard (the slope of the flow doubles); at half the speed they shear
# exactly as hard as one wave does. So this separates "how fast the board moves" from "how hard it is torn".
# Written before running (prediction): Life's wins follow the shear (how hard it is torn), not the speed. Concretely:
#   (a) two waves at half speed land within 3 wins of one wave at full speed, for each of the three stirred speeds;
#   (b) two waves at U=0.2 cut Life at least as far as one wave at U=0.2.
import sys, os, json, itertools, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,os.path.join(ROOT,'automata'))
from engine import RULES, NAMES, step; import dims
def tournament(U,k,N=144,T=300,SEEDS=2):
    rm={j+1:RULES[n] for j,n in enumerate(NAMES)}; w={j:0 for j in ['none']+NAMES}; alive=[0]*5; vy=U*np.sin(2*np.pi*k*np.arange(N)/N); moved=0
    for p in itertools.permutations(range(1,5)):
        for sd in range(SEEDS):
            G=dims.seedd(2,N,p,np.random.default_rng(6000+sd*7+sum(v*10**i for i,v in enumerate(p)))); acc=np.zeros(N)
            for _ in range(T):
                G=step(G,rm); acc+=vy; sh=np.trunc(acc).astype(int); acc-=sh
                for y in np.nonzero(sh)[0]: G[:,y]=np.roll(G[:,y],sh[y]); moved+=1
            pop=[int((G==j).sum()) for j in range(1,5)]; m=max(pop); w['none' if (m==0 or pop.count(m)>1) else NAMES[pop.index(m)]]+=1; alive[sum(x>0 for x in pop)]+=1
    return {'U':U,'k':k,'max_shear':round(U*2*np.pi*k/N,6),'wins':w,'alive_hist':alive,'row_shifts':moved}
if __name__=='__main__':
    t0=time.time(); one=json.load(open(os.path.join(os.path.dirname(HERE),'evidence','h027-kolmogorov.json')))['rows']
    rows=[]
    for U in (0.025,0.1,0.25,0.2):
        r=tournament(U,2); rows.append(r); print(r,round(time.time()-t0),flush=True)
    life1={r['U']:r['wins']['Life'] for r in one}; life2={r['U']:r['wins']['Life'] for r in rows}
    a=[abs(life2[u/2]-life1[u]) for u in (0.05,0.2,0.5)]
    out={'prediction':'Life follows the shear, not the speed','one_wave':one,'two_waves':rows,
         'equal_shear_gaps':a,'pred_a_equal_shear_within_3':all(x<=3 for x in a),'pred_b_same_speed_two_waves_hurt_more':life2[0.2]<=life1[0.2],'seconds':round(time.time()-t0,1)}
    json.dump(out,open(os.path.join(os.path.dirname(HERE),'evidence','h030-two-waves.json'),'w')); print({k:out[k] for k in ('equal_shear_gaps','pred_a_equal_shear_within_3','pred_b_same_speed_two_waves_hurt_more','seconds')})
