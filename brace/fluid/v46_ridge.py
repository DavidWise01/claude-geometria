# H107 (J3): what stretches the ridge? For each saved map: the rear ridge (v45_head's region: |swirl| >= 80% of the rear
# maximum, r below half the front ring's radius + 4, the largest connected run), its length along the axis (head - tail)
# and its swirl-weighted centre (r_mid, z_mid); the front ring's peak (r_f, z_f). Then the front ring's axial stretching
# at the ridge centre, s_zz = du_z/dz, from the exact filament law (circulation 1, 64^3 units), against the ridge's own
# stretching rate d ln(length)/dt. If the front ring's pull makes the ridge, the two should track each other.
import sys, os, json, math
import numpy as np
from scipy.ndimage import label
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import thick_model as T
def szz(R,Z,Rs,Zs,h=0.05):
    u=lambda z:float(T.filament_vel(np.array(R),np.array(z),np.array(Rs),np.array(Zs),np.array(1.0))[1])
    return (u(Z+h)-u(Z-h))/(2*h)
def ridge(name,L):
    d=json.load(open(os.path.join(EV,name+'.json'))); N=d['N']; out=[]
    for t in sorted(d['maps'],key=int):
        A=np.abs(np.array(d['maps'][t])); rf,zf=np.unravel_index(A.argmax(),A.shape); cut=max(4,rf//2+4)
        R=A[2:cut]; mask=R>=0.8*R.max(); sh=-int(zf)+N//2
        lab,n=label(np.roll(mask,sh,axis=1))
        if n==0: continue
        k=1+int(np.argmax([np.roll(R,sh,axis=1)[lab==j+1].sum() for j in range(n)]))
        rr,zz=np.nonzero(lab==k); zr=zz-N//2; w=np.roll(R,sh,axis=1)[rr,zz]
        rm=float(np.average(rr+2,weights=w)); zm=float(np.average(zr,weights=w))
        s=szz(rm/L,zm/L,rf/L,0.0)
        out.append({'t':int(t)/L**2,'len':int(zr.max()-zr.min()+1),'r_mid':round(rm,2),'z_mid':round(zm,2),'r_f':int(rf),'szz_front':round(s,5)})
    for a,b in zip(out,out[1:]): a['dlnL_dt']=round((math.log(b['len'])-math.log(a['len']))/(b['t']-a['t']),5)
    S=[o for o in out if 'dlnL_dt' in o]
    x=np.array([o['szz_front'] for o in S]); y=np.array([o['dlnL_dt'] for o in S])
    corr=float(np.corrcoef(x,y)[0,1]) if len(S)>3 and x.std()>0 and y.std()>0 else None
    # integrated: ln(len) change over the window against the integral of s_zz
    I=sum(o['szz_front']*(b['t']-o['t']) for o,b in zip(out,out[1:]))
    return {'run':name,'series':out,'corr':None if corr is None else round(corr,3),'dlnL_total':round(math.log(out[-1]['len']/out[0]['len']),3),'int_szz':round(I,3),
            'window':[out[0]['t'],out[-1]['t']]}
if __name__=='__main__':
    res={}
    for name,L in (('h102-maps-128-gap-38',2.0),('h103-maps-128-gap-40',2.0),('h104-blind-160-gap-47.5',2.5),('h105-blind-128-gap-35',2.0),('h106-maps-128-gap-36',2.0)):
        if os.path.exists(os.path.join(EV,name+'.json')):
            r=ridge(name,L); res[name]=r; print(name,'window',r['window'],'corr(s_zz, dlnL/dt)',r['corr'],'| ln(len) change',r['dlnL_total'],'vs integral of s_zz',r['int_szz'])
            for o in r['series'][::6]: print('   ',o)
    json.dump(res,open(os.path.join(EV,'h107-ridge.json'),'w'))
