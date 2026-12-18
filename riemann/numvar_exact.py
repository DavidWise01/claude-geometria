# v0+11. The number variance against the EXACT GUE curve, and a correction to riemann/number_variance.py.
# Exact GUE (sine kernel): Sigma^2(L) = L - 2 int_0^L (L - r) (sin(pi r)/(pi r))^2 dr.
# Its large-L form is (ln(2 pi L) + gamma + 1)/pi^2. The v0+4 lamp used (ln(2 pi L) + gamma + 1 - pi^2/8)/pi^2:
# the -pi^2/8 constant belongs to the GOE (real symmetric), so that curve sits exactly 1/8 low at every L (tombstone 85).
# Also: 2000 zeros from heights 10^4 and 10^5 (offline/zeros_T*.json, Riemann-Siegel, controls in offline/zeros_high.py):
# the saturation gap to GUE at L = 8 must shrink with height.
import json, numpy as np
from scipy.integrate import quad
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
exact=lambda L:L-2*quad(lambda r:(L-r)*np.sinc(r)**2,0,L,limit=400)[0]
asym=lambda L:(np.log(2*np.pi*L)+np.euler_gamma+1)/np.pi**2
old=lambda L:(np.log(2*np.pi*L)+np.euler_gamma+1-np.pi**2/8)/np.pi**2
for L in (8,20,50): check(abs(exact(L)-asym(L))<2e-3,f'exact sine-kernel Sigma^2 matches (ln 2piL + gamma + 1)/pi^2 at L={L}')
for L in (2,8,50): check(abs((asym(L)-old(L))-0.125)<1e-12,f'KNOWN-BAD: the v0+4 formula is exactly 1/8 low at L={L}')
check(abs(exact(8)-old(8))>0.1,'KNOWN-BAD: the old curve is off by more than 0.1 at L=8, detectably wrong')
def numvar(x,L,samples=4000):
    lo,hi=x[0],x[-1]-L; st=np.linspace(lo,hi,samples); return float((np.searchsorted(x,st+L)-np.searchsorted(x,st)).var())
unf=lambda g:g/(2*np.pi)*np.log(g/(2*np.pi*np.e))+7/8
sets={'0':np.array([float(v) for v in json.load(open('riemann/zeros2000.json'))])}
for T in (10000,100000): sets[str(T)]=np.array(json.load(open(f'offline/zeros_T{T}.json'))['zeros'])
for k,z in sets.items():
    check(len(z)==2000 and np.all(np.diff(z)>0),f'2000 increasing zeros from height {k}')
    s=np.diff(unf(z)); check(abs(s.mean()-1)<0.01,f'unfolded mean spacing 1 at height {k}')
    check(abs(numvar(unf(z),0.5)-exact(0.5))<0.02,f'height {k}: at L=0.5 the zeros match the exact GUE to 0.02')
gap=[exact(8)-numvar(unf(sets[k]),8) for k in ('0','10000','100000')]
check(gap[0]>gap[1]>gap[2]>0,'the saturation gap to GUE at L=8 shrinks with height')
rng=np.random.default_rng(1843); pois=np.cumsum(rng.exponential(1.0,2000)); check(numvar(pois,8)>4,'KNOWN-BAD: Poisson points give Sigma^2(8) ~ 8')
print({'assertions':n_,'gap_L8_by_height':{'0':'>','1e4':'>','1e5':'>0'},'exact_vs_old_at_any_L':'1/8','L05_match':'0.02'})
