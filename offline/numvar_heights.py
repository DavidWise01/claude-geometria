# Offline. Number variance Sigma^2(L) of 2000 Riemann zeros at three heights (from 0, from 10^4, from 10^5),
# against the EXACT GUE number variance from the sine kernel, Sigma^2(L) = L - 2 int_0^L (L - r) (sin(pi r)/(pi r))^2 dr,
# and against the large-L asymptotic form the CI lamp uses, which is poor below L ~ 2.
# Same windowing as riemann/number_variance.py. Completeness of each high list: halve the grid step, same count.
import json, numpy as np, sys
from scipy.integrate import quad
sys.argv=['x']; exec(open(__file__.replace('numvar_heights','zeros_high')).read().split("if __name__")[0])
def numvar(x,L,samples=4000):
    lo,hi=x[0],x[-1]-L; st=np.linspace(lo,hi,samples); return float((np.searchsorted(x,st+L)-np.searchsorted(x,st)).var())
unf=lambda g:g/(2*np.pi)*np.log(g/(2*np.pi*np.e))+7/8
gue_asym=lambda L:(np.log(2*np.pi*L)+np.euler_gamma+1-np.pi**2/8)/np.pi**2
def gue_exact(L):
    k=lambda r:(np.sinc(r))**2          # np.sinc(r) = sin(pi r)/(pi r)
    return L-2*quad(lambda r:(L-r)*k(r),0,L,limit=200)[0]
Ls=[0.5,1,2,4,8]; rows={}
low=np.array([float(v) for v in json.load(open('riemann/zeros2000.json'))]); rows['from 0']=[numvar(unf(low),L) for L in Ls]
for T in (10000,100000):
    z=np.array(json.load(open(f'offline/zeros_T{T}.json'))['zeros'])
    grid=np.arange(z[0]-0.3,z[-1]+0.1,0.025); Zg=Zrs(grid); sc=(grid[:-1]+grid[1:])/2; m=(Zg[:-1]*Zg[1:]<0)&(sc>=z[0]-0.03)&(sc<=z[-1]+0.03)
    assert int(m.sum())==len(z), f'completeness at half step failed at T={T}: {int(m.sum())} vs {len(z)}'
    rows[f'from 1e{len(str(T))-1}']=[numvar(unf(z),L) for L in Ls]
ex=[gue_exact(L) for L in Ls]; asy=[float(gue_asym(L)) for L in Ls]
print('L        '+'  '.join(f'{L:>6}' for L in Ls))
for k,v in rows.items(): print(f'{k:<9}'+'  '.join(f'{x:6.4f}' for x in v))
print('GUE exact'+'  '.join(f'{x:6.4f}' for x in ex)); print('GUE asym '+'  '.join(f'{x:6.4f}' for x in asy))
gap=[ex[-1]-rows[k][-1] for k in rows]; print('gap to exact GUE at L = 8:',[round(g,4) for g in gap],' shrinks with height:',all(gap[i+1]<gap[i] for i in range(len(gap)-1)))
json.dump({'L':Ls,'rows':{k:[round(x,4) for x in v] for k,v in rows.items()},'gue_exact':[round(x,4) for x in ex],'gue_asym':[round(x,4) for x in asy]},open('offline/numvar_heights.json','w'))
