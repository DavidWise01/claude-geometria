# v0+41 · E1: forecast a crossing from the first third of a run only. Recipe fixed here, before the 160^3 gap-12 run
# finishes: front ring first (ringorder); over the samples up to TCUT, fit each ring's radius R(t) and radial core size
# squared a_r(t)^2 as straight lines in t; extrapolate both; drive the thin model with them (v40_cores' 'radial' mode).
# TCUT is a third of the crossing time the 128^3 curve gives at that gap (the run's own crossing is not used).
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import evidence, ringorder
src=open(os.path.join(HERE,'v40_cores.py')).read().split("m.SMOOTH=0.0\nV=json.load")[0]; exec(compile(src,'v40_cores','exec'))
def early_series(name,Lg,tcut,tend=3000.0):
    d=evidence.load(name); t=np.array(d['t'])/Lg**2; sh=d['shape']; Rc=np.array(d['Rc'])/Lg
    keep=[i for i,s in enumerate(sh) if t[i]<=tcut and s and s[0][0] is not None and s[1][0] is not None]
    t=t[keep]; Rc=Rc[keep]; S=np.array([[sh[i][0][0],sh[i][0][1],sh[i][1][0],sh[i][1][1]] for i in keep])/Lg/K
    if Rc[-1,0]<Rc[-1,1]: Rc=Rc[:,::-1]; S=S[:,[2,3,0,1]]   # front ring = the larger one at the end of the early window
    tt=np.arange(0,tend,1.0); fit=lambda y:np.polyval(np.polyfit(t,y,1),tt)
    R=np.stack([fit(Rc[:,0]),fit(Rc[:,1])],1); ar2=[np.sqrt(np.maximum(fit(S[:,j]**2),0.25)) for j in (0,2)]
    Sx=np.stack([ar2[0],ar2[0],ar2[1],ar2[1]],1)   # only the radial widths are used ('radial' mode)
    return tt,R,Sx,len(keep)
def forecast(name,Lg,gap,tcut,nu=0.005):
    m.SMOOTH=0.0; t,R,S,n=early_series(name,Lg,tcut); return drive(t,R,S,gap,'radial',nu),n
if __name__=='__main__':
    C=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']; V=json.load(open(os.path.join(EV,'h082-v39.json')))
    for g,n in (('14','h082-basin-160-gap-35'),('16','h082-basin-160-gap-40')):
        f,k=forecast(n,2.5,float(g),C[g]/3); print('seen gap',g,'early-third forecast',f,'from',k,'samples; measured',V['c160'][g]['interp'],'err',round(f/V['c160'][g]['interp']-1,4))
