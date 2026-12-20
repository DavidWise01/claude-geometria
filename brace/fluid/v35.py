# H067-H069 post-processing (Y1-Y3 in PREDICTIONS-v0+35.txt). Basin detector; no penetration window (tombstone 132).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def pen(d):
    s0=-1 if d['dZ'][0]<0 else 1; idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]
    cr=crossings(d['t'],d['dZc'],d['two']); end=cr[0][1] if cr else max(d['t'])
    lost=[d['t'][i] for i in range(len(d['t'])) if d['t'][i]<=end and not d['two'][i]]
    return {'penetration':round(max(-s0*d['dZc'][i] for i in idx),3),'crossings':cr,'lost_before_outcome':lost,'first_single':d['first_single']}
out={}; G={'64':(1.0,{'8.5':'h068-basin-64-gap-8.5','10':'h068-basin-64-gap-10'}),'96':(1.5,{'8.5':'h068-basin-96-gap-12.75','10':'h068-basin-96-gap-15'}),
           '128':(2.0,{'8.5':'h068-basin-128-gap-17','10':'h068-basin-128-gap-20'})}
OLD=json.load(open(os.path.join(EV,'h063-v34.json')))['cont']
OLDN={'64':{'8.5':'h051-quarter-gap-8.5','10':'h051-quarter-gap-10'},'96':{'8.5':'h055-scaled-gap-12.75','10':'h055-scaled-gap-15'},'128':{'8.5':'h061-x2-gap-17','10':'h061-x2-gap-20'}}
R=[]
for g,(L,runs) in G.items():
    for gap,n in runs.items():
        r={'grid':g,'gap':float(gap),'run':n}|pen(J(n)); r['pen_unscaled']=round(r['penetration']/L,3)
        r['old_unscaled']=round(OLD[OLDN[g][gap]]['cont']/L,3); r['diff_old']=round(r['pen_unscaled']-r['old_unscaled'],3); R.append(r)
out['runs']=R
out['Y1']=all(not r['lost_before_outcome'] for r in R)
out['Y2']=all(abs(r['diff_old'])<1 for r in R if r['grid']!='64') and any(abs(r['diff_old'])>=1 for r in R if r['grid']=='64')
d=J('h069-basin-160-gap-25'); x=pen(d); x['pen_unscaled']=round(x['penetration']/2.5,3)
r128=[r for r in R if r['grid']=='128' and r['gap']==10][0]['pen_unscaled']
out['x160']=x|{'r128':r128,'diff':round(x['pen_unscaled']-r128,3),'old160':2.763}; out['Y3']=abs(out['x160']['diff'])<0.5
out['gap10_by_grid']={r['grid']:r['pen_unscaled'] for r in R if r['gap']==10}|{'160':x['pen_unscaled']}
out['gap85_by_grid']={r['grid']:r['pen_unscaled'] for r in R if r['gap']==8.5}
json.dump(out,open(os.path.join(EV,'h067-v35.json'),'w'))
for r in R: print(r)
print({k:v for k,v in out.items() if k!='runs'})
