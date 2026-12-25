# Per-sample analysis of a 3D velocity field on the torus: Hilbert-space energy, enstrophy, Fourier shells, the
# scale-by-scale nonlinear energy transfer T(k) and flux Pi(k), and the two strongest vortex rings (strict local maxima
# of the angle-averaged swirl vorticity, as in H021 after tombstone 105).
#   T(k) = -Re sum_{|k| in shell} conj(u_k) . FFT[N(u)]_k / N^3   (energy the nonlinear term moves INTO shell k), with
#   N(u) in skew-symmetric form, 1/2[(u.grad)u + div(u u)]: its discrete Fourier sum against u is exactly zero, so the
#   transfer conserves energy even for the weakly compressible lattice field (the advective form did not: 54%, N6).
#   Pi(k) = -sum_{k' <= k} T(k')   (energy flowing from scales larger than k to smaller ones: > 0 is a forward cascade)
import numpy as np
def detect(M,mode='basin',share=0.05):
    """Two ring peaks in the angle-averaged swirl map M[r,z] (z periodic). Candidates: cells above all 8 neighbours.
    mode='mask4' (to v0+34): the strongest, then the strongest outside +/-4 cells of it. Blind to two rings closer than 4
    cells, the crossing distance at 64^3 (H066); the 4 is in cells, so it hides a different share of a ring on every grid.
    mode='basin' (v0+35): every positive cell climbs to the neighbour with the most swirl until it reaches a peak (a
    watershed); each peak gets the swirl that drains to it. The second ring is the strongest other peak whose basin holds
    at least `share` (5%, my choice, AMBER) of the largest basin's swirl, so one noisy cell is not a ring. No length in it.
    (mode='dip', a straight-path valley test, was tried first and missed gap 10's second ring, which sits on a ridge.)"""
    # exact ties (a plateau of two equal cells) would leave no cell above all its neighbours: break them by a vanishing,
    # fixed ramp (1e-12 of the peak per cell), so the peak lands on one of the tied cells, the same one every time
    M=M+np.abs(M).max()*1e-12*np.arange(M.size).reshape(M.shape)/M.size
    N=M.shape[1]; Mp=np.pad(M,((1,1),(0,0)),constant_values=-np.inf); offs=[(dr,dz) for dr in (-1,0,1) for dz in (-1,0,1)]
    stack=np.stack([np.roll(Mp,(-dr,-dz),(0,1))[1:-1] for dr,dz in offs])     # value of neighbour (r+dr, z+dz)
    nb=np.max(np.stack([stack[k] for k,o in enumerate(offs) if o!=(0,0)]),0)
    Mc=np.where(M>nb,M,-np.inf); fin=lambda v:float(v) if np.isfinite(v) else 0.0
    r,z=np.unravel_index(np.argmax(Mc),Mc.shape); pk=[[float(r),float(z),fin(Mc[r,z])]]
    if mode=='mask4':
        for dz in range(-4,5): Mc[max(0,r-4):r+5,(z+dz)%N]=-np.inf
        r2,z2=np.unravel_index(np.argmax(Mc),Mc.shape); pk.append([float(r2),float(z2),fin(Mc[r2,z2])]); return pk
    R=M.shape[0]; best=np.argmax(stack,0); rr,zz=np.mgrid[0:R,0:N]
    tr=np.clip(rr+np.array([o[0] for o in offs])[best],0,R-1); tz=(zz+np.array([o[1] for o in offs])[best])%N
    ptr=(tr*N+tz).ravel()
    for _ in range(int(np.ceil(np.log2(R*N)))+2): ptr=ptr[ptr]                  # pointer jumping to each cell's peak
    mass=np.bincount(ptr,weights=np.clip(M,0,None).ravel(),minlength=R*N)
    peaks=[i for i in np.argsort(-M.ravel()) if np.isfinite(Mc.ravel()[i]) and i!=r*N+z]
    top=mass[r*N+z]
    for i in peaks:
        if mass[i]>=share*max(top,mass.max()): pk.append([float(i//N),float(i%N),fin(M.ravel()[i])]); return pk
    pk.append([pk[0][0],pk[0][1],0.0]); return pk     # no second basin: the second ring is absent (strength 0)

class Analyzer:
    def __init__(s,N,detector='basin',ax=None,ay=None,rings_only=False,auto=False,cic=False):   # v0+72: auto (re-centre each step on the rings' measured axis), cic (radius split between the two nearest bins)   # v0+71: ax/ay (default ANA_SHIFT) centre x and y apart; rings_only skips the spectral set-up
        s.detector=detector
        s.N=N
        if not rings_only:
          k=np.fft.fftfreq(N)*2*np.pi
          s.K=np.stack(np.meshgrid(k,k,k,indexing='ij')); K2=(s.K**2).sum(0)
          if __import__('os').environ.get('NYQ0') and N%2==0:   # v0+68 option (default off): derivatives taken with the Nyquist
            kd=k.copy(); kd[N//2]=0.0; s.K=np.stack(np.meshgrid(kd,kd,kd,indexing='ij'))   # wavenumber zeroed; shells keep it
          s.SH=np.rint(np.sqrt(K2)/(2*np.pi/N)).astype(int).ravel(); s.nsh=N//2
        a0=float(__import__('os').environ.get('ANA_SHIFT','0')); ax=a0 if ax is None else ax; ay=a0 if ay is None else ay; s.centre=(ax,ay)
        x=np.arange(N)-N/2+0.5-ax; y=np.arange(N)-N/2+0.5-ay   # v0+69: ANA_SHIFT moves the analyser's axis (default 0: at N/2-0.5, as always)
        s.X,s.Y=np.meshgrid(x,y,indexing='ij'); s.RR=np.sqrt(s.X**2+s.Y**2); s.RB=np.clip(np.rint(s.RR).astype(int),0,N//2).ravel()
        s.RC=np.bincount(s.RB,minlength=N//2+1)
        s.auto=auto; s.cic=cic; s.N=N; s.axis_log=[]
        if cic: s._bins()
    def _bins(s):   # v0+72: radius bins from s.X, s.Y: rounded (as always) or split linearly between floor(r) and floor(r)+1
        N=s.N; s.RR=np.sqrt(s.X**2+s.Y**2)
        if s.cic:
            r0=np.floor(s.RR); f=(s.RR-r0).ravel(); s.B0=np.clip(r0.astype(int),0,N//2).ravel(); s.B1=np.clip(r0.astype(int)+1,0,N//2).ravel(); s.W0=1-f; s.W1=f
            s.RC=np.bincount(s.B0,weights=s.W0,minlength=N//2+1)+np.bincount(s.B1,weights=s.W1,minlength=N//2+1)
        else:
            s.RB=np.clip(np.rint(s.RR).astype(int),0,N//2).ravel(); s.RC=np.bincount(s.RB,minlength=N//2+1)
    def recentre(s,w):   # v0+72: the rings' axis in x and y, from the vorticity-magnitude centroid (both rings share it); sub-cell
        N=s.N; m=np.sqrt((w*w).sum(0)).sum(2); i=np.arange(N); W=m.sum()
        cx=(m.sum(1)*i).sum()/W; cy=(m.sum(0)*i).sum()/W; s.axis_log.append((float(cx),float(cy)))
        s.X,s.Y=np.meshgrid(i-cx,i-cy,indexing='ij'); s._bins()
    def __call__(s,u,want_rings=True,w=None):   # v0+71: given w (the vorticity another analyser computed), only the ring part runs
        N=s.N
        if w is None:
          uh=np.fft.fftn(u,axes=(1,2,3)); K=s.K
          grad=[[np.real(np.fft.ifftn(1j*K[j]*uh[i])) for j in range(3)] for i in range(3)]
          adv=np.stack([sum(u[j]*grad[i][j] for j in range(3)) for i in range(3)])
          div=np.stack([sum(np.real(np.fft.ifftn(1j*K[j]*np.fft.fftn(u[j]*u[i]))) for j in range(3)) for i in range(3)])
          nh=np.fft.fftn(0.5*(adv+div),axes=(1,2,3))
          Tfull=np.bincount(s.SH,weights=(-np.real(np.conj(uh)*nh).sum(0)).ravel()/N**3)  # every shell, corners included
          T=Tfull[:s.nsh]
          e=np.bincount(s.SH,weights=(0.5*np.abs(uh)**2).sum(0).ravel()/N**3,minlength=N)[:s.nsh]
          w=np.stack([grad[2][1]-grad[1][2],grad[0][2]-grad[2][0],grad[1][0]-grad[0][1]])
          s.last_w=w   # v0+71: kept for analysers at other centres (rings_run ANA_MULTI)
          out={'closure':float(abs(Tfull.sum())/max(np.abs(Tfull).sum(),1e-30)),'E':float(0.5*(u*u).sum()),'Omega':float((w*w).sum()),'shell':e,'T':T,'Pi':-np.cumsum(T),'umax':float(np.abs(u).max())}
        else: out={}
        if want_rings:
            if s.auto: s.recentre(w)
            wt=(-s.Y[...,None]*w[0]+s.X[...,None]*w[1])/(s.RR[...,None]+1e-9); M=np.zeros((N//2+1,N))
            for z in range(N):
                if s.cic: wz=wt[:,:,z].ravel(); M[:,z]=np.bincount(s.B0,weights=wz*s.W0,minlength=N//2+1)+np.bincount(s.B1,weights=wz*s.W1,minlength=N//2+1)
                else: M[:,z]=np.bincount(s.RB,weights=wt[:,:,z].ravel(),minlength=N//2+1)
            M/=np.maximum(s.RC,1)[:,None]; Mp=np.pad(M,((1,1),(0,0)),constant_values=-np.inf)
            nb=np.max(np.stack([np.roll(Mp,(dr,dz),(0,1))[1:-1] for dr in (-1,0,1) for dz in (-1,0,1) if (dr,dz)!=(0,0)]),0)
            pk=detect(M,s.detector)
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
            # v0+66: the same spread with NO cut: every positive cell nearer the peak, weighted by its swirl squared
            # (the w2 weights of v0+29). The half-peak cut admits or drops whole cells as the peak changes; this does not.
            sw=[]
            for i,p in enumerate(pk):
                sel=(d2[i]<=d2[1-i])&(M>0)&np.isfinite(M); w=np.where(sel,M,0.0)**2; W=w.sum()
                if W>0 and p[2]>0:
                    mr=(w*rr).sum()/W; mz=(w*dz[i]).sum()/W
                    sw.append([float(np.sqrt((w*(rr-mr)**2).sum()/W)),float(np.sqrt((w*(dz[i]-mz)**2).sum()/W))])
                else: sw.append([None,None])
            out['shape_w2']=sw
            out['M']=M
        return out
