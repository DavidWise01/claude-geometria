# H047 follow-up: near the line, "pass" and "merge" are not two outcomes. With 10-step sampling, five events the 40-step
# runs called merges show the rear ring crossing the front ring's plane with both rings present, then merging.
# So measure the outcome as a NUMBER: penetration = how far (in cells, sub-cell positions) the rear ring got past the
# front ring's plane while both rings were present (negative: the gap it never closed); and survival = how many steps
# both rings lasted after the first crossing. Window: up to the first SUSTAINED single ring (3 samples in a row), so a
# ring lost for one sample and found again does not end it, and positions after a ring is gone (which wrap round the
# periodic box: a first version read 133.7 cells) are never used. Then: does penetration rise smoothly with head start?
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
V=json.load(open(os.path.join(EV,'h047-v30.json')))
rows=[]
for r in V['rows']:
    d=J('h047-fine-'+r['event']); s0=-1 if d['dZ'][0]<0 else 1     # rear ring: passing means dZ changes sign from s0
    n=len(d['t']); stop=next((i for i in range(n-2) if not (d['two'][i] or d['two'][i+1] or d['two'][i+2])),n)   # first sustained single (3 samples, 30 steps)
    two=[i for i in range(stop) if d['two'][i]]
    pen=max(-s0*d['dZc'][i] for i in two)                           # >0: rear ring got past the front ring's plane
    cross=[i for i in two if -s0*d['dZc'][i]>0]
    surv=(max(d['t'][i] for i in two if d['t'][i]>=d['t'][cross[0]])-d['t'][cross[0]]) if cross else None
    # largest half-peak head start over the approach (up to the first crossing, or the last two-ring sample)
    end=d['t'][cross[0]] if cross else max(d['t'][i] for i in two)
    hmax=max(abs(d['dRc'][i]) for i in two if d['t'][i]<=end)
    rows.append({'event':r['event'],'sustained_single_from':d['t'][stop] if stop<n else None,'coarse_kind':r['coarse_kind'],'fine_kind':r['kind'],'head_half_max':round(hmax,3),'penetration':round(pen,3),'survival_steps':surv})
    print(rows[-1])
import numpy as np
h=np.array([r['head_half_max'] for r in rows]); p=np.array([r['penetration'] for r in rows])
rho=float(np.corrcoef(np.argsort(np.argsort(h)),np.argsort(np.argsort(p)))[0,1])   # rank correlation
order=np.argsort(h); mono=int(sum(1 for a,b in zip(order[:-1],order[1:]) if p[b]<p[a]))
out={'rows':rows,'spearman':round(rho,3),'order_breaks':mono,'crossed':sum(1 for r in rows if r['penetration']>0),
     'coarse_merges_that_crossed':[r['event'] for r in rows if r['coarse_kind']=='merge' and r['penetration']>0]}
json.dump(out,open(os.path.join(EV,'h047-penetration.json'),'w')); print({k:v for k,v in out.items() if k!='rows'})
