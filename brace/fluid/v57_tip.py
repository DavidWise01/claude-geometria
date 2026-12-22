# v0+57, recommendation 3 (no runs): what tips the gap-18.5 core-5 run high or low. Row by row, the shifted (high) and
# unshifted (low) runs track each other: the rear ring's radius differs by 0.07 or less up to t = 600. What differs is
# where the rear ring's sigma_z/sigma_r first touches 2. This file measures, for every core-4/core-5 run on file, how
# steeply that ratio climbs through 2 and how much it jitters from row to row, and turns those into an onset-time error
# (jitter / slope) and an onset-radius error (that time times the rear ring's shrink rate).
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import evidence
def cond(name,tc,L=2.0):
    d=evidence.load(name); t=np.array(d['t'])/L**2; sh=d['shape']; Rc=np.array(d['Rc'],float); dR=d['dRc']
    i=int(np.argmin(abs(t-tc/2))); rear=0 if dR[i]<0 else 1
    a=np.array([(s[rear][1]/s[rear][0]) if s and s[rear][0] else np.nan for s in sh]); r=Rc[:,rear]
    k=next(j for j in range(len(t)) if a[j]>=2)
    w=(t>=t[k]-150)&(t<=t[k]+25)&np.isfinite(a)
    p=np.polyfit(t[w],a[w],2); fit=np.polyval(p,t[w]); jit=float(np.std(a[w]-fit))
    tx=float(t[k]); slope=float(np.polyval(np.polyder(p),tx)); q=np.polyfit(t[w],r[w],1)
    dt=jit/slope if slope>0 else float('inf')
    return {'run':name,'onset_row':tx,'slope_per_100t':round(slope*100,4),'jitter':round(jit,4),'dt_onset':round(dt,1),'shrink_per_100t':round(-q[0]*100,3),'dR_onset':round(dt*-q[0]*2.0/L,3)}
RUNS=[('g18 c5 high','h122-core5-128-gap-36',1217.2),('g18.5 c5 low','h124-core5-128-gap-37',1297),('g18.5 c5 high (shift .37)','h127-core5-128-gap-37-shift',1297),
      ('g18.25 c5','h128-core5-128-gap-36.5',1297),('g19 c5','h120-core5-128-gap-38',1378.4),('g21 c5','h119-core5-128-gap-42',1746),
      ('g18 c4','h106-maps-128-gap-36',1217.2),('g18.5 c4','h124-core4-128-gap-37',1297),('g18.5 c4 shift','h127-core4-128-gap-37-shift',1297),('g18.25 c4','h128-core4-128-gap-36.5',1297)]
res={}
for lab,n,tc in RUNS:
    if os.path.exists(os.path.join(EV,n+'.json')): res[lab]=cond(n,tc); print(lab,res[lab])
json.dump(res,open(os.path.join(EV,'h129-tip.json'),'w'))
