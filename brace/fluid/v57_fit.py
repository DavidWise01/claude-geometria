# v0+57 fitted onset ruler (written after seeing the gap-18.5 fork, before any v0+57 run output was read).
# v49.onset takes the FIRST stored row where the rear ring's sigma_z/sigma_r reaches 2. Where that ratio climbs slowly
# and jitters (+-0.03 row to row), a jitter decides which row is first, and the onset radius jumps with it. This ruler
# instead fits a straight line to every row whose ratio lies in [1.7, 2.3], from 250 before to 100 after v49's onset
# row, and takes the time where the line reaches 2; the rear radius at that time comes from a line fitted to the same
# rows. Same rear-ring choice as v49 (smaller centre radius at half the pass).
import sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import evidence
def fitonset(name,tc,L=2.0,lo=1.7,hi=2.3):
    d=evidence.load(name); t=np.array(d['t'])/L**2; sh=d['shape']; Rc=np.array(d['Rc'],float); dR=d['dRc']
    i=int(np.argmin(abs(t-tc/2))); rear=0 if dR[i]<0 else 1
    a=np.array([(s[rear][1]/s[rear][0]) if s and s[rear][0] else np.nan for s in sh]); r=Rc[:,rear]
    k=next(j for j in range(len(t)) if a[j]>=2)
    w=(a>=lo)&(a<=hi)&np.isfinite(a)&(t<=t[k]+100)&(t>=t[k]-250)
    p=np.polyfit(t[w],a[w],1); tx=(2-p[1])/p[0]; q=np.polyfit(t[w],r[w],1)
    return {'onset':round(float(tx),2),'Rc_rear_128':round(float(np.polyval(q,tx))*2.0/L,3),'rows':int(w.sum())}
