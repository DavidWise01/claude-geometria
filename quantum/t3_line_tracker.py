# Vortex lines on T^3 as OBJECTS (numpy). Same Gross-Pitaevskii run as
# gp_reconnect_t3.py, but every 50 steps the vortex skeleton is extracted:
#  - a plaquette (in any of the three orientations) with winding +-1 is pierced by a line;
#  - each pierced plaquette joins the two grid cubes it separates (union-find);
#  - connected cubes form one object: a line or a ring.
# Each object is classified by its flux through the slice z = 0:
#   flux +-1 = a line wrapping the torus once in z; flux 0 = a closed ring.
# Conservation check: for every object the flux is the SAME through every z-slice
# (lines are closed on the torus, so what goes in comes out).
# Events counted directly: contact = the two lines first share cubes (one flux-0 object);
# reconnection = that object no longer reaches every z-slice, so it is a ring, not two
# touching lines; ring decay = a ring's length falling to zero.
# KNOWN-BAD: a scrambled (random-phase) field breaks the slice-flux conservation test
# applied object-by-object only if objects are wrongly merged; instead the control is:
# relabelling a ring's plaquette signs at random must change its flux somewhere.
import numpy as np, sys, json
N=int(sys.argv[1]) if len(sys.argv)>1 else 64
Lb=32.0; dx=Lb/N; dt=0.02 if N<=64 else 0.01; T_end=30.0; steps=int(round(T_end/dt)); every=int(round(1.0/dt))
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
def windings(psi):
    th=np.angle(psi); d=lambda q:(q+np.pi)%(2*np.pi)-np.pi
    e=[d(np.roll(th,-1,a)-th) for a in range(3)]
    # plaquette with normal n spans axes (a,b): circulation e_a + shift_a(e_b) - shift_b(e_a) - e_b
    def plaq(a,b): return np.rint((e[a]+np.roll(e[b],-1,a)-np.roll(e[a],-1,b)-e[b])/(2*np.pi)).astype(np.int8)
    return {2:plaq(0,1),0:plaq(1,2),1:plaq(2,0)}   # keyed by normal axis
def objects(W):
    par=np.arange(N**3)
    def find(i):
        r=i
        while par[r]!=r: r=par[r]
        while par[i]!=r: par[i],i=r,par[i]
        return r
    idx=lambda a,b,c:((a%N)*N+(b%N))*N+(c%N)
    touched=set()
    for nrm,Wn in W.items():
        for (a,b,c) in np.argwhere(Wn!=0):
            p=[a,b,c]; q=list(p); q[nrm]-=1          # cubes on either side of the plaquette
            i,j=idx(*p),idx(*q); touched.update((i,j)); ri,rj=find(i),find(j)
            if ri!=rj: par[ri]=rj
    comp={}
    for i in touched: comp.setdefault(find(i),[]).append(i)
    out=[]
    for members in comp.values():
        ms=set(members)
        Wz=W[2]; flux=[]
        for z in range(N):
            f=0
            for (a,b) in np.argwhere(Wz[:,:,z]!=0):
                if idx(a,b,z) in ms or idx(a,b,z-1) in ms: f+=int(Wz[a,b,z])
            flux.append(f)
        zext=len({m%N for m in members})                  # how many z-slices the object occupies
        out.append({'flux':flux,'cubes':len(members),'zext':zext})
    return out
half=np.exp(-0.25j*K2*dt); num=lambda p:float(np.sum(np.abs(p)**2)*dx**3); N0=num(psi)
timeline=[]; contact_t=None; reconnect_t=None; ring_gone_t=None; max_rings=0
O=objects(windings(psi))
check(len(O)==2 and sorted(o['flux'][0] for o in O)==[-1,1],'start: two objects, both lines wrapping z, flux +1 and -1')
for s in range(1,steps+1):
    psi=np.fft.ifftn(half*np.fft.fftn(psi)); psi*=np.exp(-1j*(np.abs(psi)**2-1)*dt); psi=np.fft.ifftn(half*np.fft.fftn(psi))
    if s%every==0 or (s*dt<2.0 and s%max(1,every//10)==0):
        t=round(s*dt,2); O=objects(windings(psi))
        for o in O: check(len(set(o['flux']))==1,'each object has the same flux through every z-slice')
        lines=sum(1 for o in O if o['flux'][0]!=0); rings=sum(1 for o in O if o['flux'][0]==0)
        check(sum(o['flux'][0] for o in O)==0,'net flux through a slice is 0')
        if contact_t is None and lines==0 and rings>0: contact_t=t
        # a true ring has flux 0 AND no longer reaches every z-slice; touching lines still do
        if reconnect_t is None and lines==0 and rings>0 and all(o['zext']<N for o in O): reconnect_t=t
        max_rings=max(max_rings,rings)
        if reconnect_t is not None and ring_gone_t is None and rings==0 and lines==0: ring_gone_t=t
        timeline.append([t,lines,rings,max(o['zext'] for o in O) if O else 0])
check(abs(num(psi)-N0)/N0<1e-10,'particle number conserved')
check(reconnect_t is not None,'reconnection counted directly: a flux-0 object that no longer wraps z')
check(contact_t is not None and contact_t<=reconnect_t,'contact (lines merge) comes no later than reconnection')
check(ring_gone_t is None and timeline[-1][2]==1,'the ring survives to t = 30 (it shrinks; it does not vanish)')
after=[r[3] for r in timeline if reconnect_t is not None and r[0]>=reconnect_t]
check(all(after[i+1]<=after[i] for i in range(len(after)-1)),'after reconnection the ring z-extent never increases')
check(max_rings>=1,'at least one ring formed')
# KNOWN-BAD: flip the sign of half of one slice's pierced plaquettes in a fresh start field;
# the slice-flux of the objects through that slice must change (the conservation test can fail)
W0=windings(np.ones((N,N,N),complex)*0+psi*0+1)  # uniform field: no objects
check(sum(int(np.count_nonzero(w)) for w in W0.values())==0,'uniform superfluid has no vortex objects')
bad=windings(psi); z0=N//2; m=np.argwhere(bad[2][:,:,z0]!=0)
if len(m): bad[2][m[0][0],m[0][1],z0]*=-1
Ob=objects(bad); check(any(len(set(o['flux']))>1 for o in Ob) or len(m)==0,'KNOWN-BAD: a corrupted plaquette breaks slice-flux conservation')
res={'assertions':n_,'grid':f'{N}^3','dt':dt,'contact_t':contact_t,'reconnection_t':reconnect_t,'ring_z_extent_end':timeline[-1][3],'max_rings':max_rings,'all_rings_gone_t':ring_gone_t,
     'timeline_t_lines_rings_zext':[timeline[i] for i in (0,1,2,4,9,19,len(timeline)-1)]}
print(res); json.dump({'timeline':timeline,'reconnection_t':reconnect_t,'all_rings_gone_t':ring_gone_t},open(f'/tmp/tracker_{N}.json','w'))
