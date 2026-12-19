# Post-processing for H028/H029: pass-throughs counted as in boundary.py (sign flip of the axial separation between the
# nearest non-zero samples, both rings present at both), applied to the 128^3 run and to gaps 8 and 9.
import os, json, numpy as np
EV=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'evidence')
def threads(d):
    idx=[i for i,z in enumerate(d['dZ']) if z!=0]; out=[]
    for a,b in zip(idx[:-1],idx[1:]):
        if np.sign(d['dZ'][a])!=np.sign(d['dZ'][b]) and d['two'][a] and d['two'][b]: out.append([d['t'][a],d['t'][b]])
    return out
rows={}
old=json.load(open(os.path.join(EV,'h025-boundary.json')))
for n in ('h025-gap-7','h029-gap-8','h029-gap-9','h025-gap-10','h025-gap-14','h028-leapfrog-128'):
    d=json.load(open(os.path.join(EV,n+'.json'))); th=threads(d)
    i=d['t'].index(th[0][1]) if th else None
    rows[n]={'d0':d['d0'],'N':d['N'],'Re':round(d['Re']),'threads':th,'first_single':d['first_single'],'balance_ratio_mean':d['balance_ratio_mean'],'closure_max':d['transfer_closure_max'],
             'ratio_after_first_pass':[round(min(s)/max(s),3) for s in d['strengths'][i+1:i+9]] if th else None}
    print(n,rows[n])
json.dump(rows,open(os.path.join(EV,'h029-boundary.json'),'w'))
