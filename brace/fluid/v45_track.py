# H105-H106 (I1): two-ring vision. In each saved swirl map (r-z half-plane, z periodic), find every local peak of |swirl|
# above 3% of that map's largest; follow the two rings from one map to the next by matching each to the nearest peak of
# the new map (periodic in z, distance in cells), never letting both claim the same peak. The rings are labelled at the
# first map: front = larger radius. A crossing = the sign of the rear-minus-front axial offset (wrapped to (-N/2, N/2])
# reverses while both are tracked. Tracking stops (and says so) if a ring has no peak within 6 cells of where it was.
import sys, os, json, math
import numpy as np
from scipy.ndimage import maximum_filter
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence')
def all_peaks(M,frac=0.03):
    A=np.abs(np.array(M)); mx=maximum_filter(A,size=3,mode=['nearest','wrap']); P=np.argwhere((A==mx)&(A>frac*A.max())&(A>0))
    return [(int(r),int(z),float(A[r,z])) for r,z in P if r>1]
def wrapdz(a,b,N): d=(a-b)%N; return d-N if d>N/2 else d
def track(name,L):
    d=json.load(open(os.path.join(EV,name+'.json'))); N=d['N']; ts=sorted(d['maps'],key=int); out=[]; cur=None; lost=None
    for t in ts:
        P=all_peaks(d['maps'][t])
        if cur is None:
            two=sorted(P,key=lambda p:-p[2])[:2]; two.sort(key=lambda p:-p[0]); cur={'front':two[0],'rear':two[1]}
        else:
            new={}; taken=set()
            for k in ('rear','front'):   # the weaker (rear) picks first, so the strong one cannot swallow it
                best=None
                for i,p in enumerate(P):
                    if i in taken: continue
                    dist=math.hypot(p[0]-cur[k][0],wrapdz(p[1],cur[k][1],N))
                    if best is None or dist<best[0]: best=(dist,i,p)
                if best is None or best[0]>6: lost=(int(t),k); break
                taken.add(best[1]); new[k]=best[2]
            if lost: break
            cur=new
        dz=wrapdz(cur['rear'][1],cur['front'][1],N)
        out.append({'t':round(int(t)/L**2,2),'front':cur['front'],'rear':cur['rear'],'dz_cells':dz,'ratio':round(cur['rear'][2]/cur['front'][2],3)})
    s=[o['dz_cells'] for o in out]; cross=None
    for i in range(1,len(s)):
        if s[i-1]!=0 and s[i]!=0 and (s[i-1]>0)!=(s[i]>0) and abs(s[i]-s[i-1])<N/4: cross=(out[i-1]['t'],out[i]['t']); break
    return {'run':name,'track':out,'crossing':cross,'lost':None if not lost else {'t':round(lost[0]/L**2,2),'ring':lost[1]},'n_maps':len(ts)}
def selftest():
    # synthetic maps: a strong front ring at r=13 and a faint rear ring (a third of it) at r=8 moving through it along z.
    # KNOWN-GOOD: the rear passes the front -> a crossing must be found. KNOWN-BAD: it approaches to 2 cells and retreats
    # -> no crossing may be found. The basin detector folds such a faint ring; the tracker must not.
    N=64; r=np.arange(33)[:,None]; z=np.arange(N)[None,:]
    def M(zf,zr): return (np.exp(-((r-13)**2+(z-zf)**2)/4)+0.33*np.exp(-((r-8)**2+(z-zr)**2)/4)).tolist()
    for zrs,want in (([24,27,30,33,36,39],True),([24,27,30,30,27,24],False)):
        d={'N':N,'maps':{str(100*i):M(32,zr) for i,zr in enumerate(zrs)}}
        json.dump(d,open('/tmp/_trk.json','w')); global EV; ev=EV; EV='/tmp'; r_=track('_trk',1.0); EV=ev
        assert (r_['crossing'] is not None)==want, ('tracker self-test failed', zrs, r_['crossing'])
    return True
if __name__=='__main__':
    assert selftest(); print('tracker self-test passed (a faint ring passing is seen; one that turns back is not)')
    res={}
    for name,L in (('h102-maps-128-gap-38',2.0),('h103-maps-128-gap-40',2.0),('h104-blind-160-gap-47.5',2.5)):
        if os.path.exists(os.path.join(EV,name+'.json')):
            r=track(name,L); res[name]=r; print(name,'crossing',r['crossing'],'lost',r['lost'],'maps',r['n_maps']); [print('  ',o['t'],o['dz_cells'],o['ratio'],o['front'][:2],o['rear'][:2]) for o in r['track'][::4]]
    json.dump(res,open(os.path.join(EV,'h105-track.json'),'w'))
