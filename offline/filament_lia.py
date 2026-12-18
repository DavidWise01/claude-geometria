# Offline, not CI. The ring as a bare vortex FILAMENT under the local induction approximation (LIA):
#   dX/dt = beta * (X_s x X_ss)   (s = arclength),  beta = (Gamma / 4 pi) ln(R / a_core),  Gamma = 2 pi here.
# LIA time scales exactly as 1/beta, so one run at beta = 1 gives every period; matching the
# Gross-Pitaevskii period backs out the core size a_core, which can be compared with the
# healing length xi = 1/sqrt(2) of the GP run. Start: the measured planar ellipse at reconnection,
# a = 12.82 (long), b = 2.39 (short), in the x-z plane.
import numpy as np, json
N=512; a0,b0=12.82,2.39; th=2*np.pi*np.arange(N)/N
X=np.c_[b0*np.cos(th),np.zeros(N),a0*np.sin(th)]
k=np.fft.fftfreq(N,1/N)*1j
def d(f,n=1): return np.real(np.fft.ifft((k**n)[:,None]*np.fft.fft(f,axis=0),axis=0))
def rhs(X):
    Xp,Xpp=d(X),d(X,2); sp=np.linalg.norm(Xp,axis=1)[:,None]
    return np.cross(Xp,Xpp)/sp**3                      # X_s x X_ss with s = arclength (beta = 1)
def shape(X):
    Q=X-X.mean(0); lam,V=np.linalg.eigh(Q.T@Q/N); h=Q@V[:,0]
    ds=np.linalg.norm(np.roll(X,-1,0)-X,axis=1); s=np.r_[0,np.cumsum(ds)[:-1]]/ds.sum()
    return np.sqrt(2*lam[2]),np.sqrt(2*lam[1]),abs(np.sum(h*ds*np.exp(-4j*np.pi*s)))/ds.sum()*2,ds.sum()
import sys
dt=2e-4; T=float(sys.argv[1]) if len(sys.argv)>1 else 60.0; out=[]; L0=shape(X)[3]
for n in range(int(T/dt)+1):
    if n%int(0.25/dt)==0:
        a,b,h2,Lc=shape(X); out.append([round(n*dt,3),a,b,h2,Lc])
    k1=rhs(X); k2=rhs(X+dt/2*k1); k3=rhs(X+dt/2*k2); k4=rhs(X+dt*k3); X=X+dt/6*(k1+2*k2+2*k3+k4)
    if n%2000==0:                                          # gentle spectral filter against aliasing
        F=np.fft.fft(X,axis=0); F[np.abs(np.fft.fftfreq(N,1/N))>N//3]=0; X=np.real(np.fft.ifft(F,axis=0))
O=np.array(out); t,a,b,h2,Lc=O.T
meet=t[np.where((a-b)<1.0)[0]]
pk=[t[i] for i in range(1,len(t)-1) if h2[i]>h2[i-1] and h2[i]>=h2[i+1] and h2[i]>0.5*h2.max()]
print('length drift (LIA conserves length):',round(abs(Lc[-1]-L0)/L0,5))
print('axes meet (a-b<1) first at t =',meet[:1],' h2 peaks at t =',[round(p,2) for p in pk[:4]],' h2 max',round(h2.max(),2))
if len(pk)>=2:
    P1=float(np.mean(np.diff(pk))); print('LIA period at beta=1:',round(P1,2))
    beta_star=P1/47.5; R=L0/(2*np.pi); a_core=R*np.exp(-2*beta_star)
    print('beta needed to match GP period 47.5:',round(beta_star,3),' ring radius R = length/2pi =',round(R,2),' implied core a =',round(a_core,3),' vs healing length 0.707')
json.dump({'t':t.tolist(),'a':a.tolist(),'b':b.tolist(),'h2':h2.tolist()},open(f'/tmp/lia_{int(T)}.json','w'))
