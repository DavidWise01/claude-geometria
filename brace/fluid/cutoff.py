# H034: what decides a pass? For every approach of two rings in the record, take the sample where both rings are
# present and the axial gap |dZ| is smallest (the crossing, or the closest they got before merging), and record the
# rear ring's head start |dR| there: in lattice cells, and in grown core radii a(t) = sqrt(a0^2 + 4 nu t).
# Written before running (prediction): "a ring passes if it is at least about 4 cells smaller", i.e. every pass has
# |dR| >= 4 at the crossing and every merge has |dR| < 4.
# Gate written with it: the 160^3 run is worth its cost only if thinner cores give a larger head start at the first
# crossing, relative to the ring radius.
import sys, os, json, math
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
RUNS=['h025-gap-7','h029-gap-8','h029-gap-9','h025-gap-10','h034-gap-12','h025-gap-14','h033-re300-gap-9','h033-re300-gap-10','h024-leapfrog-96','h028-leapfrog-128','h031-leapfrog-128-gap12']
def window_event(d,lo,hi,kind):
    idx=[i for i,t in enumerate(d['t']) if lo<=t<=hi and d['two'][i]]
    i=min(idx,key=lambda j:(abs(d['dZ'][j]),-d['t'][j])); t=d['t'][i]; a=math.sqrt(d['a']**2+4*d['nu']*t)
    return {'kind':kind,'t':t,'dZ':d['dZ'][i],'head_cells':abs(d['dR'][i]),'a_t':round(a,3),'head_cores':round(abs(d['dR'][i])/a,3),'head_over_R':round(abs(d['dR'][i])/d['R'],3)}
rows=[]
for n in RUNS:
    d=json.load(open(os.path.join(EV,n+'.json'))); th=threads(d['t'],d['dZ'],d['two']); fs=d['first_single']
    base={'run':n,'N':d['N'],'R':d['R'],'a0':d['a'],'Re':round(d['Re']),'d0':d['d0']}
    if th:
        rows.append(base|{'approach':1}|window_event(d,0,th[0][1],'pass'))
        if fs and d['N']==128:   # the second approach starts where the reopened gap is widest after the pass
            after=[i for i,t in enumerate(d['t']) if th[0][1]<t<fs and d['two'][i]]; i0=max(after,key=lambda j:(abs(d['dZ'][j]),-d['t'][j]))
            rows.append(base|{'approach':2}|window_event(d,d['t'][i0],fs,'merge'))
    else: rows.append(base|{'approach':1}|window_event(d,0,fs,'merge'))
for r in rows: print(r)
P=[r for r in rows if r['kind']=='pass']; M=[r for r in rows if r['kind']=='merge']
pred=all(r['head_cells']>=4 for r in P) and all(r['head_cells']<4 for r in M)
gapc=[min(r['head_cells'] for r in P),max(r['head_cells'] for r in M)]
gapk=[min(r['head_cores'] for r in P),max(r['head_cores'] for r in M)]
first={str(a):[r['head_over_R'] for r in rows if r['a0']==a and r['approach']==1 and r['kind']=='pass'] for a in (2.0,1.5,1.2)}
gate=min(first['1.2'])>max(first['2.0'])
out={'rows':rows,'prediction_4_cells':pred,'cells_min_pass_max_merge':gapc,'cores_min_pass_max_merge':gapk,'separates_in_cores':gapk[0]>gapk[1],
     'first_pass_head_over_R_by_core':first,'gate_thinner_core_widens':gate}
json.dump(out,open(os.path.join(EV,'h034-cutoff.json'),'w')); print({k:v for k,v in out.items() if k!='rows'})
