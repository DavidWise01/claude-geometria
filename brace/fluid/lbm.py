# A 3D lattice fluid on a 3-torus, from first principles: D3Q19 lattice Boltzmann, BGK collision.
# Each site holds 19 numbers f_i, one per lattice velocity e_i (rest, 6 faces, 12 edges). One step:
#   collide: f_i <- f_i - (f_i - feq_i)/tau,  feq_i = w_i rho (1 + 3 e_i.u + 9/2 (e_i.u)^2 - 3/2 u.u)
#   stream:  f_i(x + e_i) <- f_i(x)            (periodic: the 3-torus)
# rho = sum f_i, rho u = sum e_i f_i. The weights make the lattice moments isotropic up to 4th order, which is what
# makes the averages obey the Navier-Stokes equations with kinematic viscosity nu = (tau - 1/2)/3 (lattice units).
import numpy as np
E=np.array([[0,0,0]]+[[s if a==k else 0 for a in range(3)] for k in range(3) for s in (1,-1)]+
           [[s1 if a==i else (s2 if a==j else 0) for a in range(3)] for i in range(3) for j in range(i+1,3) for s1 in (1,-1) for s2 in (1,-1)],dtype=np.int64)
W=np.array([1/3]+[1/18]*6+[1/36]*12)
def feq(rho,u):
    eu=np.einsum('qa,a...->q...',E.astype(float),u); uu=(u*u).sum(0)
    return W[:,None,None,None]*rho[None]*(1+3*eu+4.5*eu*eu-1.5*uu[None])
def moments(f):
    rho=f.sum(0); u=np.einsum('qa,q...->a...',E.astype(float),f)/rho; return rho,u
def step(f,tau):
    rho,u=moments(f); f=f-(f-feq(rho,u))/tau
    for q in range(19): f[q]=np.roll(f[q],tuple(E[q]),(0,1,2))
    return f
def init(u,rho=None):
    if rho is None: rho=np.ones(u.shape[1:])
    return feq(rho,u)
def vorticity(u):
    """central differences on the torus"""
    d=lambda a,ax:(np.roll(a,-1,ax)-np.roll(a,1,ax))/2
    return np.stack([d(u[2],1)-d(u[1],2), d(u[0],2)-d(u[2],0), d(u[1],0)-d(u[0],1)])
def velocity_from_vorticity(w):
    """u = curl psi with -lap psi = w, solved exactly in Fourier space on the torus (zero mean flow)"""
    N=w.shape[1]; k=np.fft.fftfreq(N)*2*np.pi
    K=np.stack(np.meshgrid(k,k,k,indexing='ij')); k2=(K*K).sum(0); k2[0,0,0]=1
    if __import__('os').environ.get('NYQ0') and N%2==0:   # v0+68 option (default off): the FIRST derivative at the Nyquist
        kd=k.copy(); kd[N//2]=0.0; K=np.stack(np.meshgrid(kd,kd,kd,indexing='ij'))   # wavenumber is zeroed; the Laplacian keeps it
    wh=np.fft.fftn(w,axes=(1,2,3)); psih=wh/k2; psih[:,0,0,0]=0
    uh=np.stack([1j*(K[1]*psih[2]-K[2]*psih[1]),1j*(K[2]*psih[0]-K[0]*psih[2]),1j*(K[0]*psih[1]-K[1]*psih[0])])
    return np.real(np.fft.ifftn(uh,axes=(1,2,3)))
def ring_vorticity(N,R,a,Gamma,z0,cx=None,cy=None):
    """a ring of circulation Gamma, radius R, Gaussian core a, in the plane z=z0, axis along z"""
    cx=N/2 if cx is None else cx; cy=N/2 if cy is None else cy
    x,y,z=np.meshgrid(np.arange(N),np.arange(N),np.arange(N),indexing='ij'); dx,dy=x-cx,y-cy; dz=(z-z0+N/2)%N-N/2
    rr=np.sqrt(dx*dx+dy*dy)+1e-12; s2=(rr-R)**2+dz*dz; mag=Gamma/(np.pi*a*a)*np.exp(-s2/(a*a))
    return np.stack([-mag*dy/rr, mag*dx/rr, 0*mag])
