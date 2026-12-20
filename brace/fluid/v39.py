# H082-H085 post-processing (C1-C4 in PREDICTIONS-v0+39.txt). Basin detector only (evidence.load refuses others).
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
import evidence, ring_model as m
def cross(n,L):
    d=evidence.load(n); cr=crossings(d['t'],d['dZc'],d['two'])
    idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]; closest=round(min(abs(d['dZc'][i]) for i in idx)/L,3)
    if not cr: return {'run':n,'out':'merge','closest':closest,'first_single':None if d['first_single'] is None else round(d['first_single']/L**2,2)}
    a=d['t'].index(cr[0][0]); b=d['t'].index(cr[0][1]); za,zb=abs(d['dZc'][a]),abs(d['dZc'][b])
    return {'run':n,'out':'cross','closest':closest,'bracket':[round(d['t'][a]/L**2,2),round(d['t'][b]/L**2,2)],'interp':round((d['t'][a]+(d['t'][b]-d['t'][a])*za/(za+zb))/L**2,2)}
# C4: drive the model's axial motion with the measured centre radii. The detector's ring order is not fixed between runs
# (it differs between the 160^3 and 96^3 files), so the front ring is read off the data: the one that has grown at half
# the crossing time (the rear ring shrinks as it is drawn through). My first labelling assumed a fixed order: wrong.
def front_first(t,Rc,tc):
    i=int(np.argmin(abs(t-tc/2))); return Rc if Rc[i,0]>=Rc[i,1] else Rc[:,::-1]
def driven(n,L,gap,meas_t):
    d=evidence.load(n); t=np.array(d['t'])/L**2; Rc=np.array(d['Rc'])/L; Rc=front_first(t,Rc,meas_t)
    Rf=lambda s:float(np.interp(s,t,Rc[:,0])); Rr=lambda s:float(np.interp(s,t,Rc[:,1]))
    def rhs(s,y):
        Z1,Z2=y; a=math.sqrt(m.A0**2+4*m.NU*s); R1,R2=Rf(s),Rr(s)
        k=lambda R:m.G/(4*math.pi*R)*(math.log(8*R/a)-0.558); bf=-(m.G*math.pi*(R1**2+R2**2))/m.L**3
        return np.array([k(R1)+m.vel_from(R1,Z1,R2,Z2,a)[1]+bf, k(R2)+m.vel_from(R2,Z2,R1,Z1,a)[1]+bf])
    y=np.array([0.0,-gap]); s=0.0; dt=0.25
    while s<t[-1]:
        k1=rhs(s,y);k2=rhs(s+dt/2,y+dt/2*k1);k3=rhs(s+dt/2,y+dt/2*k2);k4=rhs(s+dt,y+dt*k3); yn=y+dt/6*(k1+2*k2+2*k3+k4)
        if (y[1]-y[0])<0<=(yn[1]-yn[0]): tc=s+dt*(-(y[1]-y[0]))/((yn[1]-yn[0])-(y[1]-y[0])); return {'driven':round(tc,2),'rel_err':round(tc/meas_t-1,4)}
        y=yn; s+=dt
    return {'driven':None}
def own_radii(gap,ts):
    # the model's own R_front, R_rear at the measurement times (64^3 units), for the radius comparison
    y=np.array([m.R0,0.0,m.R0,-gap]); s=0.0; dt=0.25; out=[]; j=0
    while j<len(ts):
        while s+1e-9<ts[j]:
            k1=m.rhs(s,y);k2=m.rhs(s+dt/2,y+dt/2*k1);k3=m.rhs(s+dt/2,y+dt/2*k2);k4=m.rhs(s+dt,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4); s+=dt
        out.append([round(float(y[0]),3),round(float(y[2]),3)]); j+=1
    return out
m.SMOOTH=0.0
out={}
C=V38=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']
out['c160']={'14':cross('h082-basin-160-gap-35',2.5),'16':cross('h082-basin-160-gap-40',2.5)}
out['C1_diff']={g:round(out['c160'][g]['interp']-C[g],2) for g in ('14','16')}; out['C1']=all(abs(v)<=5 for v in out['C1_diff'].values())
out['m128']={'4':cross('h083-basin-128-gap-8',2),'5':cross('h083-basin-128-gap-10',2)}; out['C2']=all(v['out']=='merge' for v in out['m128'].values())
re3=cross('h084-re300-96-gap-18',1.5); out['re300']=re3; out['re300_model']=538.92; out['re200_96']=526.18
out['C3_err']=round(re3['interp']/538.92-1,4) if re3['out']=='cross' else None
out['C3_shift']=round(526.18-re3['interp'],2) if re3['out']=='cross' else None
out['C3']=re3['out']=='cross' and abs(out['C3_err'])<=0.05 and 2<=out['C3_shift']<=15
m.NU=0.005
out['driven']={g:driven('h082-basin-160-gap-%d'%(35 if g=='14' else 40),2.5,float(g),out['c160'][g]['interp']) for g in ('14','16')}
m.NU=1/300; out['driven_re300']=driven('h084-re300-96-gap-18',1.5,12.0,re3['interp']); m.NU=0.005
out['C4']=all(v['driven'] is not None and abs(v['rel_err'])<=0.015 for v in out['driven'].values())
# radius comparison: measured vs the model's own, at 5 times up to the crossing (gap 16)
d=evidence.load('h082-basin-160-gap-40'); t=np.array(d['t'])/6.25; Rc=front_first(t,np.array(d['Rc'])/2.5,out['c160']['16']['interp'])
ts=[float(x) for x in np.linspace(0,out['c160']['16']['interp'],6)[1:]]
own=own_radii(16.0,ts); out['radii16']=[{'t':round(s,1),'meas_front':round(float(np.interp(s,t,Rc[:,0])),3),'meas_rear':round(float(np.interp(s,t,Rc[:,1])),3),'model_front':o[0],'model_rear':o[1]} for s,o in zip(ts,own)]
json.dump(out,open(os.path.join(EV,'h082-v39.json'),'w'))
print(json.dumps(out,indent=0)[:3000])
