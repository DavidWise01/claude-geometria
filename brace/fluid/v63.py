# v0+63. Sealed in PREDICTIONS-v0+63.txt (with drawer lookups) before the runs. Both rulers reported; fitted default.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
V61=json.load(open(os.path.join(EV,'h135-v61.json')))
WIDE=V61['wide']['fit']; TIGHT0=V61['tight']['fit']   # 19.663 (154 box), 19.904 (h125, 128 box, unshifted)
RUNS={'ts':('h138-r24s-128-gap-42-s25',1300.0,2.0),'c4x':('h139-core4-180-gap-36',1217.2,2.0)}
res={'wide_r24':WIDE,'tight_r24_unshifted':TIGHT0}
for k,(n,tc,L) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    b=onset.both(n,tc,L); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset']}; print(k,res[k])
if 'ts' in res:
    res['push_shifted']=round((res['ts']['fit']-WIDE)/1.2,3); res['push_unshifted']=round((TIGHT0-WIDE)/1.2,3)
    res['push_mean']=round((res['push_shifted']+res['push_unshifted'])/2,3); res['U1']=0.15<=res['push_shifted']<=0.25
if 'c4x' in res: res['U2']=abs(res['c4x']['fit']-16.304)<=0.03; res['c4_steps']=[16.392,16.304,res['c4x']['fit']]
print({k:res[k] for k in ('push_shifted','push_unshifted','push_mean','U1','U2','c4_steps') if k in res})
json.dump(res,open(os.path.join(EV,'h138-v63.json'),'w'))
# AMBER: how the box offset falls with box width (radii 6.4, 7.7, 9.0): fit f(L) = f_inf + A L^-p through the three
# core-4 onsets; the exponent p is solved from the ratio of the two moves, then f_inf follows.
if 'c4x' in res:
    import numpy as np
    from scipy.optimize import brentq
    L=np.array([128,154,180])/20.0; f=np.array(res['c4_steps']); rat=(f[0]-f[1])/(f[1]-f[2])
    p=brentq(lambda p:(L[0]**-p-L[1]**-p)/(L[1]**-p-L[2]**-p)-rat,0.1,20); A=(f[0]-f[1])/(L[0]**-p-L[1]**-p); finf=f[2]-A*L[2]**-p
    res['falloff']={'ratio':round(float(rat),3),'p':round(float(p),2),'f_inf':round(float(finf),3),'offset_at_9':round(float(f[2]-finf),3),'offset_at_7.7':round(float(f[1]-finf),3),'offset_at_6.4':round(float(f[0]-finf),3),'radii_for_0.01':round(float((A/0.01)**(1/p)),1)}
    print(res['falloff']); json.dump(res,open(os.path.join(EV,'h138-v63.json'),'w'))
