# v0+41 · E2: the oval cores from first principles. Each ring's core is an ellipse in the (r, z) plane:
#   area:  a_r a_z = (a0^2 + 4 nu t) R0 / R          (core volume 2 pi R * pi a_r a_z kept, plus diffusion)
#   shape: quasi-steady elliptical vortex in the other ring's strain. For a uniform elliptical patch of vorticity w
#          held in a pure strain e, the steady aspect ratio L >= 1 satisfies  e/w = L (L - 1) / ((L^2 + 1)(L + 1))
#          (taken as the smaller root; past its maximum, about 0.150 at L = 2.89, the patch has no steady shape and L is
#          held at 2.89). w = G / (pi a_r a_z). e and its stretching direction come from the deviatoric part of the
#          other ring's velocity gradient at this core's centre (finite differences of the exact filament law).
#          Long axis along z if the stretching direction is nearer z, else along r.
#   speed: thin-ring Kelvin speed with one width standing for the oval: variant 'r' uses a_r (what H087's measured
#          cores pointed to), variant 'mean' uses (a_r + a_z)/2. Both sealed before either is run.
# Mutual field: the unsmoothed filament law (v0+38). Box backflow kept. Nothing fitted.
import sys, os, json, math
import numpy as np
from scipy.optimize import brentq
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import ring_model as m
EV=os.path.join(os.path.dirname(HERE),'evidence'); m.SMOOTH=0.0
LMAX=2.89
def ms_ratio(L): return L*(L-1)/((L*L+1)*(L+1))
EMAX=ms_ratio(LMAX)
def aspect(e_over_w):
    if e_over_w<=0: return 1.0
    if e_over_w>=EMAX: return LMAX
    return brentq(lambda L:ms_ratio(L)-e_over_w,1.0,LMAX)
def strain_at(R,Z,Rs,Zs,h=0.05):
    ur=lambda r,z:m.vel_from(r,z,Rs,Zs,0.0)
    a=ur(R+h,Z); b=ur(R-h,Z); c=ur(R,Z+h); d=ur(R,Z-h)
    drr=(a[0]-b[0])/(2*h); dzr=(a[1]-b[1])/(2*h); drz=(c[0]-d[0])/(2*h); dzz=(c[1]-d[1])/(2*h)
    Srr,Szz,Srz=drr,dzz,0.5*(drz+dzr); e=math.hypot(0.5*(Srr-Szz),Srz); th=0.5*math.atan2(2*Srz,Srr-Szz)
    return e,(abs(math.sin(th))>abs(math.cos(th)))   # True: stretching nearer z
def widths(R,Z,Rs,Zs,t,nu,a0=2.0):
    A=(a0**2+4*nu*t)*m.R0/R; e,alongz=strain_at(R,Z,Rs,Zs); w=m.G/(math.pi*A); L=aspect(e/w)
    ar,az=(math.sqrt(A/L),math.sqrt(A*L)) if alongz else (math.sqrt(A*L),math.sqrt(A/L))
    return ar,az
def run(gap,variant='r',nu=0.005,dt=0.25,tmax=3000,trace=False):
    def rhs(t,y):
        R1,Z1,R2,Z2=y; ar1,az1=widths(R1,Z1,R2,Z2,t,nu); ar2,az2=widths(R2,Z2,R1,Z1,t,nu)
        a1,a2=(ar1,ar2) if variant=='r' else (0.5*(ar1+az1),0.5*(ar2+az2))
        s=lambda R,a:m.G/(4*np.pi*R)*(np.log(8*R/a)-0.558); bf=-(m.G*np.pi*(R1**2+R2**2))/m.L**3
        u12=m.vel_from(R1,Z1,R2,Z2,0.0); u21=m.vel_from(R2,Z2,R1,Z1,0.0)
        return np.array([u12[0],s(R1,a1)+u12[1]+bf,u21[0],s(R2,a2)+u21[1]+bf])
    y=np.array([m.R0,0.0,m.R0,-gap]); t=0.0; tr=[]
    while t<tmax:
        k1=rhs(t,y);k2=rhs(t+dt/2,y+dt/2*k1);k3=rhs(t+dt/2,y+dt/2*k2);k4=rhs(t+dt,y+dt*k3); yn=y+dt/6*(k1+2*k2+2*k3+k4)
        if (y[3]-y[1])<0<=(yn[3]-yn[1]):
            tc=t+dt*(-(y[3]-y[1]))/((yn[3]-yn[1])-(y[3]-y[1]))
            if trace:
                R1,Z1,R2,Z2=yn; f=widths(R1,Z1,R2,Z2,tc,nu); r=widths(R2,Z2,R1,Z1,tc,nu)
                return round(tc,2),{'front':[round(R1,3),round(f[0],3),round(f[1],3)],'rear':[round(R2,3),round(r[0],3),round(r[1],3)]}
            return round(tc,2)
        y=yn; t+=dt
    return (None,None) if trace else None
