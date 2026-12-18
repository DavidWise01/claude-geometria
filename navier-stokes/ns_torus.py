# Navier-Stokes on the flat torus, checked exactly (SymPy).
#   u_t + (u . grad) u = -grad p + nu * Laplacian u,   div u = 0,
# with every field 2*pi-periodic in each coordinate, i.e. living on T^2 or T^3.
# Two exact solutions are checked symbol by symbol, and one known-bad
# variant must FAIL. Nothing here says anything about blow-up: these are
# smooth global solutions, the easy side of the problem.
import sympy as sp
x,y,z,t=sp.symbols('x y z t',real=True); nu=sp.symbols('nu',positive=True)
A,B,C=sp.symbols('A B C',real=True)
n=0
def check(c,label):
    global n
    if not c: raise AssertionError(label)
    n+=1
def ns_residual(u,p,X):
    out=[]
    for i,ui in enumerate(u):
        adv=sum(u[j]*sp.diff(ui,X[j]) for j in range(len(X)))
        lap=sum(sp.diff(ui,X[j],2) for j in range(len(X)))
        out.append(sp.simplify(sp.diff(ui,t)+adv+sp.diff(p,X[i])-nu*lap))
    return out
def div(u,X): return sp.simplify(sum(sp.diff(u[i],X[i]) for i in range(len(X))))
def periodic(f,X): return all(sp.simplify(f.subs(v,v+2*sp.pi)-f)==0 for v in X)
# 1. Taylor-Green vortex on T^2
X2=(x,y); F=sp.exp(-2*nu*t)
tg=(sp.sin(x)*sp.cos(y)*F,-sp.cos(x)*sp.sin(y)*F); ptg=sp.Rational(1,4)*(sp.cos(2*x)+sp.cos(2*y))*F**2
check(div(tg,X2)==0,'TG div'); [check(r==0,'TG NS') for r in ns_residual(tg,ptg,X2)]
[check(periodic(f,X2),'TG periodic') for f in (*tg,ptg)]
E=sp.integrate(sp.integrate((tg[0]**2+tg[1]**2)/2,(x,0,2*sp.pi)),(y,0,2*sp.pi))
w=sp.diff(tg[1],x)-sp.diff(tg[0],y)
ens=sp.integrate(sp.integrate(w**2,(x,0,2*sp.pi)),(y,0,2*sp.pi))
check(sp.simplify(sp.diff(E,t)+nu*ens)==0,'TG energy balance dE/dt = -nu*enstrophy')
check(sp.simplify(E-sp.pi**2*sp.exp(-4*nu*t))==0,'TG energy = pi^2 e^{-4 nu t}')
# 2. Arnold-Beltrami-Childress flow on T^3, all amplitudes A,B,C symbolic
X3=(x,y,z); G=sp.exp(-nu*t)
abc=(( A*sp.sin(z)+C*sp.cos(y))*G,(B*sp.sin(x)+A*sp.cos(z))*G,(C*sp.sin(y)+B*sp.cos(x))*G)
pabc=-sum(c**2 for c in abc)/2
curl=(sp.diff(abc[2],y)-sp.diff(abc[1],z),sp.diff(abc[0],z)-sp.diff(abc[2],x),sp.diff(abc[1],x)-sp.diff(abc[0],y))
[check(sp.simplify(curl[i]-abc[i])==0,'ABC Beltrami curl u = u') for i in range(3)]
check(div(abc,X3)==0,'ABC div'); [check(r==0,'ABC NS') for r in ns_residual(abc,pabc,X3)]
[check(periodic(f,X3),'ABC periodic') for f in abc]
# 3. KNOWN-BAD: ABC with the wrong decay rate e^{-2 nu t} must leave a residual
bad=tuple(c.subs(t,2*t) for c in abc); pbad=-sum(c**2 for c in bad)/2
res=ns_residual(bad,pbad,X3)
check(any(r!=0 for r in res),'known-bad ABC e^{-2 nu t} must fail')
print({'assertions':n,'taylor_green':'exact on T^2','abc':'exact on T^3, A,B,C symbolic','energy':'pi^2*exp(-4*nu*t)','known_bad':'refused'})
