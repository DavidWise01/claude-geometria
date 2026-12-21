# H102 (H2): why does the FRONT core lengthen along the path when the rear ring's pull compresses it there?
# Signed stretching along z at a core centre:  D = du_z/dz - du_r/dr  (a blob's aspect grows as exp of its time integral).
# Three sources, each from the exact circular-filament law:
#   other  : the other ring (a thin filament)
#   self   : the ring's own Gaussian core (sources on a fine grid, a(t) = sqrt(a0^2 + 4 nu t)); at the core centre the 2D
#            swirl's own strain cancels by symmetry, so what is left is the curvature's part
#   copies : the periodic box's copies of both rings 64 units along the axis (k = +-1, +-2)
# Integrated along the thin model's own path to t = 100 and 150, gaps 8.5-16, both rings. Compared with the measured
# ln(aspect) at the same times (H093). Nothing fitted; no prediction written ahead (AMBER).
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import ring_model as m, thick_model as T
m.SMOOTH=0.0
def D_from(R,Z,sources,h=0.05):
    # sources: list of (Rs, Zs, G) filaments; returns du_z/dz - du_r/dr at (R, Z)
    def u(r,z):
        rs=np.array([s[0] for s in sources]); zs=np.array([s[1] for s in sources]); g=np.array([s[2] for s in sources])
        ur,uz=T.filament_vel(np.array(r),np.array(z),rs,zs,g); return ur.sum(),uz.sum()
    a,b,c,d=u(R+h,Z),u(R-h,Z),u(R,Z+h),u(R,Z-h)
    return (c[1]-d[1])/(2*h)-(a[0]-b[0])/(2*h)
def core_sources(R,Z,a,n=24,span=3.0):
    # a Gaussian core on a grid whose centre point is NOT a node (offset half a cell), so no source sits on the centre
    h=2*span*a/n; g=(np.arange(n)+0.5)*h-span*a; X,Y=np.meshgrid(g,g); w=np.exp(-(X**2+Y**2)/a**2); w=w/w.sum()
    return list(zip((R+X).ravel(),(Z+Y).ravel(),(m.G*w).ravel()))
GAPS=[8.5,10,12,14,16]; out={'int':{}}
for g in GAPS:
    y=np.array([m.R0,0.0,m.R0,-g]); t=0.0; dt=0.5; I={k:0.0 for k in ('front_other','front_self','front_copies','rear_other','rear_self','rear_copies')}; snap={}
    while t<150-1e-9:
        R1,Z1,R2,Z2=y; a=math.sqrt(m.A0**2+4*m.NU*t)
        cop=[(Rr,Zr+k*m.L,m.G) for k in (-2,-1,1,2) for Rr,Zr in ((R1,Z1),(R2,Z2))]
        I['front_other']+=D_from(R1,Z1,[(R2,Z2,m.G)])*dt; I['rear_other']+=D_from(R2,Z2,[(R1,Z1,m.G)])*dt
        I['front_self']+=D_from(R1,Z1,core_sources(R1,Z1,a))*dt; I['rear_self']+=D_from(R2,Z2,core_sources(R2,Z2,a))*dt
        I['front_copies']+=D_from(R1,Z1,cop)*dt; I['rear_copies']+=D_from(R2,Z2,cop)*dt
        k1=m.rhs(t,y);k2=m.rhs(t+dt/2,y+dt/2*k1);k3=m.rhs(t+dt/2,y+dt/2*k2);k4=m.rhs(t+dt,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        if abs(t-100)<1e-9: snap['100']={k:round(v,4) for k,v in I.items()}
    snap['150']={k:round(v,4) for k,v in I.items()}; out['int'][str(g)]=snap; print(g,snap,flush=True)
LG=json.load(open(os.path.join(EV,'h093-lengthen.json')))['abs_t']
out['measured_lnL']={g:{T_:{'front':round(math.log(LG[g][T_]['front']),4),'rear':round(math.log(LG[g][T_]['rear']),4)} for T_ in ('100','150')} for g in ['8.5','10','12','14','16']}
json.dump(out,open(os.path.join(EV,'h102-front.json'),'w'))
for g in ['8.5','10','12','14','16']:
    s=out['int'][g]['100']; M=out['measured_lnL'][g]['100']
    print(g,'front: other %+.3f self %+.3f copies %+.3f sum %+.3f | measured lnL %+.3f'%(s['front_other'],s['front_self'],s['front_copies'],s['front_other']+s['front_self']+s['front_copies'],M['front']),
      '|| rear: other %+.3f self %+.3f copies %+.3f sum %+.3f | measured %+.3f'%(s['rear_other'],s['rear_self'],s['rear_copies'],s['rear_other']+s['rear_self']+s['rear_copies'],M['rear']))
