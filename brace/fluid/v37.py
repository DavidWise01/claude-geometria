# H075-H077 post-processing (A1-A3 in PREDICTIONS-v0+37.txt). Basin detector; evidence.load refuses anything else.
# Crossing time on the 64^3 time scale (t / L^2): the bracket (last sample before, first after the centres' sign change)
# and a linear interpolation of the centre separation inside it.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
import evidence
def cross(n,L):
    d=evidence.load(n); cr=crossings(d['t'],d['dZc'],d['two'])
    if not cr: return None
    a=d['t'].index(cr[0][0]); b=d['t'].index(cr[0][1]); za,zb=abs(d['dZc'][a]),abs(d['dZc'][b])
    ti=d['t'][a]+(d['t'][b]-d['t'][a])*za/(za+zb)
    return {'run':n,'bracket':[round(d['t'][a]/L**2,2),round(d['t'][b]/L**2,2)],'interp':round(ti/L**2,2),'width':round((d['t'][b]-d['t'][a])/L**2,2)}
RUNS={'8.5':[('64','h068-basin-64-gap-8.5',1),('96','h068-basin-96-gap-12.75',1.5),('128','h068-basin-128-gap-17',2),('160','h075-basin-160-gap-21.25',2.5)],
      '10':[('64','h068-basin-64-gap-10',1),('96','h068-basin-96-gap-15',1.5),('128','h068-basin-128-gap-20',2),('160','h069-basin-160-gap-25',2.5)],
      '12':[('64','h075-basin-64-gap-12',1),('96','h075-basin-96-gap-18',1.5),('128','h075-basin-128-gap-24',2),('160','h075-basin-160-gap-30',2.5)]}
out={'curve':{}}
for gap,rs in RUNS.items():
    out['curve'][gap]={g:cross(n,L) for g,n,L in rs}
def conv(gap,key='interp'):
    c=out['curve'][gap]; v=[c[g][key] if key=='interp' else sum(c[g]['bracket'])/2 for g in ('96','128','160')]
    return {'d96_128':round(v[1]-v[0],2),'d128_160':round(v[2]-v[1],2),'ok':abs(v[2]-v[1])<=3 and abs(v[2]-v[1])<abs(v[1]-v[0])}
out['conv']={g:conv(g) for g in RUNS}
out['A1']=out['conv']['8.5']['ok'] and out['conv']['12']['ok']
# A2: 96^3 small gaps (64^3 units 4, 5, 5.5) with v0+36's 6, 7, 8
L2=[]
for g,n in ((4,'h076-basin-96-gap-6'),(5,'h076-basin-96-gap-7.5'),(5.5,'h076-basin-96-gap-8.25'),(6,'h071-basin-96-gap-9'),(6.67,'h071-basin-96-gap-10.5'),(8,'h071-basin-96-gap-12')):
    d=evidence.load(n); cr=crossings(d['t'],d['dZc'],d['two'])
    idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]
    L2.append({'gap':g,'out':'cross' if cr else 'merge','closest':round(min(abs(d['dZc'][i]) for i in idx)/1.5,3),'first_single':d['first_single']})
out['line96']=L2; out['A2']=L2[0]['out']=='merge' and L2[2]['out']=='cross'
mx=max(r['gap'] for r in L2 if r['out']=='merge'); mn=min(r['gap'] for r in L2 if r['out']=='cross'); out['line96_between']=[mx,mn]
# A3: every-step crossings
S=[]
for g,n,L,old in (('64','h077-step-64-gap-10',1,[370,380]),('96','h077-step-96-gap-15',1.5,[364.44,373.33]),('128','h077-step-128-gap-20',2,[362.5,368.75])):
    c=cross(n,L); c['old_bracket']=old; c['inside']=old[0]-1e-9<=c['bracket'][0] and c['bracket'][1]<=old[1]+1e-9; S.append(c)
out['step']=S; out['A3_inside']=all(s['inside'] for s in S)
v=[s['interp'] for s in S]; out['A3_shrink']=abs(v[2]-v[1])<abs(v[1]-v[0]); out['A3']=out['A3_inside'] and out['A3_shrink']
# how good is the linear interpolation? compare the coarse runs' interpolation with the every-step crossing
out['interp_check']={g:round(out['curve']['10'][g]['interp']-s['interp'],2) for g,s in zip(('64','96','128'),S)}
json.dump(out,open(os.path.join(EV,'h075-v37.json'),'w'))
print(json.dumps({k:v for k,v in out.items()},indent=0)[:3000])
