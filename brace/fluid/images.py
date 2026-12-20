# H085 aside: the lattice box repeats every 64 cells along the axis, so each ring also feels the copies of both rings
# 64, 128 ... cells ahead and behind. The v0+38 model kept only the box's mean backflow. Add the axial copies (k = +-1..+-K)
# and see whether the lateness moves. Nothing fitted.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import ring_model as m, numpy as np
EV=os.path.join(os.path.dirname(HERE),'evidence'); m.SMOOTH=0.0
def with_images(gap,K,nu=0.005):
    m.NU=nu
    def rhs(t,y,box=True,mutual=True):
        R1,Z1,R2,Z2=y; a=np.sqrt(m.A0**2+4*m.NU*t); s=lambda R:m.G/(4*np.pi*R)*(np.log(8*R/a)-0.558)
        bf=-(m.G*np.pi*(R1**2+R2**2))/m.L**3; v=np.zeros(4)
        for k in range(-K,K+1):
            sh=k*m.L
            u=m.vel_from(R1,Z1,R2,Z2+sh,a); v[0]+=u[0]; v[1]+=u[1]
            u=m.vel_from(R2,Z2,R1,Z1+sh,a); v[2]+=u[0]; v[3]+=u[1]
            if k:
                u=m.vel_from(R1,Z1,R1,Z1+sh,a); v[0]+=u[0]; v[1]+=u[1]
                u=m.vel_from(R2,Z2,R2,Z2+sh,a); v[2]+=u[0]; v[3]+=u[1]
        return np.array([v[0],s(R1)+v[1]+bf,v[2],s(R2)+v[3]+bf])
    old=m.rhs; m.rhs=rhs
    try: return m.cross_time(gap,tmax=3000)[0]
    finally: m.rhs=old; m.NU=0.005
meas=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']
out={'K0':{},'K1':{},'K2':{},'meas':meas}
for g in meas:
    for K in (0,1,2): out['K%d'%K][g]=round(with_images(float(g),K),2)
out['err_K2']={g:round(out['K2'][g]/meas[g]-1,4) for g in meas}
json.dump(out,open(os.path.join(EV,'h085-images.json'),'w')); print(json.dumps(out,indent=0))
