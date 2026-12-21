# H093 (F2): how the rear core lengthens. Stored shape data only (swirl-weighted spreads over the half-peak region),
# 128^3 at gaps 8.5, 10, 12, 14, 16. The rear ring is the one with the smaller centre radius at half the crossing time
# (dRc = R_a - R_b; the shape list follows the same ring order). Aspect L = sigma_z / sigma_r per ring.
# Question: does the rear core's lengthening follow TIME (t / t_cross) or GEOMETRY (how close the rings are, |dZ|)?
# The better driver is the one at which the five gaps collapse onto one curve (smaller spread across gaps).
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import evidence
RUNS={'8.5':'h068-basin-128-gap-17','10':'h068-basin-128-gap-20','12':'h075-basin-128-gap-24','14':'h079-basin-128-gap-28','16':'h079-basin-128-gap-32'}
TC=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']
def series(name,L,tc):
    d=evidence.load(name); t=np.array(d['t'])/L**2; sh=d['shape']; dz=d['dZc']; dR=d['dRc']
    i=int(np.argmin(abs(t-tc/2))); rear=0 if (dR[i] is not None and dR[i]<0) else 1
    rows=[]
    for k in range(len(t)):
        s=sh[k]
        if t[k]>tc or not s or s[rear][0] is None or s[1-rear][0] is None or dz[k] is None: continue
        rows.append((t[k],abs(dz[k])/L,s[rear][1]/s[rear][0],s[1-rear][1]/s[1-rear][0]))
    return np.array(rows),rear
out={'gaps':{}}
for g,n in RUNS.items():
    A,rear=series(n,2.0,TC[g]); tc=TC[g]
    on=next((r[0] for r in A if r[2]>1.25),None)
    late=A[A[:,0]>0.7*tc]; rate=float(np.polyfit(late[:,0],late[:,2],1)[0]) if len(late)>2 else None
    out['gaps'][g]={'tc':tc,'rear_index':rear,'L_rear_at_cross':round(float(A[-1,2]),3),'L_front_at_cross':round(float(A[-1,3]),3),
      'onset_t':None if on is None else round(float(on),1),'onset_frac':None if on is None else round(float(on/tc),3),
      'onset_dz':None if on is None else round(float(np.interp(on,A[:,0],A[:,1])),2),'late_rate_per_100':None if rate is None else round(rate*100,4),
      'by_frac':{f:round(float(np.interp(f*tc,A[:,0],A[:,2])),3) for f in (0.25,0.5,0.75,0.9)},
      'by_dz':{}}
    o=np.argsort(A[:,1])
    for z in (12,8,6,4,2):
        out['gaps'][g]['by_dz'][z]=round(float(np.interp(z,A[o,1],A[o,2])),3) if A[:,1].min()<=z<=A[:,1].max() else None
    print(g,{k:v for k,v in out['gaps'][g].items() if k!='tc'},flush=True)
def spread(key,sub):
    v=[out['gaps'][g][key][sub] for g in RUNS if out['gaps'][g][key][sub] is not None]
    return (round(float(np.std(v)/np.mean(v)),4),len(v)) if len(v)>=3 else (None,len(v))
out['spread_by_frac']={f:spread('by_frac',f) for f in (0.25,0.5,0.75,0.9)}
out['spread_by_dz']={z:spread('by_dz',z) for z in (12,8,6,4,2)}
out['onset_frac_spread']=round(float(np.std([out['gaps'][g]['onset_frac'] for g in RUNS])/np.mean([out['gaps'][g]['onset_frac'] for g in RUNS])),4)
out['onset_dz_spread']=round(float(np.std([out['gaps'][g]['onset_dz'] for g in RUNS])/np.mean([out['gaps'][g]['onset_dz'] for g in RUNS])),4)
json.dump(out,open(os.path.join(EV,'h093-lengthen.json'),'w'))
print('spread by t/tc',out['spread_by_frac']); print('spread by |dZ|',out['spread_by_dz']); print('onset spread frac',out['onset_frac_spread'],'dz',out['onset_dz_spread'])

# v0+42 (second look, same turn): at fixed ABSOLUTE times both rings lengthen, the rear more, and closer starts lengthen
# faster. Fit (L - 1) against gap at t = 50, 100, 150 as a power law; also the front ring.
abs_t={}
for g,n in RUNS.items():
    A,_=series(n,2.0,TC[g]); abs_t[g]={str(t):{'rear':round(float(np.interp(t,A[:,0],A[:,2])),3),'front':round(float(np.interp(t,A[:,0],A[:,3])),3)} for t in (25,50,100,150,200,250)}
out['abs_t']=abs_t; out['power']={}
G=np.array([float(g) for g in RUNS])
for t in ('50','100','150'):
    for ring in ('rear','front'):
        y=np.array([abs_t[g][t][ring]-1 for g in RUNS])
        if (y>0).all(): out['power'][t+'_'+ring]=round(float(np.polyfit(np.log(G),np.log(y),1)[0]),3)
json.dump(out,open(os.path.join(EV,'h093-lengthen.json'),'w')); print('power of gap in (L-1):',out['power'])
