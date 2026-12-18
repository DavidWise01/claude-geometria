# v0+7. The ring's SHAPE over time, where Kelvin waves would live.
# Same Gross-Pitaevskii start as t3_line_tracker.py (two wrapping lines, flux +1/-1),
# fast path: FFTs on 2 cores (scipy.fft), consecutive half kinetic steps merged (Strang,
# algebraically the same scheme), the nonlinear phase in C (offline/gp_nl.c).
# Usage: python3 t3_ring_shape.py [N] [T_end].  CI runs N=64, T_end=30 (the v0+6 window).
# Per sample, for the ring (one flux-0 object): its pierced-plaquette centres, unwrapped
# off the torus, give
#   a, b  = PCA semi-axes in the ring's plane  (sqrt(2*eigenvalue), labelled, not a fit)
#   h_rms = out-of-plane wobble (distance from the best plane)
#   h_m   = |Fourier mode m| of the out-of-plane displacement along the ring, m = 1..6
# Kelvin waves are out-of-plane wobbles that travel round the ring. To count, a wobble must
# be larger than the grid spacing dx, and must reverse direction at least twice.
import numpy as np, scipy.fft as sf, sys, json, ctypes, os, subprocess
here=os.path.dirname(os.path.abspath(__file__)); so='/tmp/gp_nl_portable.so'
if not os.path.exists(so):
    subprocess.check_call(['gcc','-O2','-ffp-contract=off','-shared','-fPIC','-o',so,os.path.join(here,'..','offline','gp_nl.c'),'-lm'])
lib=ctypes.CDLL(so); lib.gp_nl.argtypes=[ctypes.c_void_p,ctypes.c_long,ctypes.c_double]
N=int(sys.argv[1]) if len(sys.argv)>1 else 64; T_end=float(sys.argv[2]) if len(sys.argv)>2 else 30.0
Lb=32.0; dx=Lb/N; dt=0.02 if N<=64 else 0.01; steps=int(round(T_end/dt)); every=int(round(1.0/dt))
x=np.arange(N)*dx; X,Y,Z=np.meshgrid(x,x,x,indexing='ij')
k=2*np.pi*np.fft.fftfreq(N,d=dx); KX,KY,KZ=np.meshgrid(k,k,k,indexing='ij'); K2=KX**2+KY**2+KZ**2
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
bend=0.9*np.cos(2*np.pi*Z/Lb); psi=np.ones((N,N,N),complex)
for xc,s in ((16.0-1.6,+1),(16.0+1.6,-1)):
    dxl=X-(xc+(bend if s>0 else -bend))-0.13; dyl=Y-16.0-0.17
    r2=dxl**2+dyl**2; psi*=np.sqrt(r2/(r2+2.0))*np.exp(1j*s*np.arctan2(dyl,dxl))
del X,Y,Z,bend
def windings(psi):
    th=np.angle(psi); d=lambda q:(q+np.pi)%(2*np.pi)-np.pi
    e=[d(np.roll(th,-1,a)-th) for a in range(3)]
    def plaq(a,b): return np.rint((e[a]+np.roll(e[b],-1,a)-np.roll(e[a],-1,b)-e[b])/(2*np.pi)).astype(np.int8)
    return {2:plaq(0,1),0:plaq(1,2),1:plaq(2,0)}
SPAN={2:(0,1),0:(1,2),1:(2,0)}
def objects(W):
    par={}
    def find(i):
        par.setdefault(i,i); r=i
        while par[r]!=r: r=par[r]
        while par[i]!=r: par[i],i=r,par[i]
        return r
    idx=lambda a,b,c:((a%N)*N+(b%N))*N+(c%N)
    pts=[]
    for nrm,Wn in W.items():
        for (a,b,c) in np.argwhere(Wn!=0):
            p=[a,b,c]; q=list(p); q[nrm]-=1; i,j=idx(*p),idx(*q)
            ri,rj=find(i),find(j)
            if ri!=rj: par[ri]=rj
            cen=np.array(p,float); u,v=SPAN[nrm]; cen[u]+=0.5; cen[v]+=0.5
            pts.append((i,cen*dx,nrm,int(Wn[a,b,c]),(a,b,c)))
    comp={}
    for (i,cen,nrm,w,abc) in pts: comp.setdefault(find(i),[]).append((cen,nrm,w,abc,i))
    out=[]
    for mem in comp.values():
        flux=[0]*N
        for (cen,nrm,w,(a,b,c),i) in mem:
            if nrm==2: flux[c]+=w
        cubes={m[4] for m in mem}; zext=len({c%N for c in cubes})
        out.append({'flux':flux,'zext':zext,'pts':np.array([m[0] for m in mem])})
    return out
def unwrap(P):
    P=P.copy()
    for ax in range(3):                       # cut each axis at its widest empty gap on the circle
        v=np.sort(np.unique(np.round(P[:,ax]/dx*2)/2*dx)); g=np.diff(np.r_[v,v[0]+Lb]); j=int(np.argmax(g))
        cut=v[(j+1)%len(v)]; P[:,ax]=(P[:,ax]-cut)%Lb
    return P
def shape(P):
    P=unwrap(P); c=P.mean(0); Q=P-c; lam,V=np.linalg.eigh(Q.T@Q/len(Q))
    nrm=V[:,0]; u,v=V[:,2],V[:,1]; h=Q@nrm; pu,pv=Q@u,Q@v
    o=np.argsort(np.arctan2(pv,pu)); pu,pv,h=pu[o],pv[o],h[o]
    ds=np.hypot(np.diff(np.r_[pu,pu[0]]),np.diff(np.r_[pv,pv[0]])); s=np.r_[0,np.cumsum(ds)[:-1]]/ds.sum()
    hm=[abs(np.sum(h*ds*np.exp(-2j*np.pi*m*s)))/ds.sum()*2 for m in range(1,7)]
    return {'a':float(np.sqrt(2*lam[2])),'b':float(np.sqrt(2*lam[1])),'h_rms':float(np.sqrt(np.mean(h**2))),'h_m':[float(q) for q in hm],'n_pts':len(P),'normal':[float(q) for q in np.abs(nrm)]}
