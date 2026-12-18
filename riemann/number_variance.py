# Riemann zeros: long-range rigidity, from the first 2,000 zeros (cached).
# The cache riemann/zeros2000.json is checked first: every 200th zero is
# recomputed with mpmath, and mpmath counts exactly 2,000 zeros below the
# midpoint between zero 2000 and zero 2001.
# Number variance Sigma^2(L): unfold so the mean spacing is 1, slide a window
# of length L, and take the variance of the count inside it.
#   random points (Poisson):   Sigma^2(L) = L                 (grows like L)
#   chaotic quantum (GUE):     Sigma^2(L) ~ (1/pi^2)(ln(2 pi L) + gamma + 1 - pi^2/8)   (grows like log L)
# Also: nearest-neighbour spacing variance for zeros 1-1000 and 1001-2000,
# to see whether it moves toward the GUE value 0.178 as the height rises.
# KNOWN-BAD: a seeded Poisson sequence must show Sigma^2 ~ L.
import json, mpmath as mp, numpy as np
mp.mp.dps=20
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
g=np.array([float(v) for v in json.load(open('riemann/zeros2000.json'))])
check(len(g)==2000 and np.all(np.diff(g)>0),'2000 increasing zeros in the cache')
for k in range(200,2001,200):
    check(abs(g[k-1]-float(mp.zetazero(k).imag))<1e-9,'cached zero matches recomputation')
mid=(g[-1]+float(mp.zetazero(2001).imag))/2
check(int(mp.nzeros(mid))==2000,'exactly 2000 zeros below the cut: none missing')
unf=g/(2*np.pi)*np.log(g/(2*np.pi*np.e))+7/8
def numvar(x,L,samples=4000):
    lo,hi=x[0],x[-1]-L; starts=np.linspace(lo,hi,samples)
    counts=np.searchsorted(x,starts+L)-np.searchsorted(x,starts)
    return float(counts.var())
gue=lambda L:(np.log(2*np.pi*L)+np.euler_gamma+1-np.pi**2/8)/np.pi**2
Ls=[0.5,1,2,4,8]
zv={L:numvar(unf,L) for L in Ls}
for L in Ls: check(abs(zv[L]-gue(L))<abs(zv[L]-L),f'zeros closer to GUE than Poisson at L={L}')
check(zv[8]<1.0,'rigid: at L = 8 the count varies by less than one zero')
rng=np.random.default_rng(1843); pois=np.cumsum(rng.exponential(1.0,2000))
pv={L:numvar(pois,L) for L in Ls}
check(abs(pv[8]-8)<abs(pv[8]-gue(8)),'KNOWN-BAD: Poisson shows Sigma^2 ~ L')
def spacing_var(z):
    u=z/(2*np.pi)*np.log(z/(2*np.pi*np.e)); s=np.diff(u); s=s/s.mean(); return float(s.var())
v_lo,v_hi=spacing_var(g[:1000]),spacing_var(g[1000:])
print({'assertions':n_,'zeros':2000,
 'numvar_zeros':{L:round(zv[L],4) for L in Ls},'numvar_gue_formula':{L:round(float(gue(L)),4) for L in Ls},
 'numvar_poisson_sample':{L:round(pv[L],3) for L in Ls},
 'spacing_var_1_1000':round(v_lo,4),'spacing_var_1001_2000':round(v_hi,4),'gue_wigner':0.178})

# ---- appended v0+11 (2026-12-18), the code above is left as it ran ----
# CORRECTION: `gue` above is NOT the GUE curve. (ln(2 pi L) + gamma + 1 - pi^2/8)/pi^2 carries the GOE constant
# -pi^2/8; the GUE large-L form is (ln(2 pi L) + gamma + 1)/pi^2, exactly 1/8 higher at every L. The checks here
# only compare "closer to GUE than Poisson", which the wrong curve still satisfies, so this lamp stayed green.
# See riemann/numvar_exact.py (lamp riemann-numvar-exact) and graveyard/85.
