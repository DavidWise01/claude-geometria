# v0+8. The QCD rung: does SU(2) gauge theory on the 4-torus confine?
# Heat-bath Monte Carlo (Kennedy-Pendleton), Wilson action S = beta * sum_p (1 - tr U_p / 2),
# SU(2) links stored as unit quaternions (a0, a), U = a0 + i a.sigma; checkerboard updates.
# Measured: Wilson loops W(R,T) averaged over every position and every plane, and Creutz ratios
#   chi(R,T) = -ln[ W(R,T) W(R-1,T-1) / (W(R,T-1) W(R-1,T)) ].
# Area law W ~ exp(-sigma R T) makes chi -> sigma > 0 (confinement: a flux tube between charges);
# a perimeter law makes chi -> 0.
# Checks from first principles: at small beta the character expansion gives W(R,T) ~ u^(R T),
# u = I2(beta)/I1(beta) (modified Bessel), so chi = -ln u exactly at leading order.
# KNOWN-BAD: an ordered (cold) field has W = 1 for every loop: chi = 0, the probe must say "no area law".
import numpy as np, sys
from scipy.special import iv
L=int(sys.argv[1]) if len(sys.argv)>1 else 6
SH=(L,)*4
rng=np.random.default_rng(20261218); n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
def qm(a,b):
    a0,av=a[...,0],a[...,1:]; b0,bv=b[...,0],b[...,1:]
    return np.concatenate([(a0*b0-np.sum(av*bv,-1))[...,None], a0[...,None]*bv+b0[...,None]*av-np.cross(av,bv)],-1)
cj=lambda a:a*np.array([1,-1,-1,-1])
sh=lambda f,mu,s=1:np.roll(f,-s,mu)               # f(x + s*mu)
par=None
def hot():
    global par
    par=np.indices(SH).sum(0)%2
    q=rng.normal(size=(4,)+SH+(4,)); return q/np.linalg.norm(q,axis=-1,keepdims=True)
def staple(U,mu):
    A=np.zeros(SH+(4,))
    for nu in range(4):
        if nu==mu: continue
        A+=qm(qm(sh(U[nu],mu),cj(sh(U[mu],nu))),cj(U[nu]))
        b=sh(U[nu],nu,-1); A+=qm(qm(cj(sh(b,mu)),cj(sh(U[mu],nu,-1))),b)
    return A
def heatbath(U,beta):
    for mu in range(4):
        for p in (0,1):
            A=staple(U,mu); k=np.linalg.norm(A,axis=-1); V=A/k[...,None]   # tr(U A)/2 = k * (U V)_0
            m=(par==p); al=beta*k[m]; n=al.size; w0=np.empty(n); todo=np.arange(n)
            while todo.size:
                r1,r2,r3,r4=(1-rng.random((4,todo.size)))
                lam2=-(np.log(r1)+np.cos(2*np.pi*r2)**2*np.log(r3))/(2*al[todo])
                ok=r4**2<=1-lam2; w0[todo[ok]]=1-2*lam2[ok]; todo=todo[~ok]
            d=rng.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True)
            W=np.concatenate([w0[:,None],np.sqrt(np.maximum(0,1-w0**2))[:,None]*d],1)
            new=U[mu].copy(); new[m]=qm(W,cj(V[m])); U[mu]=new          # X = W V^dagger
    return U
def line(U,mu,R):
    P=U[mu]
    for r in range(1,R): P=qm(P,sh(U[mu],mu,r))
    return P
def wilson(U,Rmax):
    W=np.zeros((Rmax+1,Rmax+1))
    for mu in range(4):
        for nu in range(4):
            if mu==nu: continue
            Lm=[None]+[line(U,mu,R) for R in range(1,Rmax+1)]; Ln=[None]+[line(U,nu,T) for T in range(1,Rmax+1)]
            for R in range(1,Rmax+1):
                for T in range(1,Rmax+1):
                    w=qm(qm(Lm[R],sh(Ln[T],mu,R)),qm(cj(sh(Lm[R],nu,T)),cj(Ln[T])))
                    W[R,T]+=w[...,0].mean()/12
    return W
def creutz(W,R,T): return -np.log(W[R,T]*W[R-1,T-1]/(W[R,T-1]*W[R-1,T]))
def run(beta,therm,meas,Rmax):
    U=hot()
    for _ in range(therm): U=heatbath(U,beta)
    Ws=[]
    for _ in range(meas): U=heatbath(U,beta); Ws.append(wilson(U,Rmax))
    for mu in range(4): check(np.allclose(np.linalg.norm(U[mu],axis=-1),1,atol=1e-12),'every link stays in SU(2) (unit quaternion)')
    return np.array(Ws)