half=np.exp(-0.25j*K2*dt); full=half*half; num=lambda p:float(np.sum(np.abs(p)**2)*dx**3); N0=num(psi)
def kin(p,f): return sf.ifftn(f*sf.fftn(p,workers=2),workers=2)
def nl(p):
    p=np.ascontiguousarray(p); lib.gp_nl(p.ctypes.data,p.size,dt); return p
O=objects(windings(psi)); check(len(O)==2 and sorted(o['flux'][0] for o in O)==[-1,1],'start: two wrapping lines, flux +1 and -1')
tl=[]; reconnect_t=None; nxt=half                     # Strang: H N H H N H = H N F N F ... N H
for s in range(1,steps+1):
    psi=nl(kin(psi,nxt)); nxt=full
    t=round(s*dt,2)
    if s%(every//2)==0 or (t<2.0 and s%max(1,every//10)==0) or s==steps:
        psi=kin(psi,half); nxt=half                   # finish this step's half kinetic, sample
        O=objects(windings(psi)); lines=sum(1 for o in O if o['flux'][0]!=0); rings=[o for o in O if o['flux'][0]==0]
        for o in O: check(len(set(o['flux']))==1,'each object has the same flux through every z-slice')
        if reconnect_t is None and lines==0 and rings and all(o['zext']<N for o in O): reconnect_t=t
        row={'t':t,'lines':lines,'rings':len(rings),'zext':max([o['zext'] for o in O] or [0])}
        if reconnect_t is not None and len(rings)==1: row.update(shape(rings[0]['pts']))
        tl.append(row)
if nxt is full: psi=kin(psi,half)
check(abs(num(psi)-N0)/N0<1e-10,'particle number conserved on the fast path')
check(reconnect_t is not None,'reconnection counted directly')
R=[r for r in tl if 'a' in r]
check(len(R)>=10,'the ring was measured at 10+ times')
check(all(r['normal'][1]>0.9 for r in R),"the ring lies in the x-z plane (its normal is the y axis), as the start's geometry demands")
check(all(r['a']>=r['b'] for r in R),'PCA labels: a is the larger semi-axis (so an axis swap shows as a and b meeting, then a growing again)')
def turns(seq,tol):                                    # reversals with hysteresis: a swing must exceed tol
    ext=[]; lo=hi=seq[0]; way=0
    for i,q in enumerate(seq):
        if way>=0 and q<hi-tol: ext.append(i) if way==1 else None; way=-1; lo=q
        elif way<=0 and q>lo+tol: ext.append(i) if way==-1 else None; way=1; hi=q
        hi=max(hi,q) if way>=0 else hi; lo=min(lo,q) if way<=0 else lo
    return len(ext)
hmax=max(r['h_rms'] for r in R); b_turns=turns([r['b'] for r in R],dx/2); h2=[r['h_m'][1] for r in R]; h_turns=turns(h2,dx)
h2max=max(h2); kelvin=(h2max>dx) and h_turns>=2
if T_end>=120: check(kelvin,'LONG RUN: the mode-2 saddle exceeds dx AND reverses 2+ times (an oscillation, not a drift)')
if T_end<=30: check(not kelvin,'SHORT RUN (CI window): only half a cycle fits, so no oscillation may be claimed')
meet=[r['t'] for r in R if r['a']-r['b']<1.0]
# KNOWN-BAD: a ring with a planted out-of-plane wave of amplitude 3dx must be detected by the same probe
th=np.linspace(0,2*np.pi,200,endpoint=False); fake=np.c_[16+8*np.cos(th),16+3*dx*np.cos(4*th),16+5*np.sin(th)]
sf_=shape(fake); check(sf_['h_rms']>dx and int(np.argmax(sf_['h_m']))+1==4,'KNOWN-BAD: a planted m=4 wave of 3dx is seen, and seen as mode 4')
flat=shape(np.c_[16+8*np.cos(th),16+0*th,16+5*np.sin(th)]); check(flat['h_rms']<1e-9,'a flat ellipse has zero out-of-plane wobble')
check(turns([0,1,0,1,0],0.5)==3 and turns([0,0.2,0,0.2,0],0.5)==0 and turns(list(range(9)),0.5)==0,'reversal counter: 3 for a zigzag, 0 for a small wiggle, 0 for a ramp')
res={'assertions':n_,'grid':f'{N}^3','dx':dx,'T_end':T_end,'reconnection_t':reconnect_t,'ring_samples':len(R),
     'a_first_last':[round(R[0]['a'],1),round(R[-1]['a'],1)],'b_first_last':[round(R[0]['b'],1),round(R[-1]['b'],1)],
     'h_rms_max':round(hmax,1),'h_rms_max_over_dx':round(hmax/dx,1),'b_reversals':b_turns,'h2_max':round(h2max,1),'h2_reversals':h_turns,'axes_within_1_at_t':meet[:1]+meet[-1:],'kelvin_waves_resolved':kelvin,
     'zext_end':tl[-1]['zext'],'rings_end':tl[-1]['rings']}
print(res); json.dump({'timeline':tl,'res':res},open(f'/tmp/shape_{N}_{int(T_end)}.json','w'))
