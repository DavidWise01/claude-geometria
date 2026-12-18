# Offline. The ring as a vortex filament under the FULL Biot-Savart law (every piece feels every other piece),
# not the local approximation: v(x) = Gamma/4pi sum_j T_j x (x - M_j) / (|x - M_j|^2 + delta^2)^(3/2),
# segments T_j, midpoints M_j, Gamma = 2*pi (the GP circulation), periodic box 32 with its 6 face neighbours.
# No time rescaling: GP time directly. The one choice is the core cutoff delta (Rosenhead-Moore); scanned.
# FILTER (v0+11): unfiltered, the line stretched ~4x by t = 20 (impulse drift 9%, then 240% by t = 120): a short-wave
# numerical instability. A Fourier filter keeping modes <= KEEP removes it but is itself dissipative, so results are
# reported at two KEEP values and stamped AMBER. Periodic images changed nothing measurable to t = 20; free space here.
# Usage: python3 filament_bs.py delta T_end KEEP [N] [dt]
import numpy as np, sys, json, time
delta=float(sys.argv[1]); T=float(sys.argv[2]); KEEP=int(sys.argv[3]) if len(sys.argv)>3 else 24; N=int(sys.argv[4]) if len(sys.argv)>4 else 192; dt=float(sys.argv[5]) if len(sys.argv)>5 else 0.02
GAM=2*np.pi; BOX=32.0
IMG=np.array([[0,0,0],[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)*BOX
def vel(X,images=True):
    Xn=np.roll(X,-1,0); Tj=Xn-X; M=(X+Xn)/2; v=np.zeros_like(X)
    for s in (IMG if images else IMG[:1]):
        D=X[:,None,:]-(M[None,:,:]+s); r2=(D**2).sum(-1)+delta**2
        v+=np.einsum('ijk,ij->ik',np.cross(Tj[None,:,:],D),r2**-1.5)
    return GAM/(4*np.pi)*v
def reparam(X):
    seg=np.linalg.norm(np.roll(X,-1,0)-X,axis=1); s=np.r_[0,np.cumsum(seg)]; Lc=s[-1]; Xc=np.vstack([X,X[:1]])
    u=np.linspace(0,Lc,len(X),endpoint=False); return np.c_[[np.interp(u,s,Xc[:,k]) for k in range(3)]].T
def rk4(X,dt,images=True):
    k1=vel(X,images);k2=vel(X+dt/2*k1,images);k3=vel(X+dt/2*k2,images);k4=vel(X+dt*k3,images);return X+dt/6*(k1+2*k2+2*k3+k4)
def shape(X):
    Q=X-X.mean(0); lam,V=np.linalg.eigh(Q.T@Q/len(X)); h=Q@V[:,0]
    ds=np.linalg.norm(np.roll(X,-1,0)-X,axis=1); s=np.r_[0,np.cumsum(ds)[:-1]]/ds.sum()
    return float(np.sqrt(2*lam[2])),float(np.sqrt(2*lam[1])),float(abs(np.sum(h*ds*np.exp(-4j*np.pi*s)))/ds.sum()*2)
def filt(X,keep):
    F=np.fft.fft(X-X.mean(0),axis=0); k=np.abs(np.fft.fftfreq(len(X),1/len(X))); F[k>keep]=0; return np.real(np.fft.ifft(F,axis=0))+X.mean(0)
def length(X): return float(np.linalg.norm(np.roll(X,-1,0)-X,axis=1).sum())
def impulse(X):
    Xn=np.roll(X,-1,0); return 0.5*np.cross((X+Xn)/2,Xn-X).sum(0)   # (1/2) closed integral X x dX: conserved by Biot-Savart
if __name__=='__main__':
    START=sys.argv[6] if len(sys.argv)>6 else 'ellipse'
    th=2*np.pi*np.arange(N)/N; X=np.c_[2.39*np.cos(th)+16,np.zeros(N)+16,12.82*np.sin(th)+16]
    if START=='gp': X=np.array(json.load(open('offline/gp_ring_t0.7.json'))['X'])+16; T=T-0.7   # start from the GP core itself, at t = 0.7
    res_start=START
    P0=impulse(X); L0=length(X); out=[]; t0=time.time(); steps=int(round(T/dt))
    for n in range(steps+1):
        if n%int(round(0.5/dt))==0: a,b,h2=shape(X); out.append([round(n*dt+(0.7 if res_start=='gp' else 0),2),a,b,h2])
        X=rk4(X,dt,False)
        if n%10==0: X=filt(reparam(X),KEEP)
    P1=impulse(X); t=np.array([r[0] for r in out]); h2=np.array([r[3] for r in out]); a=np.array([r[1] for r in out]); b=np.array([r[2] for r in out])
    pk=[t[i] for i in range(1,len(t)-1) if h2[i]>h2[i-1] and h2[i]>=h2[i+1] and h2[i]>0.5*h2.max()]
    res={'start':res_start,'delta':delta,'keep':KEEP,'length_end_over_start':round(length(X)/L0,3),'N':N,'dt':dt,'T':T,'impulse_drift_rel':float(np.linalg.norm(P1-P0)/np.linalg.norm(P0)),'h2_max':round(float(h2.max()),3),'h2_peaks_t':[round(float(p),2) for p in pk],
         'period':round(float(np.mean(np.diff(pk))),2) if len(pk)>1 else None,'axes_meet_t':[float(x) for x in t[np.where(a-b<1.0)[0]][:1]],'seconds':round(time.time()-t0,1)}
    print(res); json.dump({'res':res,'rows':out},open(f'offline/filament_bs_{res_start}_d{delta}_k{KEEP}.json','w'))
