# H080: crossing time from first principles. Two coaxial vortex rings as circular filaments (radius R_i, position Z_i,
# circulation G, core a(t) = sqrt(a0^2 + 4 nu t)). Each moves with
#   - its own Kelvin speed, along the axis: G / (4 pi R) * (ln(8R/a) - 0.558)   (Gaussian core)
#   - the other ring's Biot-Savart velocity at its filament: from the stream function of a circular filament,
#       psi(r,z) = G/(2 pi) * sqrt(r R') * ((2/k - k) K(k) - (2/k) E(k)),  k^2 = 4 r R' / ((r+R')^2 + (z-Z')^2 + a^2)
#     (the a^2 smooths the filament to its core: my choice, AMBER), u_z = (1/r) dpsi/dr, u_r = -(1/r) dpsi/dz
#   - the periodic box's uniform backflow, -sum_i G pi R_i^2 / L^3 (the mean of the box velocity must vanish; H017).
# All in 64^3 lattice units: R0 10, a0 2, G 1, nu (tau - 1/2)/3 = 0.005, L 64. Front ring at 0, rear at -gap.
# No parameter is fitted to the lattice runs. The crossing: the rear ring's Z passes the front ring's.
import numpy as np, json, os
from scipy.special import ellipk, ellipe
G,NU,L,A0,R0=1.0,0.005,64.0,2.0,10.0
SMOOTH=1.0   # v0+39: 1 = the a^2 inside the elliptic modulus (B3, DEAD); 0 = without it (B5's model, until v0+38 run ad hoc)
def psi(r,z,Rp,Zp,a):
    m=4*r*Rp/((r+Rp)**2+(z-Zp)**2+SMOOTH*a*a); k=np.sqrt(m)
    return G/(2*np.pi)*np.sqrt(r*Rp)*((2/k-k)*ellipk(m)-(2/k)*ellipe(m))
def vel_from(r,z,Rp,Zp,a,h=1e-3):
    ur=-(psi(r,z+h,Rp,Zp,a)-psi(r,z-h,Rp,Zp,a))/(2*h)/r
    uz=(psi(r+h,z,Rp,Zp,a)-psi(r-h,z,Rp,Zp,a))/(2*h)/r
    return ur,uz
def rhs(t,y,box=True,mutual=True):
    R1,Z1,R2,Z2=y; a=np.sqrt(A0**2+4*NU*t)
    s=lambda R:G/(4*np.pi*R)*(np.log(8*R/a)-0.558)
    bf=-(G*np.pi*R1**2+G*np.pi*R2**2)/L**3 if box else 0.0
    u12=vel_from(R1,Z1,R2,Z2,a) if mutual else (0.0,0.0); u21=vel_from(R2,Z2,R1,Z1,a) if mutual else (0.0,0.0)
    return np.array([u12[0],s(R1)+u12[1]+bf,u21[0],s(R2)+u21[1]+bf])
def cross_time(gap,dt=0.25,tmax=2000,**kw):
    y=np.array([R0,0.0,R0,-gap]); t=0.0; tr=[]
    while t<tmax:
        k1=rhs(t,y,**kw); k2=rhs(t+dt/2,y+dt/2*k1,**kw); k3=rhs(t+dt/2,y+dt/2*k2,**kw); k4=rhs(t+dt,y+dt*k3,**kw)
        yn=y+dt/6*(k1+2*k2+2*k3+k4)
        if (y[3]-y[1])<0<=(yn[3]-yn[1]):
            f=-(y[3]-y[1])/((yn[3]-yn[1])-(y[3]-y[1])); return t+f*dt, tr
        y=yn; t+=dt
        if int(t/dt)%40==0: tr.append([round(t,1)]+[round(v,3) for v in y])
    return None, tr
if __name__=='__main__':
    # sign check before anything: a single ring must move toward +z (its Kelvin direction), and the field of a ring
    # on its own axis, just in front of it, must also point +z (the same sense)
    ur,uz=vel_from(0.5,3.0,R0,0.0,A0); print('on-axis u_z in front of a ring:',uz); assert uz>0, 'Biot-Savart sign disagrees with the Kelvin direction'
    meas={'8.5':272.23,'10':366.69,'12':525.65}
    out={'measured_160':meas,'model':{},'no_box':{},'no_mutual':{}}
    for g in meas:
        out['model'][g]=round(cross_time(float(g))[0],2)
        out['no_box'][g]=round(cross_time(float(g),box=False)[0],2)
        nm=cross_time(float(g),mutual=False)[0]; out['no_mutual'][g]=None if nm is None else round(nm,2)
    out['rel_err']={g:round(out['model'][g]/meas[g]-1,4) for g in meas}
    out['B3']=all(abs(v)<=0.10 for v in out['rel_err'].values())
    ex=lambda d:round(float(np.log(d['12']/d['8.5'])/np.log(12/8.5)),3)
    out['exponent_model']=ex(out['model']); out['exponent_measured']=ex(meas)
    out['model_14_16']={g:round(cross_time(g)[0],2) for g in (14.0,16.0)}
    json.dump(out,open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'evidence','h080-ring-model.json'),'w'))
    print(json.dumps(out,indent=1))
