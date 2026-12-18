# Recommendation 2 (v0+16): why does Day&Night own the 3-torus under every matching? Each rule ALONE, from a soup at
# density 0.375, on the same boards as automata/dims.py (144^2, 28^3, 12^4), 300 steps: its density every 10 steps,
# under the fraction matching (the tuned scheme is identical in 2D and 3D, delta 0). Plus, for 3D, the same with the
# soup density 0.25 and 0.5 (the three sector densities of the tournament).
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import NAMES; import dims
if __name__=='__main__':
    t0=time.time(); out={}
    for d in (2,3,4):
        N=dims.SIZES[d]; rm=dims.rules_for(d); sh=[s for s in itertools.product((-1,0,1),repeat=d) if any(s)]
        for dens in ((0.25,0.375,0.5) if d==3 else (0.375,)):
            for k,n in enumerate(NAMES):
                r=rm[k+1]; G=(np.random.default_rng(77).random((N,)*d)<dens).astype(np.int8); curve=[]
                for t in range(301):
                    if t%10==0: curve.append(round(float(G.mean()),4))
                    if t<300: G=dims.stepd(G,{1:r,2:r,3:r,4:r},sh)
                out[f'{d}D|{dens}|{n}']=curve
                print(d,'D',dens,n,'density 0 ->',curve[0],'| 50 ->',curve[5],'| 300 ->',curve[-1],flush=True)
    json.dump({'curves':out,'seconds':round(time.time()-t0,1)},open('automata/solo.json','w'))
