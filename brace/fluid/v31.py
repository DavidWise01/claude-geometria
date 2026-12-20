# H051-H053 post-processing (T1-T3 in PREDICTIONS-v0+31.txt, written before the runs).
# Penetration as in penetration.py (H047): how far, in sub-cell cells, the rear ring got past the front ring's plane
# while both rings were present. Positions are now refused by the runner after a sustained loss (None), so the window
# needs no cut-off of its own here: None samples are simply skipped.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def pen(d):
    s0=-1 if d['dZ'][0]<0 else 1; idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]
    p=max(-s0*d['dZc'][i] for i in idx); cross=[i for i in idx if -s0*d['dZc'][i]>0]
    end=d['t'][cross[0]] if cross else max(d['t'][i] for i in idx); h=max(abs(d['dRc'][i]) for i in idx if d['t'][i]<=end)
    th=threads(d['t'],d['dZ'],d['two'])
    return {'penetration':round(p,3),'head_max':round(h,3),'label':'pass' if th else 'merge','t_cross':d['t'][cross[0]] if cross else None,'refused_from':d.get('refused_from'),'samples':len(d['t'])}
out={}
G=[8.5,8.75,9,9.25,9.5,9.75,10,10.25,10.5,10.75,11]; fmt=lambda g:('%g'%g)
Q=[{'gap':g}|pen(J('h051-quarter-gap-'+fmt(g))) for g in G]; out['quarter']=Q
ps=[q['penetration'] for q in Q]; out['monotone_breaks']=sum(1 for a,b in zip(ps,ps[1:]) if b<a)
part=[q['gap'] for q in Q if -1<q['penetration']<1]; out['partial_gaps']=part; out['partial_span']=(max(part)-min(part)) if part else 0
out['T1']=out['monotone_breaks']==0 and out['partial_span']<=1.0
F={'gap-9':'h047-fine-gap-9','gap-9.5':'h047-fine-gap-9.5','re300-gap-9':'h047-fine-re300-gap-9','unequal-gap-9':'h047-fine-unequal-gap-9','unequal-gap-10':'h047-fine-unequal-gap-10'}
S=[]
for k,f in F.items():
    a=pen(J('h052-step-'+k)); b=J(f); s0=-1 if b['dZ'][0]<0 else 1
    # the 10-step penetration as H047 measured it
    bp=json.load(open(os.path.join(EV,'h047-penetration.json'))); bp={r['event']:r for r in bp['rows']}[k]
    S.append({'event':k}|a|{'pen10':bp['penetration'],'label10':bp['fine_kind'],'dpen':round(a['penetration']-bp['penetration'],3)})
out['step']=S; out['T2_labels_kept']=all(s['label']==s['label10'] for s in S); out['T2_pen_within_03']=all(abs(s['dpen'])<0.3 for s in S); out['T2']=out['T2_labels_kept'] and out['T2_pen_within_03']
C=[{'core':1.5,'gap':g}|pen(J(f'h053-core15-gap-{g}')) for g in (8,9)]+[{'core':2.5,'gap':g}|pen(J(f'h053-core25-gap-{g}')) for g in (10,11)]
out['cores']=C
first=lambda core,rows:min([r['gap'] for r in rows if r['penetration']>0],default=None)
f15=first(1.5,[c for c in C if c['core']==1.5]); f25=first(2.5,[c for c in C if c['core']==2.5]); f2=min([q['gap'] for q in Q if q['penetration']>0],default=None)
out['switch']={'1.5':f15,'2':f2,'2.5':f25}
out['T3']=None not in (f15,f2,f25) and f15<=9 and f2<=10 and f25==11 and f15<=f2<=f25
json.dump(out,open(os.path.join(EV,'h051-v31.json'),'w'))
print(json.dumps({k:v for k,v in out.items()},indent=0)[:4000])
