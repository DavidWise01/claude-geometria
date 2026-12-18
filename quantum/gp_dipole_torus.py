# A superfluid that moves: Gross-Pitaevskii on the 2-torus (numpy, split-step Fourier).
#   i psi_t = -1/2 Laplacian psi + g (|psi|^2 - 1) psi      (healing length 1, g = 1)
# Box 32 x 32, periodic, 128 x 128 grid. A +1/-1 vortex pair 8 apart along x.
# Checks: particle number conserved; energy conserved; exactly one +1 and one -1
# vortex for the whole run, total winding 0; the pair TRAVELS (perpendicular to
# its separation) instead of orbiting, at roughly constant separation.
# Colour channels exported for the page: 360-step phase hue + the 3 non-zero
# entries (xx, yy, xy) of the 6-entry momentum-flux tensor (the other 3 need T^3).
# KNOWN-BAD: a forward-Euler step must break particle-number conservation.
import numpy as np
N=128; Lb=32.0; dx=Lb/N; g=1.0; dt=0.01; steps=3000
x=np.arange(N)*dx; X,Y=np.meshgrid(x,x,indexing='ij')
k=2*np.pi*np.fft.fftfreq(N,d=dx); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
def vortex(xc,yc,s):
    ph=np.zeros_like(X); amp=np.ones_like(X)
    for i in range(-3,4):
        for j in range(-3,4):
            dx_=X-xc-i*Lb; dy_=Y-yc-j*Lb; ph+=s*np.arctan2(dy_,dx_)
            if i==0 and j==0:
                r2=dx_**2+dy_**2; amp*=np.sqrt(r2/(r2+2.0))
    return amp,ph
a1,p1=vortex(12.0,16.0,+1); a2,p2=vortex(20.0,16.0,-1)
psi=a1*a2*np.exp(1j*(p1+p2))
def winding(psi):
    th=np.angle(psi); d=lambda q:(q+np.pi)%(2*np.pi)-np.pi
    dxp=d(np.roll(th,-1,0)-th); dyp=d(np.roll(th,-1,1)-th)
    return np.rint((dxp+np.roll(dyp,-1,0)-np.roll(dxp,-1,1)-dyp)/(2*np.pi)).astype(int)
def cores(psi):
    W=winding(psi); P=np.argwhere(W==1); M=np.argwhere(W==-1)
    return W,P,M
def energy(psi):
    ph=np.fft.fft2(psi); kin=0.5*np.sum(K2*np.abs(ph)**2)/N**2
    return float((kin+0.5*g*np.sum((np.abs(psi)**2-1)**2))*dx*dx)
def number(psi): return float(np.sum(np.abs(psi)**2)*dx*dx)
half=np.exp(-0.5j*K2*dt/2)
def step(psi):
    psi=np.fft.ifft2(half*np.fft.fft2(psi))
    psi=psi*np.exp(-1j*g*(np.abs(psi)**2-1)*dt)
    return np.fft.ifft2(half*np.fft.fft2(psi))
W0,P0,M0=cores(psi)
check(len(P0)==1 and len(M0)==1 and W0.sum()==0,'start: one +1, one -1, total 0')
N0=number(psi); E0=energy(psi); c0=(P0[0]+M0[0])*dx/2
track=[]
for s in range(1,steps+1):
    psi=step(psi)
    if s%300==0:
        W,P,M=cores(psi)
        check(W.sum()==0,'total winding 0')
        check(len(P)==1 and len(M)==1,'still exactly one +1 and one -1')
        track.append(((P[0]+M[0])*dx/2,np.linalg.norm((P[0]-M[0])*dx)))
N1=number(psi); E1=energy(psi)
check(abs(N1-N0)/N0<1e-10,'particle number conserved')
check(abs(E1-E0)/E0<1e-3,'energy conserved')
c1,sep1=track[-1]; d=c1-c0
check(abs(d[1])>2.0 and abs(d[1])>3*abs(d[0]),'pair travels perpendicular to its separation (not an orbit)')
check(all(6.0<sp<10.0 for _,sp in track),'separation stays near 8')
# KNOWN-BAD: forward Euler (non-unitary) on the same start
psi_b=a1*a2*np.exp(1j*(p1+p2)); Nb0=number(psi_b)
for s in range(300):
    lap=np.fft.ifft2(-K2*np.fft.fft2(psi_b))
    psi_b=psi_b+dt*(-1j)*(-0.5*lap+g*(np.abs(psi_b)**2-1)*psi_b)
nb=number(psi_b); check((not np.isfinite(nb)) or abs(nb-Nb0)/Nb0>1e-6,'KNOWN-BAD: forward Euler leaks particle number (or blows up)')
# export a small frame for the page: phase hue index 0..359 and flux-tensor entries
rho=np.abs(psi)**2; ph=np.angle(psi)
hue=np.floor((ph%(2*np.pi))/(2*np.pi)*360).astype(int)%360
gx=np.fft.ifft2(1j*KX*np.fft.fft2(psi)); gy=np.fft.ifft2(1j*KY*np.fft.fft2(psi))
Txx=float(np.mean(np.real(np.conj(gx)*gx))); Tyy=float(np.mean(np.real(np.conj(gy)*gy))); Txy=float(np.mean(np.real(np.conj(gx)*gy)))
nh=len(np.unique(hue)); check(hue.min()>=0 and hue.max()<=359 and nh>=300,'phase hues stay in 0..359 and span most of the wheel')
np.savez_compressed('/tmp/gp_frame.npz',hue=hue[::4,::4].astype(np.int16),rho=rho[::4,::4].astype(np.float32))
print({'assertions':n_,'grid':N,'steps':steps,'dN_rel':f'{abs(N1-N0)/N0:.1e}','dE_rel':f'{abs(E1-E0)/E0:.1e}',
       'pair_drift_x':round(float(d[0]),2),'pair_drift_y':round(float(d[1]),2),'final_separation':round(float(sep1),2),
       'flux_tensor_xx_yy_xy':[round(Txx,4),round(Tyy,4),round(Txy,4)],'zz_xz_yz':'0 on T^2','distinct_hues':int(nh)})
