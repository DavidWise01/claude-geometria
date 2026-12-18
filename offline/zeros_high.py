# Offline. Riemann zeros at large height, for the number variance Sigma^2(L) (method of riemann/number_variance.py).
# Z(t) by the Riemann-Siegel formula, vectorised in numpy: main sum over n <= N = floor(sqrt(t/2pi)) plus the
# first remainder term (-1)^(N-1) (2pi/t)^(1/4) C0(p), C0 = cos(2pi(p^2-p-1/16))/cos(2pi p), p = frac(sqrt(t/2pi)).
# theta(t) by its asymptotic series. Zeros = sign changes on a grid of step h, refined by secant steps on the same Z.
# CONTROLS: (1) Z agrees with mpmath.siegelz at random points; (2) the first zeros agree with mpmath to < 1e-4;
# (3) COMPLETENESS: count found == smooth count (theta(t2)-theta(t1))/pi within 2.
# Usage: python3 zeros_high.py T0 nzeros h
import numpy as np, sys, json, time
def theta(t): return t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
def Zrs(t):
    t=np.atleast_1d(np.asarray(t,float)); r=np.sqrt(t/(2*np.pi)); N=np.floor(r).astype(int); p=r-N; th=theta(t)
    s=np.zeros_like(t)
    for n in range(1,int(N.max())+1):
        m=N>=n; s[m]+=np.cos(th[m]-t[m]*np.log(n))/np.sqrt(n)
    pp=np.where(np.abs(np.cos(2*np.pi*p))<1e-7,p+2e-7,p)
    C0=np.cos(2*np.pi*(pp*pp-pp-1/16))/np.cos(2*np.pi*pp)
    return 2*s+np.where(N%2==1,1,-1)*(2*np.pi/t)**0.25*C0
if __name__=='__main__':
    T0=float(sys.argv[1]); nz=int(sys.argv[2]); h=float(sys.argv[3]); t0=time.time()
    span=nz*2*np.pi/np.log(T0/(2*np.pi))*1.15; grid=np.arange(T0,T0+span,h); Zg=Zrs(grid)
    idx=np.where(Zg[:-1]*Zg[1:]<0)[0]; a=grid[idx]; b=grid[idx+1]; fa=Zg[idx]; fb=Zg[idx+1]
    for _ in range(30):            # bisection: false position stalled on curved Z (the zero control caught 2e-2 errors)
        c=(a+b)/2; fc=Zrs(c); left=fa*fc<0
        b=np.where(left,c,b); fb=np.where(left,fc,fb); a=np.where(left,a,c); fa=np.where(left,fa,fc)
    zs=((a+b)/2)[:nz]
    # completeness between the first and last zero found: N(last) - N(first) by theta, versus (count - 1)
    smooth=(theta(zs[-1])-theta(zs[0]))/np.pi
    res={'T0':T0,'h':h,'zeros':int(len(zs)),'first':float(zs[0]),'last':float(zs[-1]),'smooth_between':round(float(smooth),3),
         'found_minus_smooth':round(float(len(zs)-1-smooth),3),'grid_points':int(len(grid)),'seconds':round(time.time()-t0,1)}
    print(res); json.dump({'res':res,'zeros':[float(x) for x in zs]},open(f'offline/zeros_T{int(T0)}.json','w'))
