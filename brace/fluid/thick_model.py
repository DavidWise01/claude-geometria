# v0+40 · H085's next suspect: the cores are not thin. Each ring is a Gaussian core (vorticity ~ exp(-s^2/a^2), the
# lattice's own convention, a = sqrt(a0^2 + 4 nu t)) represented by an n x n Gauss-Hermite set of filaments. Every
# filament feels every other filament of both rings by the exact circular-filament Biot-Savart law (elliptic integrals);
# a filament's own self-term is left out. A ring moves with the impulse-weighted mean of its filaments' velocity:
#   U = sum w r^2 u_z / sum w r^2,   d(R_c^2)/dt = 2 sum w r u_r / sum w,   R_c^2 = sum w r^2 / sum w.
# Nothing is fitted. The thin-core limit of this construction is measured, not assumed (thin_limit below).
import sys, os, json, math
import numpy as np
from scipy.special import ellipk, ellipe
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import ring_model as m
EV=os.path.join(os.path.dirname(HERE),'evidence')
def filament_vel(r,z,b,z0,G):
    # velocity at (r,z) from circular filaments of radius b at z0, circulation G (broadcast arrays)
    dz=z-z0; A=(r+b)**2+dz**2; B=(r-b)**2+dz**2; k2=4*r*b/A; K=ellipk(k2); E=ellipe(k2); c=G/(2*np.pi*np.sqrt(A))
    uz=c*(K+(b*b-r*r-dz*dz)/B*E); ur=c*dz/r*(-K+(r*r+b*b+dz*dz)/B*E); return ur,uz
def quad(n):
    x,w=np.polynomial.hermite.hermgauss(n); X,Y=np.meshgrid(x,x); W=np.outer(w,w)/np.pi; return X.ravel(),Y.ravel(),W.ravel()
class Thick:
    def __init__(self,n=8,G=1.0,nu=0.005,box=True): self.X,self.Y,self.W=quad(n); self.G=G; self.nu=nu; self.box=box; self.n2=len(self.W)
    def pts(self,R,Z,a): return R+a*self.X, Z+a*self.Y
    def ring_vel(self,rings,a):
        P=[self.pts(R,Z,a) for R,Z in rings]; r=np.concatenate([p[0] for p in P]); z=np.concatenate([p[1] for p in P]); g=np.tile(self.G*self.W,len(rings))
        ur,uz=filament_vel(r[:,None],z[:,None],r[None,:],z[None,:],g[None,:]); np.fill_diagonal(ur,0); np.fill_diagonal(uz,0)
        ur=ur.sum(1); uz=uz.sum(1); out=[]
        for i in range(len(rings)):
            s=slice(i*self.n2,(i+1)*self.n2); w=self.W; rr=r[s]
            U=(w*rr**2*uz[s]).sum()/(w*rr**2).sum(); Rc=math.sqrt((w*rr**2).sum()/w.sum()); dRc=(w*rr*ur[s]).sum()/w.sum()/Rc
            out.append((dRc,U))
        return out
    def rhs(self,t,y,a0):
        a=math.sqrt(a0**2+4*self.nu*t); R1,Z1,R2,Z2=y; (dr1,u1),(dr2,u2)=self.ring_vel([(R1,Z1),(R2,Z2)],a)
        bf=-(self.G*math.pi*(R1**2+R2**2))/m.L**3 if self.box else 0.0
        return np.array([dr1,u1+bf,dr2,u2+bf])
    def cross_time(self,gap,a0=2.0,R0=10.0,dt=0.5,tmax=2500):
        y=np.array([R0,0.0,R0,-gap]); t=0.0
        while t<tmax:
            k1=self.rhs(t,y,a0);k2=self.rhs(t+dt/2,y+dt/2*k1,a0);k3=self.rhs(t+dt/2,y+dt/2*k2,a0);k4=self.rhs(t+dt,y+dt*k3,a0)
            yn=y+dt/6*(k1+2*k2+2*k3+k4)
            if (y[3]-y[1])<0<=(yn[3]-yn[1]): return t+dt*(-(y[3]-y[1]))/((yn[3]-yn[1])-(y[3]-y[1]))
            y=yn; t+=dt
        return None
def thin_limit(n,ratios=(0.01,0.03,0.1,0.3,0.5,0.7)):
    # single ring: the constant C in U = G/(4 pi R)(ln(8R/a) - C) that this construction implies, against a/R
    T=Thick(n=n); R=10.0; out={}
    for q in ratios:
        a=q*R; (_,U),=T.ring_vel([(R,0.0)],a); out[q]=round(math.log(8*R/a)-U*4*math.pi*R/T.G,4)
    return out
if __name__=='__main__':
    # checks first: the vectorised filament law equals ring_model's finite-difference one, and its sign
    ur,uz=filament_vel(np.array(7.3),np.array(1.7),10.0,0.0,1.0); m.SMOOTH=0.0; ur0,uz0=m.vel_from(7.3,1.7,10.0,0.0,2.0)
    print('filament law vs ring_model:',float(ur),ur0,float(uz),uz0); assert abs(ur-ur0)<1e-5 and abs(uz-uz0)<1e-5
    for n in (6,8,12,16): print('n',n,'C(a/R):',thin_limit(n))

