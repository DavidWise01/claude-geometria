# CI lamp brace-fluid: the lattice fluid's foundations, exactly, with known-bads that must make noise.
import sys, os, numpy as np
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import lbm, measure_fluid as M
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
W=[F(1,3)]+[F(1,18)]*6+[F(1,36)]*12
check(sum(W)==1 and M.iso4(W),'D3Q19 weights sum to 1 and their fourth moment is isotropic (exact)')
check(not M.iso4([F(1,3)]+[F(1,12)]*6+[F(1,72)]*12),'KNOWN-BAD: a weight set that also sums to 1 is not isotropic')
r=M.shear(1.0,steps=200); check(abs(r['nu_measured']-r['nu_theory'])/r['nu_theory']<1e-3,'shear wave at tau 1: nu = (tau - 1/2)/3 within 0.1%')
b=M.shear(0.45,steps=200); check(b['blew_up_at_step'] is not None,'KNOWN-BAD: tau 0.45 (negative viscosity) blows up')
rng=np.random.default_rng(3); u=0.02*rng.standard_normal((3,8,8,8)); f=lbm.init(u); m0=f.sum()
for _ in range(50): f=lbm.step(f,0.7)
check(abs(f.sum()-m0)/m0<1e-12,'mass conserved over 50 steps')
print({'assertions':n_})
