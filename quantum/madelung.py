# Schrodinger -> fluid: the Madelung transform, checked symbolically (SymPy).
# Write psi = A e^{iS/hbar} with A = sqrt(rho) > 0 and S real. Then
#   i hbar psi_t = -(hbar^2/2m) psi_xx + V psi
# splits exactly into
#   imaginary part: rho_t + (rho v)_x = 0,           v = S_x / m   (continuity)
#   real part:      S_t + m v^2/2 + V + Q = 0,      Q = -(hbar^2/2m) A_xx / A   (Bohm)
# A fluid with no viscosity at all, plus one purely quantum pressure term Q.
# KNOWN-BAD: dropping Q must leave a nonzero remainder.
import sympy as sp
x,t=sp.symbols('x t',real=True); hbar,m=sp.symbols('hbar m',positive=True)
A=sp.Function('A',positive=True)(x,t); S=sp.Function('S',real=True)(x,t); V=sp.Function('V',real=True)(x)
psi=A*sp.exp(sp.I*S/hbar)
E=sp.expand(sp.simplify((sp.I*hbar*sp.diff(psi,t)+hbar**2/(2*m)*sp.diff(psi,x,2)-V*psi)/psi))
# SymPy cannot tell that derivatives of real functions are real, so each one is
# replaced by an explicitly real symbol before splitting real and imaginary parts.
a=sp.symbols('a',positive=True); At,Ax,Axx,St,Sx,Sxx,v0=sp.symbols('A_t A_x A_xx S_t S_x S_xx V0',real=True)
rep={sp.diff(A,x,2):Axx,sp.diff(S,x,2):Sxx,sp.diff(A,t):At,sp.diff(A,x):Ax,sp.diff(S,t):St,sp.diff(S,x):Sx,V:v0}
Er=sp.expand(E.subs(rep).subs(A,a))
re,im=sp.re(Er),sp.im(Er)
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
cont=2*a*At+(2*a*Ax*Sx+a**2*Sxx)/m            # (A^2)_t + (A^2 S_x/m)_x, expanded
Qs=-hbar**2/(2*m)*Axx/a
hj=St+Sx**2/(2*m)+v0+Qs
check(sp.simplify(im*2*a**2/hbar-cont)==0,'imaginary part = continuity equation')
check(sp.simplify(re+hj)==0,'real part = quantum Hamilton-Jacobi with Bohm Q')
check(sp.simplify(re+(hj-Qs))!=0,'KNOWN-BAD: without Q the real part does not close')
# with the functions themselves: x-derivative of Hamilton-Jacobi is the quantum Euler equation
rho=A**2; v=sp.diff(S,x)/m; Q=-hbar**2/(2*m)*sp.diff(A,x,2)/A
HJ=sp.diff(S,t)+m*v**2/2+V+Q
check(sp.simplify(sp.diff(HJ,x)/m-(sp.diff(v,t)+v*sp.diff(v,x)+sp.diff(V+Q,x)/m))==0,'gradient: quantum Euler, no viscosity term')
check(sp.limit(Qs,hbar,0)==0,'Q vanishes as hbar -> 0')
print({'assertions':n_,'continuity':'exact','euler':'exact, nu = 0','bohm_Q':'-(hbar^2/2m) A_xx/A','classical_limit':'Q -> 0'})