# ---- v0+40 (second pass, same turn): the Gauss-Hermite set above leaves out each filament's own self-term, and its thin
# limit does not reach the thin-ring constant (C about 1.9 against 0.558 at a/R = 0.01, drifting with n): the dropped
# self-terms are not small. Self-speed is therefore measured on two staggered fine grids instead (sources at cell
# centres, targets shifted half a cell, so no target sits on a source; the log singularity is integrable).
# The ring's speed is the speed of its impulse centroid Z_I = sum w r^2 z / sum w r^2. Because omega/r is carried with
# the fluid, dZ_I/dt = sum w (r^2 u_z + 2 r (z - Z_I) u_r) / sum w r^2. A first version of this pass kept only the
# r^2 u_z part; its thin limit came out at C = 1.559, one whole unit off 0.558. The missing term is that unit.
def self_C(q,h_over_a=1/6,span=3.5,R=10.0,G=1.0):
    a=q*R; h=h_over_a*a; g=np.arange(-span*a,span*a+1e-9,h)
    Xs,Ys=np.meshgrid(g,g); ws=np.exp(-(Xs**2+Ys**2)/a**2)*h*h/(np.pi*a*a)
    rs=(R+Xs).ravel(); zs=Ys.ravel(); ws=ws.ravel(); keep=rs>0; rs,zs,ws=rs[keep],zs[keep],ws[keep]
    Xt,Yt=Xs+h/2,Ys+h/2; wt=np.exp(-(Xt**2+Yt**2)/a**2).ravel(); rt=(R+Xt).ravel(); zt=Yt.ravel(); kt=rt>0; rt,zt,wt=rt[kt],zt[kt],wt[kt]
    uz=np.zeros(len(rt)); ur=np.zeros(len(rt))
    for i in range(0,len(rt),400):
        v,u=filament_vel(rt[i:i+400,None],zt[i:i+400,None],rs[None,:],zs[None,:],G*ws[None,:]); uz[i:i+400]=u.sum(1); ur[i:i+400]=v.sum(1)
    Zt=(wt*rt**2*zt).sum()/(wt*rt**2).sum()
    U=(wt*(rt**2*uz+2*rt*(zt-Zt)*ur)).sum()/(wt*rt**2).sum(); return math.log(8*R/a)-U*4*math.pi*R/G

# ---- the two-ring thick model: self-speed from the C(a/R) table (staggered grid, h = a/6), mutual from 8x8 Gauss-Hermite
# cores (sources of one ring, targets of the other: never coincident), both rings' motion by the impulse centroid.
QS=[0.005,0.01,0.03,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0]
_CT=None
def C_table():
    global _CT
    if _CT is None: _CT=[self_C(q,1/6) for q in QS]
    return _CT
def C_of(q): return float(np.interp(q,QS,C_table()))
class ThickPair:
    def __init__(self,n=8,G=1.0,nu=0.005,box=True,thin_self=False,thin_mutual=False):
        self.X,self.Y,self.W=quad(n); self.G=G; self.nu=nu; self.box=box; self.thin_self=thin_self; self.thin_mutual=thin_mutual
    def mutual(self,Rt,Zt,Rs,Zs,a):
        # impulse-centroid velocity of target ring (Rt,Zt) induced by the whole source ring (Rs,Zs)
        if self.thin_mutual:
            m.SMOOTH=0.0; ur,uz=m.vel_from(Rt,Zt,Rs,Zs,a); return ur,uz
        rt=Rt+a*self.X; zt=Zt+a*self.Y; rs=Rs+a*self.X; zs=Zs+a*self.Y
        ur,uz=filament_vel(rt[:,None],zt[:,None],rs[None,:],zs[None,:],self.G*self.W[None,:]); ur=ur.sum(1); uz=uz.sum(1); w=self.W
        ZI=(w*rt**2*zt).sum()/(w*rt**2).sum(); den=(w*rt**2).sum()
        U=(w*(rt**2*uz+2*rt*(zt-ZI)*ur)).sum()/den; Rc=math.sqrt(den/w.sum()); dR=(w*rt*ur).sum()/w.sum()/Rc
        return dR,U
    def self_speed(self,R,a):
        C=0.558 if self.thin_self else C_of(a/R); return self.G/(4*math.pi*R)*(math.log(8*R/a)-C)
    def rhs(self,t,y,a0):
        a=math.sqrt(a0**2+4*self.nu*t); R1,Z1,R2,Z2=y
        d1,u1=self.mutual(R1,Z1,R2,Z2,a); d2,u2=self.mutual(R2,Z2,R1,Z1,a)
        bf=-(self.G*math.pi*(R1**2+R2**2))/m.L**3 if self.box else 0.0
        return np.array([d1,self.self_speed(R1,a)+u1+bf,d2,self.self_speed(R2,a)+u2+bf])
    def cross_time(self,gap,a0=2.0,R0=10.0,dt=0.5,tmax=2500):
        y=np.array([R0,0.0,R0,-gap]); t=0.0
        while t<tmax:
            k1=self.rhs(t,y,a0);k2=self.rhs(t+dt/2,y+dt/2*k1,a0);k3=self.rhs(t+dt/2,y+dt/2*k2,a0);k4=self.rhs(t+dt,y+dt*k3,a0)
            yn=y+dt/6*(k1+2*k2+2*k3+k4)
            if (y[3]-y[1])<0<=(yn[3]-yn[1]): return t+dt*(-(y[3]-y[1]))/((yn[3]-yn[1])-(y[3]-y[1]))
            y=yn; t+=dt
        return None