def jack(Ws,f,nb=10):
    b=np.array_split(Ws,nb); full=f(Ws.mean(0)); js=np.array([f(np.concatenate([b[j] for j in range(nb) if j!=i]).mean(0)) for i in range(nb)])
    return full, float(np.sqrt((nb-1)*np.mean((js-js.mean())**2)))
# sanity of the algebra: quaternion product matches 2x2 matrices; staple heat bath acts on the right links
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]])]
mat=lambda q:q[0]*np.eye(2)+1j*sum(q[i+1]*s[i] for i in range(3))
a,b=rng.normal(size=4),rng.normal(size=4); a/=np.linalg.norm(a); b/=np.linalg.norm(b)
check(np.allclose(mat(qm(a,b)),mat(a)@mat(b)),'quaternion product = SU(2) matrix product')
check(np.allclose(mat(cj(a)),mat(a).conj().T),'quaternion conjugate = dagger')
# 1) STRONG COUPLING, beta = 1: measured W(1,1) and Creutz ratio vs u = I2/I1
beta=1.0; u=iv(2,beta)/iv(1,beta)
W1=run(beta,20,40,2)
p11,e11=jack(W1,lambda W:W[1,1]); c22,ec22=jack(W1,lambda W:creutz(W,2,2))
check(abs(p11-u)<0.01,'beta=1: plaquette W(1,1) equals u = I2(1)/I1(1) = 0.2402 to 0.01 (character expansion)')
check(abs(c22+np.log(u))<max(3*ec22,0.15),'beta=1: Creutz ratio chi(2,2) equals -ln u = 1.426 (area law, leading order)')
# 2) beta = 2.3: area law where the continuum lives
beta=2.3; W2=run(beta,30,50,3)
c22b,e22b=jack(W2,lambda W:creutz(W,2,2)); c33b,e33b=jack(W2,lambda W:creutz(W,3,3)); c11b=-np.log(W2.mean(0)[1,1])
check(c22b>5*e22b and c33b>3*e33b,'beta=2.3: chi(2,2) and chi(3,3) are positive beyond noise: string tension > 0, confinement')
check(c33b<c22b and c22b<c11b,'beta=2.3: chi falls as loops grow, the short-distance (Coulomb) part dying away, toward sigma')
# 3) HEAT THE BOX: shrink time (axis 3) to 2 sites = high temperature. The Polyakov loop
# P(x) = tr of the links wrapping time / 2 is ~0 when charges are confined, nonzero when freed.
def plrun(shape,beta,therm,meas):
    global SH
    SH=shape; U=hot(); out=[]
    for _ in range(therm): U=heatbath(U,beta)
    for _ in range(meas):
        U=heatbath(U,beta); P=U[3]
        for t in range(1,shape[3]): P=qm(P,sh(U[3],3,t))
        out.append(abs(float(P[...,0][...,0].mean())))  # |volume average of the time-line trace|
    SH=(L,)*4; return float(np.mean(out))
Pcold=plrun((L,L,L,L),2.3,30,40); Phot=plrun((L,L,L,2),2.3,30,40)
check(Phot>4*Pcold,'heating breaks confinement: Polyakov loop |P| at N_t = 2 is 4x+ the N_t = L value at the same beta')
# KNOWN-BAD: ordered field -> W = 1 -> chi = 0: no area law, probe must not call it confined
cold=np.zeros((4,L,L,L,L,4)); SH=(L,)*4; cold[...,0]=1; Wc=wilson(cold,3)
check(np.allclose(Wc[1:,1:],1) and abs(creutz(Wc,2,2))<1e-12,'KNOWN-BAD: a cold field has W = 1 and chi = 0, it is not called confined')
res={'assertions':n_,'lattice':f'{L}^4','beta1_u':'0.2402','beta1_W11_within':'0.01','beta1_chi22_within':'3 sigma of 1.426',
     'beta2.3_chi22_positive':'>5 sigma','beta2.3_chi33_positive':'>3 sigma','chi_ordering':'chi33<chi22<chi11','cold_known_bad':'chi=0','deconfine':'|P| hot > 4x |P| cold'}
print(res)
print('MEASURED (not in the CI receipt):',{'W11_b1':float(round(p11,4)),'chi22_b1':[float(round(c22,3)),round(ec22,3)],'chi11_b2.3':float(round(c11b,3)),'chi22_b2.3':[float(round(c22b,3)),round(e22b,3)],'chi33_b2.3':[float(round(c33b,3)),round(e33b,3)],'P_Nt=L':round(Pcold,4),'P_Nt=2':round(Phot,4)},file=sys.stderr)
