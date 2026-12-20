# CI lamp brace-c: the C solver is the Python rule, and the energy-transfer meter closes, each with a known-bad.
import sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import lbm, lbmc; from analyze import Analyzer
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
rng=np.random.default_rng(5); N=16; u=0.03*rng.standard_normal((3,N,N,N)); f=lbm.init(u)
for _ in range(50): f=lbm.step(f,0.7)
_,up=lbm.moments(f); uc=[x for t,x in lbmc.run(u,0.7,50,50)][-1]; ub=[x for t,x in lbmc.run(u,0.75,50,50)][-1]
check(np.abs(uc-up).max()<1e-8,'C solver = Python solver after 50 steps (to float32 output rounding)')
check(np.abs(ub-up).max()>1e-5,'KNOWN-BAD: the C solver at the wrong tau is caught')
v=lbm.velocity_from_vorticity(lbm.ring_vorticity(16,5,1.5,1,8))+0.01*rng.standard_normal((3,16,16,16)); a=Analyzer(16)
check(a(v,False)['closure']<1e-12,'skew-symmetric transfer closes exactly on a non-solenoidal field')
uh=np.fft.fftn(v,axes=(1,2,3)); K=a.K; adv=np.stack([sum(v[j]*np.real(np.fft.ifftn(1j*K[j]*uh[i])) for j in range(3)) for i in range(3)])
Tadv=-np.real(np.conj(uh)*np.fft.fftn(adv,axes=(1,2,3))).sum(0); check(abs(Tadv.sum())/np.abs(Tadv).sum()>1e-3,'KNOWN-BAD: the advective form does not close on it')
from passes import threads, old_counter
tt=list(range(0,200,25)); dz=[8,5,2,0,-2,-5,-7,-7]; tw=[True]*8
check(len(threads(tt,dz,tw))==1,'a pass sampled through an exact 0 is counted once')
check(old_counter(dz,tw)==0,'KNOWN-BAD: the old counter misses it')
check(len(threads(tt,dz,[True]*3+[False]*5))==0,'no pass is counted once a ring is gone')
check(len(threads(tt,[8,6,4,3,3,4,6,8],tw))==0,'an approach that turns back is not a pass')
from passes import refuse_from, refused
two=[True,True,False,False,False,True,True]; zs=[-3.0,-1.0,0.4,2.0,40.0,133.7,135.0]
stop=refuse_from(two); kept=refused(zs,stop)
check(stop==2 and kept[:2]==[-3.0,-1.0] and all(v is None for v in kept[2:]),'positions refused from the first of three lost samples')
check(max(zs)>100,'KNOWN-BAD: without refusal a wrapped position (133.7) is readable')
check(refuse_from([True,False,False,True,True])==5,'two lost samples then found again is not a loss')
check(len(threads([0,10,20,30],[2,None,None,-2],[True,True,True,True]))==1,'refused (None) samples are skipped, not counted')
from passes import crossings
tt=[0,10,20,30,40]; dZ=[3,1,-1,-2,-3]; dZc=[3.0,1.2,0.6,0.5,0.7]; tw=[True]*5
check(len(threads(tt,dZ,tw))==1,'KNOWN-BAD: the whole-cell counter calls a pass when only the peak cells swap')
check(len(crossings(tt,dZc,tw))==0,'the centre counter does not: the centres never crossed')
check(len(crossings(tt,[3.0,1.0,-0.4,-2.0,-3.0],tw))==1,'a real crossing of centres is counted')
print({'assertions':n_})
