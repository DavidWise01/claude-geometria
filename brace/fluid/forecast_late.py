# H045: the forecast called late (R3 in PREDICTIONS-v0+29.txt, written before this was run).
# Rule: at the first two-ring sample of an approach where the axial gap |dZ| is 2 or less, call MERGE if the rear ring's
# head start |dR| is under 4.71 cells x (R/10), else PASS (4.71: the middle of the v0+28 line, 4.60-4.82). Sub-cell positions where the run has them (64^3, v0+27 on),
# whole cells otherwise (96^3, 128^3). The outcome is read only afterwards, from passes.py and first_single.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
RUNS=[f'h036-sub-gap-{g}' for g in (7,8,9,10,12,14)]+['h036-sub-re300-gap-9','h036-sub-re300-gap-10','h037-unequal-gap-9','h037-unequal-gap-12',
      'h024-leapfrog-96','h028-leapfrog-128','h031-leapfrog-128-gap12']
def approaches(d):
    th=threads(d['t'],d['dZ'],d['two']); fs=d['first_single']; out=[(0,th[0][1] if th else fs,'pass' if th else 'merge')]
    if th and d['N']==128:
        after=[i for i,t in enumerate(d['t']) if th[0][1]<t<fs and d['two'][i]]; i0=max(after,key=lambda j:(abs(d['dZ'][j]),-d['t'][j]))
        out.append((d['t'][i0],fs,'merge' if len(th)<2 else 'pass'))
    return out
rows=[]
for n in RUNS:
    d=J(n); sub='dZc' in d; Z=d['dZc'] if sub else d['dZ']; Rr=d['dRc'] if sub else d['dR']; thr=4.71*d["R"]/10
    for k,(lo,hi,truth) in enumerate(approaches(d)):
        idx=[i for i,t in enumerate(d['t']) if lo<=t<=hi and d['two'][i] and abs(Z[i])<=2]
        if not idx: rows.append({'run':n,'approach':k+1,'truth':truth,'forecast':None,'note':'never within 2'}); continue
        i=idx[0]; f='merge' if abs(Rr[i])<thr else 'pass'
        rows.append({'run':n,'approach':k+1,'sub_cell':sub,'t_call':d['t'][i],'t_outcome':hi,'gap_at_call':round(abs(Z[i]),3),'head_at_call':round(abs(Rr[i]),3),'threshold':round(thr,2),'forecast':f,'truth':truth,'right':f==truth})
for r in rows: print(r)
right=sum(1 for r in rows if r.get('right')); n=len(rows)
out={'rows':rows,'right':right,'n':n,'R3_at_least_13':right>=13,
     'wrong':[(r['run'],r['approach']) for r in rows if r.get('forecast') and not r['right']]}
json.dump(out,open(os.path.join(EV,'h045-forecast-late.json'),'w')); print({k:v for k,v in out.items() if k!='rows'})
