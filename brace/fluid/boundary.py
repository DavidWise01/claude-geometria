# Post-processing for H024-H026: count genuine pass-throughs (the sign of the axial separation flips between the nearest
# NON-ZERO samples on either side, with both rings present at both) and summarise the energy flux Pi(k).
# (rings_run.py's own counter skipped any flip that passed through an exact 0 sample, and so missed all of them.)
import os, json, numpy as np
EV=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'evidence')
def threads(d):
    idx=[i for i,z in enumerate(d['dZ']) if z!=0]; out=[]
    for a,b in zip(idx[:-1],idx[1:]):
        if np.sign(d['dZ'][a])!=np.sign(d['dZ'][b]) and d['two'][a] and d['two'][b]: out.append([d['t'][a],d['t'][b]])
    return out
def after(d,t):
    i=d['t'].index(t); s=d['strengths'][i+1:i+6]; return float(np.mean([min(x)/max(x) for x in s])) if s else None
rows={}
for n in ('h025-gap-7','h025-gap-10','h025-gap-14','h024-leapfrog-96'):
    d=json.load(open(os.path.join(EV,n+'.json'))); th=threads(d)
    Pi=np.array(d['Pi']); fwd=float((Pi[:,2:]>0).mean())
    rows[n]={'N':d['N'],'Re':round(d['Re']),'a':d['a'],'d0':d['d0'],'threads':th,'weak_after_thread':after(d,th[0][1]) if th else None,'first_single':d['first_single'],
             'balance_ratio_mean':d['balance_ratio_mean'],'balance_ratio_min':d['balance_ratio_min'],'balance_ratio_max':d['balance_ratio_max'],'closure_max':d['transfer_closure_max'],
             'Pi_peak':float(max(d['Pi_max'])),'Pi_peak_t':d['t'][int(np.argmax(d['Pi_max']))],'forward_flux_fraction':fwd,'umax':d['umax']}
    print(n,rows[n])
json.dump(rows,open(os.path.join(EV,'h025-boundary.json'),'w'))
