# Quantized circulation on the torus (numpy + exact SI constants).
#  1. On a circle of length L, psi = e^{i 2 pi n x / L} is single-valued only for
#     integer n; then circulation = n h / m. Classical circulation fades as
#     e^{-2 nu t}; quantum circulation cannot fade, only jump by whole units.
#  2. On the closed 2-torus every smooth periodic phase field has total winding 0:
#     vortices come in +/- pairs. Checked on random fields on a 48 x 48 lattice.
#  3. h/m for helium-4 (mass a measured INPUT, AMBER).
# KNOWN-BAD: n = 1/2 is not single-valued; a lone vortex cannot close on T^2.
import numpy as np
rng=np.random.default_rng(1843)
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
L=1.0; xs=np.linspace(0,L,2001)
for n in (1,2,-3):
    psi=np.exp(2j*np.pi*n*xs/L); check(abs(psi[-1]-psi[0])<1e-12,'integer n single-valued')
    ph=np.unwrap(np.angle(psi)); check(abs((ph[-1]-ph[0])/(2*np.pi)-n)<1e-9,'phase winds exactly n times')
psi=np.exp(2j*np.pi*0.5*xs/L); check(abs(psi[-1]-psi[0])>1.9,'KNOWN-BAD: n = 1/2 is double-valued')
N=48
def winding_total(th):
    d=lambda a:(a+np.pi)%(2*np.pi)-np.pi
    dx=d(np.roll(th,-1,0)-th); dy=d(np.roll(th,-1,1)-th)
    w=dx+np.roll(dy,-1,0)-np.roll(dx,-1,1)-dy
    return np.rint(w/(2*np.pi)).astype(int)
nontrivial=0
for k in range(20):
    th=rng.uniform(-np.pi,np.pi,(N,N)); W=winding_total(th)
    check(W.sum()==0,'total winding on T^2 is 0'); nontrivial+=int(np.abs(W).sum()>0)
check(nontrivial==20,'random fields do contain vortices (the zero is a cancellation)')
X,Y=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
pair=np.arctan2(Y-20.5,X-14.5)-np.arctan2(Y-20.5,X-33.5)
Wp=winding_total(pair); check(Wp.max()==1 and Wp.min()==-1 and Wp.sum()==0,'a +1/-1 pair is allowed')
lone=np.arctan2(Y-24.5,X-24.5); Wl=winding_total(lone)
check(Wl.sum()==0 and np.abs(Wl).sum()>1,'KNOWN-BAD: a lone vortex is forced to grow a partner at the seam')
h=6.62607015e-34; u=1.66053906660e-27; m4=4.002602*u
kappa=h/m4
check(abs(kappa-9.97e-8)<0.01e-8,'h/m(He-4) ~ 9.97e-8 m^2/s')
print({'assertions':n_,'quantum_of_circulation_He4_m2_s':float(f'{kappa:.6e}'),'random_fields_with_vortices':nontrivial,'total_winding':0,'lone_vortex':'refused'})
