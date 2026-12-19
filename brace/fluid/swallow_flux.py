# H035: does the energy flux between scales mark the moment one ring swallows the other (H028, step 1,000 -> 1,025)?
# From H028's stored evidence only (no new run): Pi_max (the largest flux toward smaller scales, every 25 steps) and the
# full Pi(k) every 100 steps. Written before looking (prediction): the 25-step jump in Pi_max at the swallow is the
# largest of the whole run.
import os, json, numpy as np
EV=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'evidence')
d=json.load(open(os.path.join(EV,'h028-leapfrog-128.json'))); t=np.array(d['t']); pm=np.array(d['Pi_max'])
r=pm[1:]/pm[:-1]; i_sw=list(t).index(1025)-1; rank=int((r>r[i_sw]).sum())+1
big=np.argsort(-r)[:5]
st=d['shell_t']; Pi=np.array(d['Pi'])
low=lambda tt:float(Pi[st.index(tt)][2:5].sum())   # shells 2-4: the ring scale (ring radius 16 on a 128 box is shell ~4)
out={'t':t.tolist(),'Pi_max':pm.round(8).tolist(),'jump_at_swallow':round(float(r[i_sw]),3),'rank_of_swallow_jump':rank,'n_jumps':len(r),
     'largest_jumps':[[int(t[j+1]),round(float(r[j]),3)] for j in big],'growth_1000_to_1200':round(float(pm[list(t).index(1200)]/pm[list(t).index(1000)]),2),
     'low_shell_flux':{str(tt):round(low(tt),9) for tt in st if 600<=tt<=1400},'Pi_shells':{str(tt):Pi[st.index(tt)][:24].round(10).tolist() for tt in (900,1000,1100,1200)},
     'prediction':'the swallow jump is the largest','prediction_holds':rank==1}
json.dump(out,open(os.path.join(EV,'h035-swallow-flux.json'),'w')); print({k:v for k,v in out.items() if k not in ('t','Pi_max','Pi_shells')})
