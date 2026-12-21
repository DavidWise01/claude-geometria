# H105 (second look at I1): the rear core is not a compact peak at gap 19. Its swirl is a near-flat ridge along the axis
# (cells z = 84 to 106 within 10% of its maximum at t = 1337.5), so "its peak" jumps along the ridge and "its centroid"
# slides with the detector's basin. Three positions per map for the rear ring (r < half the front ring's radius + 4):
#   tail and head = the ends of the ridge where |swirl| >= 80% of the rear's maximum (largest connected run along z),
#   mid = the ridge's swirl-weighted centre; against the front ring's peak z. A head past the front's peak (and at a
#   smaller radius) means the leading end of the rear core is through the front ring.
import sys, os, json, math
import numpy as np
from scipy.ndimage import label
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence')
def wrap(a,N): a=a%N; return a
def head(name,L):
    d=json.load(open(os.path.join(EV,name+'.json'))); N=d['N']; out=[]
    for t in sorted(d['maps'],key=int):
        A=np.abs(np.array(d['maps'][t])); rf,zf=np.unravel_index(A.argmax(),A.shape); cut=max(4,rf//2+4)
        R=A[2:cut]; m=R.max(); mask=R>=0.8*m
        lab,n=label(np.roll(mask,-int(zf)+N//2,axis=1)); sizes=[(lab==k).sum() for k in range(1,n+1)]
        if not sizes: out.append({'t':int(t)/L**2,'none':True}); continue
        k=1+int(np.argmax([(R*np.roll(np.ones_like(mask),0,axis=1))[np.roll(lab==j+1,int(zf)-N//2,axis=1)].sum() for j in range(n)]))
        reg=np.roll(lab==k,int(zf)-N//2,axis=1); rr,zz=np.nonzero(reg); zr=(zz-zf+N//2)%N-N//2   # z relative to the front peak, wrapped
        w=R[rr,zz]; out.append({'t':round(int(t)/L**2,2),'front':[int(rf),int(zf)],'rear_peak':round(float(m),5),'tail':int(zr.min()),'head':int(zr.max()),'mid':round(float(np.average(zr,weights=w)),2),'r_head':int(rr[zr==zr.max()].mean()+2)})
    hp=next((o for o in out if o.get('head',-99)>0),None)
    return {'run':name,'L':L,'series':out,'head_past_front':hp}
if __name__=='__main__':
    res={}
    for name,L in (('h102-maps-128-gap-38',2.0),('h103-maps-128-gap-40',2.0),('h104-blind-160-gap-47.5',2.5)):
        if os.path.exists(os.path.join(EV,name+'.json')):
            r=head(name,L); res[name]=r; print(name,'head first past the front peak:',r['head_past_front'])
            for o in r['series'][::3]: print('  ',o)
    json.dump(res,open(os.path.join(EV,'h105-head.json'),'w'))
