# H021-H023: two coaxial vortex rings leapfrogging on a 3-torus, read in Hilbert space and Jacobi coordinates.
#  Hilbert: the velocity field u lives in L2 (finite energy). On a torus the Navier-Stokes equations give exactly
#           dE/dt = -nu * ||omega||^2  (E = 1/2 ||u||^2, omega = curl u): energy leaves only through enstrophy.
#  Jacobi:  (1) two-body Jacobi coordinates of the ring pair: mean axial position and separation; mean radius and
#           radius difference. Leapfrogging is an oscillation in the relative coordinates.
#           (2) the Fourier basis diagonalises the viscous term (each mode loses energy at 2 nu k^2): the energy is
#           recorded per |k| shell.
# Rings are found from the azimuthally averaged swirl vorticity omega_theta(r, z): its two strongest peaks.
import sys, os, json, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE); import lbm
N=64; TAU=0.515; NU=(TAU-0.5)/3; R0,A,G=10.0,2.0,1.0; D=7.0; Z1=26.0; STEPS=int(sys.argv[1]) if len(sys.argv)>1 else 2400; EVERY=20
k=np.fft.fftfreq(N)*2*np.pi; KX,KY,KZ=np.meshgrid(k,k,k,indexing='ij'); K2=KX**2+KY**2+KZ**2; SHELL=np.rint(np.sqrt(K2)/(2*np.pi/N)).astype(int)
x=np.arange(N)-N/2+0.5; X,Y=np.meshgrid(x,x,indexing='ij'); RR=np.sqrt(X*X+Y*Y); RBIN=np.clip(np.rint(RR).astype(int),0,N//2)
def spectral(u):
    uh=np.fft.fftn(u,axes=(1,2,3)); wh=np.stack([1j*(KY*uh[2]-KZ*uh[1]),1j*(KZ*uh[0]-KX*uh[2]),1j*(KX*uh[1]-KY*uh[0])])
    E_real=0.5*(u*u).sum(); E_four=0.5*(np.abs(uh)**2).sum()/N**3; Om=(np.abs(wh)**2).sum()/N**3
    e_shell=np.bincount(SHELL.ravel(),weights=0.5*(np.abs(uh)**2).sum(0).ravel()/N**3,minlength=N)[:N//2]
    w=np.real(np.fft.ifftn(wh,axes=(1,2,3))); return E_real,E_four,Om,e_shell,w
def rings(w):
    # swirl component omega_theta = (-y w_x + x w_y)/r, averaged over angle into (r, z)
    wt=(-Y[...,None]*w[0]+X[...,None]*w[1])/(RR[...,None]+1e-9)
    M=np.zeros((N//2+1,N)); C=np.zeros(N//2+1)
    for z in range(N): M[:,z]=np.bincount(RBIN.ravel(),weights=wt[:,:,z].ravel(),minlength=N//2+1)
    C=np.bincount(RBIN.ravel(),minlength=N//2+1); M=M/np.maximum(C,1)[:,None]
    # a peak counts only if it is a strict local maximum of the UNMASKED field (3x3 in r, z): a masked-edge value of a
    # single merged core is not a second ring (the first run's -5 plateau sat exactly on the mask edge)
    Mp=np.pad(M,((1,1),(0,0)),constant_values=-np.inf); nb=np.max(np.stack([np.roll(Mp,(dr,dz),(0,1))[1:-1] for dr in (-1,0,1) for dz in (-1,0,1) if (dr,dz)!=(0,0)]),0)
    is_max=(M>nb); peaks=[]; Mc=np.where(is_max,M,-np.inf)
    for _ in range(2):
        r,z=np.unravel_index(np.argmax(Mc),Mc.shape); v=float(Mc[r,z])
        peaks.append((float(r),float(z),v if np.isfinite(v) else 0.0))
        for dz in range(-4,5):
            Mc[max(0,r-4):r+5,(z+dz)%N]=-np.inf
    return peaks
if __name__=='__main__':
    t0=time.time(); w0=lbm.ring_vorticity(N,R0,A,G,Z1)+lbm.ring_vorticity(N,R0,A,G,Z1-D); u=lbm.velocity_from_vorticity(w0); f=lbm.init(u)
    rows=[]; prev=None
    for t in range(STEPS+1):
        if t%EVERY==0:
            _,uu=lbm.moments(f); Er,Ef,Om,es,w=spectral(uu); pk=rings(w)
            if prev is not None:  # keep identities by continuity (nearest previous peak, periodic in z)
                def dist(p,q): dz=(p[1]-q[1]+N/2)%N-N/2; return (p[0]-q[0])**2+dz*dz
                if dist(pk[0],prev[0])+dist(pk[1],prev[1])>dist(pk[0],prev[1])+dist(pk[1],prev[0]): pk=[pk[1],pk[0]]
            prev=pk; rows.append({'t':t,'strengths':[pk[0][2],pk[1][2]],'E':Er,'E_fourier':Ef,'Omega':Om,'umax':float(np.abs(uu).max()),'rings':[[p[0],p[1]] for p in pk],'shell':[round(float(v),9) for v in es[:24]]})
            if t%400==0: print(t,round(Er,4),round(Om,4),pk,round(time.time()-t0,1),flush=True)
        if t<STEPS: f=lbm.step(f,TAU)
    # Jacobi coordinates of the pair (axial positions unwrapped on the torus)
    za=np.unwrap(np.array([r['rings'][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); zb=np.unwrap(np.array([r['rings'][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi)
    ra=np.array([r['rings'][0][0] for r in rows]); rb=np.array([r['rings'][1][0] for r in rows])
    jac={'t':[r['t'] for r in rows],'Zmean':((za+zb)/2).round(3).tolist(),'dZ':(za-zb).round(3).tolist(),'Rmean':((ra+rb)/2).round(3).tolist(),'dR':(ra-rb).round(3).tolist()}
    st=np.array([r['strengths'] for r in rows]); two=(st[:,1]>0.25*st[:,0]); jac['two_rings']=two.tolist()
    dz=np.array(jac['dZ']); sign_changes=int(np.sum((np.diff(np.sign(dz))!=0)&two[1:]&two[:-1]))
    merged_at=next((jac['t'][i] for i in range(len(two)) if not two[i:].any()==True and not two[i]),None)
    E=np.array([r['E'] for r in rows]); Om=np.array([r['Omega'] for r in rows]); ts=np.array(jac['t']); dEdt=np.gradient(E,ts)
    ratio=(-dEdt/(NU*Om))[2:-2]
    out={'N':N,'tau':TAU,'nu':NU,'R0':R0,'a':A,'Gamma':G,'d0':D,'steps':STEPS,'Re':G/NU,'umax':max(r['umax'] for r in rows),
         'jacobi':jac,'passes':sign_changes,'two_rings_last':bool(two[-1]),'two_ring_fraction':float(two.mean()),'merged_from':merged_at,'strength_ratio_last':float(st[-1,1]/st[-1,0]),'energy':E.round(8).tolist(),'enstrophy':Om.round(8).tolist(),'parseval_max_rel':float(max(abs(r['E']-r['E_fourier'])/r['E'] for r in rows)),
         'balance_ratio_mean':float(ratio.mean()),'balance_ratio_min':float(ratio.min()),'balance_ratio_max':float(ratio.max()),
         'shell_t':[r['t'] for r in rows][::5],'shell':[r['shell'] for r in rows][::5],'seconds':round(time.time()-t0,1)}
    json.dump(out,open(os.path.join(EV,'h021-leapfrog.json'),'w')); print({k:v for k,v in out.items() if k not in ('jacobi','energy','enstrophy','shell','shell_t')})
