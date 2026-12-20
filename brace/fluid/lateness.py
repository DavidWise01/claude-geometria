# H085 aside: which single constant would remove the lateness? Solve, per gap, for the Kelvin constant C in
# ln(8R/a) - C that makes the model's crossing equal the measurement. One C for every gap and both Reynolds numbers
# would point at the self-speed; a C that drifts with gap would not. Fitted, so AMBER by construction.
import sys, os, json, math
from scipy.optimize import brentq
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import ring_model as m, numpy as np
EV=os.path.join(os.path.dirname(HERE),'evidence')
m.SMOOTH=0.0
def model_with(C,gap,nu):
    m.NU=nu
    def rhs(t,y,box=True,mutual=True):
        R1,Z1,R2,Z2=y; a=np.sqrt(m.A0**2+4*m.NU*t); s=lambda R:m.G/(4*np.pi*R)*(np.log(8*R/a)-C)
        bf=-(m.G*np.pi*(R1**2+R2**2))/m.L**3; u12=m.vel_from(R1,Z1,R2,Z2,a); u21=m.vel_from(R2,Z2,R1,Z1,a)
        return np.array([u12[0],s(R1)+u12[1]+bf,u21[0],s(R2)+u21[1]+bf])
    old=m.rhs; m.rhs=rhs
    try: return m.cross_time(gap,tmax=3000)[0]
    finally: m.rhs=old
meas=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']
cases=[(float(g),0.005,t) for g,t in meas.items()]+[(12.0,1/300,519.82)]
out=[]
for g,nu,t in cases:
    C=brentq(lambda c:model_with(c,g,nu)-t,-0.6,0.558,xtol=1e-4); out.append({'gap':g,'Re':round(1/nu),'meas':t,'C':round(C,4)})
    print(out[-1])
json.dump({'C_fit':out},open(os.path.join(EV,'h085-lateness.json'),'w'))
