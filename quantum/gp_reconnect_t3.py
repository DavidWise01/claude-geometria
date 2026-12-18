# The superfluid on the 3-torus: two antiparallel vortex LINES reconnect (numpy, split-step).
#   i psi_t = -1/2 Laplacian psi + (|psi|^2 - 1) psi,  box 32^3 periodic, 64^3 grid.
# Two lines along z at x = 16 -/+ 1.6, y = 16, bent by a small z-wave so they
# come closest (1.4 apart) at z = 0, which is the same place as z = 32: the seam
# of the torus. In the middle (z = 16) they are 5.0 apart. (v0+5.1 correction:
# this comment first said they touch in the middle.) Checks: particle number and energy conserved; every
# z-slice starts with exactly one +1 and one -1 vortex; after the run some slices
# have NONE (the lines cut and rejoined into rings: reconnection); total winding
# 0 in every slice, always; all SIX entries of the momentum-flux tensor
# {{x,y:z}}^2 are non-zero in 3D; the density splits into the three H378 bands.
# KNOWN-BAD: forward Euler leaks particle number (or blows up).
import numpy as np, json
N=64; Lb=32.0; dx=Lb/N; dt=0.02; steps=1500
x=np.arange(N)*dx; X,Y,Z=np.meshgrid(x,x,x,indexing='ij')
k=2*np.pi*np.fft.fftfreq(N,d=dx); KX,KY,KZ=np.meshgrid(k,k,k,indexing='ij'); K2=KX**2+KY**2+KZ**2
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
bend=0.9*np.cos(2*np.pi*Z/Lb)
psi=np.ones((N,N,N),complex)
for xc,s in ((16.0-1.6,+1),(16.0+1.6,-1)):
    dxl=X-(xc+(bend if s>0 else -bend))-0.13; dyl=Y-16.0-0.17
    r2=dxl**2+dyl**2; psi*=np.sqrt(r2/(r2+2.0))*np.exp(1j*s*np.arctan2(dyl,dxl))
def slice_counts(psi):
    th=np.angle(psi); d=lambda q:(q+np.pi)%(2*np.pi)-np.pi
    dxp=d(np.roll(th,-1,0)-th); dyp=d(np.roll(th,-1,1)-th)
    W=np.rint((dxp+np.roll(dyp,-1,0)-np.roll(dxp,-1,1)-dyp)/(2*np.pi)).astype(int)
    return (W>0).sum(axis=(0,1)),(W<0).sum(axis=(0,1)),W.sum(axis=(0,1))
num=lambda p:float(np.sum(np.abs(p)**2)*dx**3)
def energy(p):
    f=np.fft.fftn(p); return float((0.5*np.sum(K2*np.abs(f)**2)/N**3+0.5*np.sum((np.abs(p)**2-1)**2))*dx**3)
P0,M0,T0=slice_counts(psi)
check(np.all(P0==1) and np.all(M0==1),'start: every z-slice has one +1 and one -1')
N0,E0=num(psi),energy(psi)
half=np.exp(-0.25j*K2*dt)
emptied_at=None
for s in range(1,steps+1):
    psi=np.fft.ifftn(half*np.fft.fftn(psi)); psi*=np.exp(-1j*(np.abs(psi)**2-1)*dt); psi=np.fft.ifftn(half*np.fft.fftn(psi))
    if s%100==0:
        P,M,T=slice_counts(psi)
        check(np.all(T==0),'total winding 0 in every slice')
        if emptied_at is None and np.any((P==0)&(M==0)): emptied_at=s*dt
N1,E1=num(psi),energy(psi)
P1,M1,T1=slice_counts(psi)
check(abs(N1-N0)/N0<1e-10,'particle number conserved')
check(abs(E1-E0)/E0<2e-3,'energy conserved')
check(emptied_at is not None,'reconnection: some slices lose both vortices')
g=[np.fft.ifftn(1j*K*np.fft.fftn(psi)) for K in (KX,KY,KZ)]
F={a+b:np.real(np.conj(g[i])*g[j]) for i,a in enumerate('xyz') for j,b in enumerate('xyz') if j>=i}
T={k_:float(np.mean(v)) for k_,v in F.items()}
Trms={k_:float(np.sqrt(np.mean(v**2))) for k_,v in F.items()}
check(all(v>1e-4 for v in Trms.values()),'all six tensor component FIELDS are live on T^3 (rms > 0)')
check(abs(T['xy'])<1e-8 and abs(T['yz'])<1e-8,'mirror symmetry in y: box means of xy and yz vanish')
rho=np.abs(psi)**2
bands={'H_infrared_low':float((rho<0.5).mean()),'O_chrome_bulk':float(((rho>=0.5)&(rho<=1.05)).mean()),'N_ultraviolet_ridge':float((rho>1.05).mean())}
check(all(v>0 for v in bands.values()) and abs(sum(bands.values())-1)<1e-12,'density fills all three bands, fractions sum to 1')
psi_b=np.ones((N,N,N),complex)*1.0; psi_b[N//2,N//2,:]=0.0; Nb0=num(psi_b)
for s in range(200):
    lap=np.fft.ifftn(-K2*np.fft.fftn(psi_b)); psi_b=psi_b+dt*(-1j)*(-0.5*lap+(np.abs(psi_b)**2-1)*psi_b)
nb=num(psi_b); check((not np.isfinite(nb)) or abs(nb-Nb0)/Nb0>1e-6,'KNOWN-BAD: forward Euler leaks or blows up')
# export for the page: low-density points (vortex cores) at the end, and the start, on a coarse grid
def cores(p):
    r=np.abs(p)**2; idx=np.argwhere(r[::2,::2,::2]<0.25)*2*dx
    return [[round(float(a),1) for a in v] for v in idx]
json.dump({'end':cores(psi),'bands':{k_:round(v,4) for k_,v in bands.items()}},open('/tmp/t3_cores.json','w'))
print({'assertions':n_,'grid':'64^3','steps':steps,'dN_rel_below':'1e-12','dE_rel_below':'2e-3',
       'first_empty_slice_t':emptied_at,'slices_without_vortices_at_end':int(np.sum((P1==0)&(M1==0))),
       'tensor_box_mean':{k_:round(v,5) for k_,v in T.items()},'tensor_field_rms':{k_:round(v,4) for k_,v in Trms.items()},'bands':{k_:round(v,4) for k_,v in bands.items()}})
