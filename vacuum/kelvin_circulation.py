# Kelvin's circulation theorem on the torus, exactly (SymPy).
# Taylor-Green on T^2: the cell [0,pi]x[0,pi] is bounded by streamlines, so its
# boundary is a material loop. Kelvin: with no viscosity the circulation around
# a material loop is constant. With viscosity it must decay, and here exactly
# as e^{-2 nu t}. The circulation also equals the vorticity inside (Stokes).
# KNOWN-BAD: claiming Kelvin conservation while nu > 0 must fail.
import sympy as sp
x,y,t,s=sp.symbols('x y t s',real=True); nu=sp.symbols('nu',nonnegative=True)
F=sp.exp(-2*nu*t); u=sp.sin(x)*sp.cos(y)*F; v=-sp.cos(x)*sp.sin(y)*F
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
# boundary is a streamline set: normal velocity zero on each side
check(sp.simplify(u.subs(x,0))==0 and sp.simplify(u.subs(x,sp.pi))==0,'no flow through x = 0, pi')
check(sp.simplify(v.subs(y,0))==0 and sp.simplify(v.subs(y,sp.pi))==0,'no flow through y = 0, pi')
P=sp.pi
Gam=(sp.integrate(u.subs(y,0),(x,0,P))+sp.integrate(v.subs(x,P),(y,0,P))
     -sp.integrate(u.subs(y,P),(x,0,P))-sp.integrate(v.subs(x,0),(y,0,P)))
Gam=sp.simplify(Gam)
w=sp.diff(v,x)-sp.diff(u,y)
Stokes=sp.simplify(sp.integrate(sp.integrate(w,(x,0,P)),(y,0,P)))
check(sp.simplify(Gam-Stokes)==0,'circulation = enclosed vorticity (Stokes)')
check(sp.simplify(Gam-8*F)==0,'circulation = +8 e^{-2 nu t} (vorticity 2 sin x sin y integrates to 8)')
check(sp.simplify(sp.diff(Gam,t).subs(nu,0))==0,'Kelvin: constant when nu = 0')
check(sp.simplify(sp.diff(Gam,t)+2*nu*Gam)==0,'decays at exactly 2 nu')
check(sp.simplify(sp.diff(Gam,t).subs(nu,sp.Rational(1,10)))!=0,'KNOWN-BAD: conservation claimed with nu > 0 fails')
print({'assertions':n_,'loop':'boundary of [0,pi]^2 on T^2','circulation':str(Gam),'kelvin_nu0':'constant','with_nu':'exp(-2*nu*t)'})
