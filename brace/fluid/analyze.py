# Per-sample analysis of a 3D velocity field on the torus: Hilbert-space energy, enstrophy, Fourier shells, the
# scale-by-scale nonlinear energy transfer T(k) and flux Pi(k), and the two strongest vortex rings (strict local maxima
# of the angle-averaged swirl vorticity, as in H021 after tombstone 105).
#   T(k) = -Re sum_{|k| in shell} conj(u_k) . FFT[N(u)]_k / N^3   (energy the nonlinear term moves INTO shell k), with
#   N(u) in skew-symmetric form, 1/2[(u.grad)u + div(u u)]: its discrete Fourier sum against u is exactly zero, so the
#   transfer conserves energy even for the weakly compressible lattice field (the advective form did not: 54%, N6).
#   Pi(k) = -sum_{k' <= k} T(k')   (energy flowing from scales larger than k to smaller ones: > 0 is a forward cascade)
import numpy as np
class Analyzer:
    def __init__(s,N):
        s.N=N; k=np.fft.fftfreq(N)*2*np.pi; s.K=np.stack(np.meshgrid(k,k,k,indexing='ij')); K2=(s.K**2).sum(0)
        s.SH=np.rint(np.sqrt(K2)/(2*np.pi/N)).astype(int).ravel(); s.nsh=N//2
        x=np.arange(N)-N/2+0.5; s.X,s.Y=np.meshgrid(x,x,indexing='ij'); s.RR=np.sqrt(s.X**2+s.Y**2); s.RB=np.clip(np.rint(s.RR).astype(int),0,N//2).ravel()
        s.RC=np.bincount(s.RB,minlength=N//2+1)
    def __call__(s,u,want_rings=True):
        N=s.N; uh=np.fft.fftn(u,axes=(1,2,3)); K=s.K
        grad=[[np.real(np.fft.ifftn(1j*K[j]*uh[i])) for j in range(3)] for i in range(3)]
        adv=np.stack([sum(u[j]*grad[i][j] for j in range(3)) for i in range(3)])
        div=np.stack([sum(np.real(np.fft.ifftn(1j*K[j]*np.fft.fftn(u[j]*u[i]))) for j in range(3)) for i in range(3)])
        nh=np.fft.fftn(0.5*(adv+div),axes=(1,2,3))
        Tfull=np.bincount(s.SH,weights=(-np.real(np.conj(uh)*nh).sum(0)).ravel()/N**3)  # every shell, corners included
        T=Tfull[:s.nsh]
        e=np.bincount(s.SH,weights=(0.5*np.abs(uh)**2).sum(0).ravel()/N**3,minlength=N)[:s.nsh]
        w=np.stack([grad[2][1]-grad[1][2],grad[0][2]-grad[2][0],grad[1][0]-grad[0][1]])
        out={'closure':float(abs(Tfull.sum())/max(np.abs(Tfull).sum(),1e-30)),'E':float(0.5*(u*u).sum()),'Omega':float((w*w).sum()),'shell':e,'T':T,'Pi':-np.cumsum(T),'umax':float(np.abs(u).max())}
        if want_rings:
            wt=(-s.Y[...,None]*w[0]+s.X[...,None]*w[1])/(s.RR[...,None]+1e-9); M=np.zeros((N//2+1,N))
            for z in range(N): M[:,z]=np.bincount(s.RB,weights=wt[:,:,z].ravel(),minlength=N//2+1)
            M/=np.maximum(s.RC,1)[:,None]; Mp=np.pad(M,((1,1),(0,0)),constant_values=-np.inf)
            nb=np.max(np.stack([np.roll(Mp,(dr,dz),(0,1))[1:-1] for dr in (-1,0,1) for dz in (-1,0,1) if (dr,dz)!=(0,0)]),0)
            Mc=np.where(M>nb,M,-np.inf); pk=[]
            for _ in range(2):
                r,z=np.unravel_index(np.argmax(Mc),Mc.shape); v=float(Mc[r,z]); pk.append([float(r),float(z),v if np.isfinite(v) else 0.0])
                for dz in range(-4,5): Mc[max(0,r-4):r+5,(z+dz)%N]=-np.inf
            out['rings']=pk
            # v0+27: sub-cell ring positions. For each peak, the swirl-weighted centroid of the cells nearer that peak
            # (periodic in z) whose swirl is at least half the peak's. Whole-cell peaks could not see the cutoff (109).
            rr=np.arange(N//2+1)[:,None]; zz=np.arange(N)[None,:]; dz=[((zz-p[1]+N/2)%N-N/2) for p in pk]
            d2=[(rr-p[0])**2+dz[i]**2 for i,p in enumerate(pk)]
            def cent(cut):
                rc=[]
                for i,p in enumerate(pk):
                    sel=(d2[i]<=d2[1-i])&(M>=cut*max(p[2],1e-30))&np.isfinite(M)
                    w=np.where(sel,M,0.0); W=w.sum()
                    rc.append([float((w*rr).sum()/W),float((p[1]+(w*dz[i]).sum()/W)%N)] if W>0 and p[2]>0 else [p[0],p[1]])
                return rc
            out['rings_c']=cent(0.5)
            out['rings_cuts']={'0.3':cent(0.3),'0.7':cent(0.7)}   # v0+28: is the half-peak cut a choice that matters?
            # v0+29: no cut at all. Each ring is weighted by its swirl SQUARED over every positive cell nearer its peak
            # (its whole half-plane share), so there is no threshold to choose.
            w2=[]
            for i,p in enumerate(pk):
                sel=(d2[i]<=d2[1-i])&(M>0)&np.isfinite(M); w=np.where(sel,M,0.0)**2; W=w.sum()
                w2.append([float((w*rr).sum()/W),float((p[1]+(w*dz[i]).sum()/W)%N)] if W>0 and p[2]>0 else [p[0],p[1]])
            out['rings_cuts']['w2']=w2
            # v0+30: what each ring carries. Circulation share: the positive swirl summed over the cells nearer each
            # peak (as H032 measured it), no threshold.
            out['circ']=[float(np.where((d2[i]<=d2[1-i])&(M>0)&np.isfinite(M),M,0.0).sum()) for i in range(2)]
            # v0+32: each ring's core shape. Swirl-weighted spread in r and in z over the cells nearer its peak with at
            # least half the peak's swirl (the H036 region): a round core has sigma_z / sigma_r near 1, a core pressed
            # flat against the other ring along the axis has it well below 1.
            sh=[]
            for i,p in enumerate(pk):
                sel=(d2[i]<=d2[1-i])&(M>=0.5*max(p[2],1e-30))&np.isfinite(M); w=np.where(sel,M,0.0); W=w.sum()
                if W>0 and p[2]>0:
                    mr=(w*rr).sum()/W; mz=(w*dz[i]).sum()/W
                    sh.append([float(np.sqrt((w*(rr-mr)**2).sum()/W)),float(np.sqrt((w*(dz[i]-mz)**2).sum()/W))])
                else: sh.append([None,None])
            out['shape']=sh
            out['M']=M
        return out
