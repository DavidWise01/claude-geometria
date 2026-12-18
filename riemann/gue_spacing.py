# Riemann zeros as energy levels: nearest-neighbour spacing statistics.
# The first 400 zeros are unfolded with the smooth count
#   N(t) = (t/2pi) log(t/(2pi e)) + 7/8
# so their mean spacing is 1. Chaotic quantum levels (GUE) repel: few small
# gaps, spacing variance ~0.18 (Wigner surmise). Independent random points
# (Poisson) do not: variance 1, many small gaps.
# This MEASURES which the zeros resemble. It is evidence, not a proof:
# the operator behind the zeros (Hilbert-Polya) is a conjecture.
# KNOWN-BAD: a seeded Poisson sample must fail the same GUE test.
import mpmath as mp, numpy as np
mp.mp.dps=15
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
K=400
g=np.array([float(mp.zetazero(k).imag) for k in range(1,K+1)])
check(np.all(np.diff(g)>0),'zeros are increasing')
unf=g/(2*np.pi)*np.log(g/(2*np.pi*np.e))+7/8
s=np.diff(unf); s=s/s.mean()
var=float(s.var()); small=float((s<0.25).mean())
def gue_like(sp):
    v=sp.var(); f=(sp<0.25).mean()
    return abs(v-0.178)<0.08 and f<0.05
check(gue_like(s),'zeros: GUE-like (variance near 0.178, few gaps < 0.25)')
check(abs(var-1.0)>0.5,'zeros: far from Poisson variance 1')
rng=np.random.default_rng(1843); p=rng.exponential(1.0,K-1)
check(not gue_like(p),'KNOWN-BAD: Poisson sample fails the GUE test')
print({'assertions':n_,'zeros':K,'spacing_variance':round(var,4),'fraction_gaps_below_0.25':round(small,4),
       'gue_wigner_variance':0.178,'poisson_variance':1.0,'poisson_sample_variance':round(float(p.var()),4)})
