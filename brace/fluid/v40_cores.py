# H086 aside [nobody asked]: what core size do the lattice rings actually have? 'shape' is the swirl-weighted spread over
# the half-peak region. For a round Gaussian core exp(-s^2/a^2) cut at half peak, that spread is
# sigma = a * sqrt((1 - e^-L (1+L)) / (2 (1 - e^-L))), L = ln 2  ->  sigma = 0.3917 a  (checked: t = 0 at 160^3 gives
# 1.95 for a = 5). So a_r = sigma_r / 0.3917, a_z = sigma_z / 0.3917. Then drive the thin model with the measured
# radii AND measured core sizes (three choices of one 'a' from an oval core: radial, axial, geometric mean). AMBER: the
# choice of a single a for an oval core is mine.
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import ring_model as m, evidence
L2=math.log(2); K=math.sqrt((1-math.exp(-L2)*(1+L2))/(2*(1-math.exp(-L2))))
def series(n,Lg,tc):
    d=evidence.load(n); t=np.array(d['t'])/Lg**2; Rc=np.array(d['Rc'])/Lg; sh=d['shape']
    keep=[i for i,s in enumerate(sh) if s and s[0][0] is not None and s[1][0] is not None]
    t=t[keep]; Rc=Rc[keep]; S=np.array([[sh[i][0][0],sh[i][0][1],sh[i][1][0],sh[i][1][1]] for i in keep])/Lg/K
    j=int(np.argmin(abs(t-tc/2)))
    if Rc[j,0]<Rc[j,1]: Rc=Rc[:,::-1]; S=S[:,[2,3,0,1]]
    return t,Rc,S   # S: front a_r, front a_z, rear a_r, rear a_z
def drive(t,Rc,S,gap,mode,nu=0.005,a0=2.0):
    f=lambda col,s:float(np.interp(s,t,col))
    def aof(s,ring):
        ar,az=(f(S[:,0],s),f(S[:,1],s)) if ring==0 else (f(S[:,2],s),f(S[:,3],s))
        return {'radial':ar,'axial':az,'geo':math.sqrt(ar*az),'model':math.sqrt(a0**2+4*nu*s)}[mode]
    def rhs(s,y):
        Z1,Z2=y; R1,R2=f(Rc[:,0],s),f(Rc[:,1],s); a1,a2=aof(s,0),aof(s,1); am=0.5*(a1+a2)
        k=lambda R,a:m.G/(4*math.pi*R)*(math.log(8*R/a)-0.558); bf=-(m.G*math.pi*(R1**2+R2**2))/m.L**3
        return np.array([k(R1,a1)+m.vel_from(R1,Z1,R2,Z2,am)[1]+bf,k(R2,a2)+m.vel_from(R2,Z2,R1,Z1,am)[1]+bf])
    y=np.array([0.0,-gap]); s=0.0; dt=0.5
    while s<t[-1]:
        k1=rhs(s,y);k2=rhs(s+dt/2,y+dt/2*k1);k3=rhs(s+dt/2,y+dt/2*k2);k4=rhs(s+dt,y+dt*k3); yn=y+dt/6*(k1+2*k2+2*k3+k4)
        if (y[1]-y[0])<0<=(yn[1]-yn[0]): return round(s+dt*(-(y[1]-y[0]))/((yn[1]-yn[0])-(y[1]-y[0])),2)
        y=yn; s+=dt
    return None
m.SMOOTH=0.0
V=json.load(open(os.path.join(EV,'h082-v39.json'))); out={'K':round(K,4),'cases':{}}
for g,n,Lg,tc,nu in (('14','h082-basin-160-gap-35',2.5,V['c160']['14']['interp'],0.005),('16','h082-basin-160-gap-40',2.5,V['c160']['16']['interp'],0.005),('re300-12','h084-re300-96-gap-18',1.5,V['re300']['interp'],1/300)):
    t,Rc,S=series(n,Lg,tc); gap=float(g.split('-')[-1]); c={'meas':tc}
    for mode in ('model','radial','geo','axial'):
        x=drive(t,Rc,S,gap,mode,nu); c[mode]=x; c[mode+'_err']=None if x is None else round(x/tc-1,4)
    i=int(np.argmin(abs(t-tc))); c['at_cross']={'front_ar':round(S[i,0],2),'front_az':round(S[i,1],2),'rear_ar':round(S[i,2],2),'rear_az':round(S[i,3],2),'model_a':round(math.sqrt(4+4*nu*tc),2)}
    out['cases'][g]=c; print(g,c,flush=True)
json.dump(out,open(os.path.join(EV,'h086-cores.json'),'w'))
