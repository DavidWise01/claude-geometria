# v0+49. Sealed in PREDICTIONS-v0+49.txt before the runs (M4 appended mid-run, before any output was read).
# Onset: the first stored row where the rear ring's sigma_z / sigma_r (H093's ruler, stored every row) is >= 2.
# The rear ring is the one with the smaller centre radius at half the pass time. Pass: gap 14 the detector's 726.42;
# gap 21 and Re 300 the locked ridge measure in the same run.
import sys, os, json, hashlib
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v45_head, v47, evidence
H=hashlib.sha256(open(os.path.join(HERE,'v45_head.py'),'rb').read()).hexdigest()[:16]
assert H=='41ed918546175483', 'the ridge measure changed after it was sealed: '+H
def onset(name,tc,L=2.0):
    d=evidence.load(name); t=np.array(d['t'])/L**2; sh=d['shape']; dR=d['dRc']; Rc=np.array(d['Rc'],dtype=float)
    i=int(np.argmin(abs(t-tc/2))); rear=0 if dR[i]<0 else 1
    for k in range(len(t)):
        s=sh[k]
        if t[k]<=tc and s and s[rear][0] and s[rear][1]/s[rear][0]>=2:
            # linear interpolation to the crossing of 2 between rows k-1 and k
            a0=sh[k-1][rear][1]/sh[k-1][rear][0]; a1=s[rear][1]/s[rear][0]; tt=t[k-1]+(t[k]-t[k-1])*(2-a0)/(a1-a0)
            return {'onset_row':float(t[k]),'onset':round(float(tt),2),'share':round(float(tt/tc),4),'Rc_rear':round(float(Rc[k,rear]),3),'Rc_front':round(float(Rc[k,1-rear]),3)}
    return None
if __name__=='__main__':
    res={'ridge_measure_sha256_prefix':H}
    for key,name,tc_src in (('g14','h112-onset-128-gap-28',726.42),('g21','h112-onset-128-gap-42','ridge'),('re300','h113-re300-128-gap-35','ridge')):
        if not os.path.exists(os.path.join(EV,name+'.json')): continue
        tc=tc_src
        if tc_src=='ridge':
            r=v45_head.head(name,2.0); tc=v47.crossing(r['series'])
        o=onset(name,tc); res[key]={'run':name,'pass':tc,**(o or {})}; print(key,res[key])
    if 'g14' in res and 'g21' in res: res['M1']=all(0.49<=res[k]['share']<=0.55 for k in ('g14','g21'))
    if 're300' in res: res['M2']=0.49<=res['re300']['share']<=0.55
    if 'g21' in res: res['M3']={'pass':res['g21']['pass'],'err_pct':round((res['g21']['pass']-1745)/1745*100,3),'lit':abs(res['g21']['pass']-1745)/1745<=0.02}
    ks=[k for k in ('g14','g21','re300') if k in res]
    if len(ks)==3: res['M4']=all(15.5<=res[k]['Rc_rear']<=17.1 for k in ks)
    print({k:res[k] for k in ('M1','M2','M3','M4') if k in res})
    json.dump(res,open(os.path.join(EV,'h112-v49.json'),'w'))
