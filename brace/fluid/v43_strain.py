# H096 (G2): does the other ring's strain explain how the rear core's stretch falls with the starting gap (measured,
# H093: (L - 1) ~ gap^-2.2 at fixed time)? From the exact filament law (unsmoothed), at each core centre:
#   axial stretching  s_zz = du_z/dz,  deviatoric strain  e = sqrt(((du_r/dr - du_z/dz)/2)^2 + ((du_r/dz + du_z/dr)/2)^2),
# from the OTHER ring only. Two measures against gap: at t = 0 (both rings R0 = 10, apart by the gap), and integrated
# along the thin model's own trajectory to t = 100 and 150 (the times H093 fitted). Then fit power laws in the gap.
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import ring_model as m
m.SMOOTH=0.0
def grad(R,Z,Rs,Zs,h=0.05):
    v=lambda r,z:m.vel_from(r,z,Rs,Zs,0.0)
    a,b,c,d=v(R+h,Z),v(R-h,Z),v(R,Z+h),v(R,Z-h)
    drr=(a[0]-b[0])/(2*h); dzr=(a[1]-b[1])/(2*h); drz=(c[0]-d[0])/(2*h); dzz=(c[1]-d[1])/(2*h)
    return dzz, math.hypot(0.5*(drr-dzz),0.5*(drz+dzr))
GAPS=[8.5,10,12,14,16]; out={'t0':{},'int':{}}
for g in GAPS:
    szz_r,e_r=grad(m.R0,-g,m.R0,0.0); szz_f,e_f=grad(m.R0,0.0,m.R0,-g)
    out['t0'][str(g)]={'rear_szz':szz_r,'rear_e':e_r,'front_szz':szz_f,'front_e':e_f}
    y=np.array([m.R0,0.0,m.R0,-g]); t=0.0; dt=0.25; I={'rear_szz':0.0,'rear_e':0.0,'front_szz':0.0,'front_e':0.0}; snap={}
    while t<150-1e-9:
        R1,Z1,R2,Z2=y; sf,ef=grad(R1,Z1,R2,Z2); sr,er=grad(R2,Z2,R1,Z1)
        I['front_szz']+=sf*dt; I['front_e']+=ef*dt; I['rear_szz']+=sr*dt; I['rear_e']+=er*dt
        k1=m.rhs(t,y);k2=m.rhs(t+dt/2,y+dt/2*k1);k3=m.rhs(t+dt/2,y+dt/2*k2);k4=m.rhs(t+dt,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        if abs(t-100)<1e-9: snap['100']=dict(I)
    snap['150']=dict(I); out['int'][str(g)]=snap
G=np.array(GAPS); out['power']={}
for k in ('rear_szz','rear_e','front_szz','front_e'):
    v=np.array([out['t0'][str(g)][k] for g in GAPS]); out['power']['t0_'+k]=round(float(np.polyfit(np.log(G),np.log(np.abs(v)),1)[0]),3)
    for T in ('100','150'):
        v=np.array([out['int'][str(g)][T][k] for g in GAPS]); out['power'][T+'_'+k]=round(float(np.polyfit(np.log(G),np.log(np.abs(v)),1)[0]),3)
# measured stretch, for comparison: (L - 1) at t = 100 and 150, and ln L (a stretch that grows as exp of the integrated strain)
LG=json.load(open(os.path.join(EV,'h093-lengthen.json')))['abs_t']
for T in ('100','150'):
    L=np.array([LG[str(g) if g!=8.5 else '8.5'][T]['rear'] for g in ['8.5','10','12','14','16']])
    out['power']['meas_'+T+'_L-1']=round(float(np.polyfit(np.log(G),np.log(L-1),1)[0]),3)
    out['power']['meas_'+T+'_lnL']=round(float(np.polyfit(np.log(G),np.log(np.log(L)),1)[0]),3)
out['signs']={g:{'rear_szz':round(out['t0'][g]['rear_szz'],6),'front_szz':round(out['t0'][g]['front_szz'],6)} for g in out['t0']}
json.dump(out,open(os.path.join(EV,'h096-strain.json'),'w')); print(json.dumps(out['power'],indent=0)); print(out['signs'])

# v0+43 (same turn): magnitudes, not only exponents. A passive blob held in a pure strain e for a time stretches to an
# aspect exp(2 * integral e dt). Against the measured rear aspect at t = 100; and the sign of the axial stretching
# says which way: s_zz > 0 at the rear core (stretched ALONG the path, as the lattice shows), < 0 at the front core.
out['passive_100']={}
for g in ['8.5','10','12','14','16']:
    I=out['int'][g]['100']; out['passive_100'][g]={'rear_pred':round(math.exp(2*I['rear_e']),3),'rear_meas':LG[g]['100']['rear'],
      'front_pred':round(math.exp(2*I['front_e']),3),'front_meas':LG[g]['100']['front'],'rear_szz_int':round(I['rear_szz'],4),'front_szz_int':round(I['front_szz'],4)}
out['passive_100_rear_ratio']={g:round(v['rear_pred']/v['rear_meas'],3) for g,v in out['passive_100'].items()}
json.dump(out,open(os.path.join(EV,'h096-strain.json'),'w')); print(out['passive_100_rear_ratio'])

# v0+43 (same turn, a correction): the ratio above compares whole aspects, so its 1 + ... hides how much of the STRETCH
# the pull accounts for. The fair share is (pred - 1) / (meas - 1). The ledger's isotype page, which counts figures for
# exactly this, caught the difference when its first caption claimed nine-tenths everywhere.
out['passive_100_stretch_share']={g:round((v['rear_pred']-1)/(v['rear_meas']-1),3) for g,v in out['passive_100'].items()}
json.dump(out,open(os.path.join(EV,'h096-strain.json'),'w')); print(out['passive_100_stretch_share'])
