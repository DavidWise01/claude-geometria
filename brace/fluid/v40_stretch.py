# H087 (D5): the thin model with vortex stretching. Core volume per ring conserved plus diffusion:
# a_i^2 = (a0^2 + 4 nu t) R0 / R_i. Self-speed with each ring's own a_i; mutual field (unsmoothed, so a does not enter it).
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import ring_model as m
m.SMOOTH=0.0
def run(gap,nu=0.005,stretch=True,dt=0.25,tmax=3000):
    def rhs(t,y):
        R1,Z1,R2,Z2=y; base=m.A0**2+4*nu*t
        a1=math.sqrt(base*m.R0/R1) if stretch else math.sqrt(base); a2=math.sqrt(base*m.R0/R2) if stretch else math.sqrt(base)
        s=lambda R,a:m.G/(4*np.pi*R)*(np.log(8*R/a)-0.558); bf=-(m.G*np.pi*(R1**2+R2**2))/m.L**3
        u12=m.vel_from(R1,Z1,R2,Z2,0.0); u21=m.vel_from(R2,Z2,R1,Z1,0.0)
        return np.array([u12[0],s(R1,a1)+u12[1]+bf,u21[0],s(R2,a2)+u21[1]+bf])
    y=np.array([m.R0,0.0,m.R0,-gap]); t=0.0
    while t<tmax:
        k1=rhs(t,y);k2=rhs(t+dt/2,y+dt/2*k1);k3=rhs(t+dt/2,y+dt/2*k2);k4=rhs(t+dt,y+dt*k3); yn=y+dt/6*(k1+2*k2+2*k3+k4)
        if (y[3]-y[1])<0<=(yn[3]-yn[1]): return round(t+dt*(-(y[3]-y[1]))/((yn[3]-yn[1])-(y[3]-y[1])),2), [round(float(v),3) for v in yn]
        y=yn; t+=dt
    return None,None
meas=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']; out={'meas':meas,'control':{},'stretch':{},'end':{}}
for g in meas:
    out['control'][g]=run(float(g),stretch=False)[0]; out['stretch'][g],out['end'][g]=run(float(g))
out['err']={g:round(out['stretch'][g]/meas[g]-1,4) for g in meas}; out['D5']=all(abs(out['err'][g])<=0.015 for g in ('14','16'))
out['re300']={'12':run(12.0,nu=1/300)[0],'8.5':run(8.5,nu=1/300)[0]}
json.dump(out,open(os.path.join(EV,'h087-stretch.json'),'w')); print(json.dumps(out,indent=0))
