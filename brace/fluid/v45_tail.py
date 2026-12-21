# H107 (I2): is the front core's "lengthening" a trailing tail? Two measures of each core's shape from the stored swirl
# maps (64^3, the r-z half-plane), per ring:
#   spread  : the runner's own measure, swirl-weighted spreads over the half-peak region around the peak (sigma_z/sigma_r)
#   peak    : the curvature of ln(swirl) at the peak itself (a 3x3 quadratic fit): a Gaussian core exp(-s^2/a^2) has
#             -d2 ln w = 2/a^2 in each direction, so a_z/a_r = sqrt(H_rr/H_zz). A tail hanging off the core changes the
#             spread but not the curvature at the peak.
#   skew    : (mean z over the half-peak region) - (z of the peak), in cells; a tail on one side moves the mean.
# The front ring is the one at larger radius. t = 0 maps are the control: both measures must give about 1.
import sys, os, json, math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
def peaks(M,k=2):
    from scipy.ndimage import maximum_filter, label
    A=np.abs(M); mx=maximum_filter(A,size=5); cand=np.argwhere((A==mx)&(A>0.15*A.max()))
    cand=sorted(cand.tolist(),key=lambda p:-A[p[0],p[1]]); out=[]
    for p in cand:
        if all(abs(p[0]-q[0])+abs(p[1]-q[1])>4 for q in out): out.append(p)
        if len(out)==k: break
    return out
def shape(M,p):
    from scipy.ndimage import label
    A=np.abs(M); r0,z0=p; pk=A[r0,z0]; lab,_=label(A>=0.5*pk); reg=lab==lab[r0,z0]
    rr,zz=np.nonzero(reg); w=A[rr,zz]; sr=math.sqrt((w*(rr-np.average(rr,weights=w))**2).sum()/w.sum()); sz=math.sqrt((w*(zz-np.average(zz,weights=w))**2).sum()/w.sum())
    L=np.log(np.maximum(A,1e-12)); Hrr=-(L[r0+1,z0]-2*L[r0,z0]+L[r0-1,z0]); Hzz=-(L[r0,(z0+1)%A.shape[1]]-2*L[r0,z0]+L[r0,(z0-1)%A.shape[1]])
    return {'spread_aspect':round(sz/sr,3),'peak_aspect':round(math.sqrt(Hrr/Hzz),3) if Hrr>0 and Hzz>0 else None,'skew_z':round(float(np.average(zz,weights=w)-z0),2),'r':r0,'z':z0}
out={}
for f in ('h066-maps-gap-10','h056-flat-gap-10','h056-flat-gap-9','h056-flat-gap-8.75','h066-maps-re300-gap-9'):
    d=json.load(open(os.path.join(EV,f+'.json'))); out[f]={}
    for t,M in sorted(d['maps'].items(),key=lambda kv:int(kv[0])):
        M=np.array(M); P=peaks(M)
        if len(P)<2: out[f][t]='one peak'; continue
        S=[shape(M,p) for p in P]; S.sort(key=lambda s:-s['r']); out[f][t]={'front':S[0],'rear':S[1]}
        print(f,t,'front',S[0],'rear',S[1])
json.dump(out,open(os.path.join(EV,'h107-tail.json'),'w'))

# v0+45 (same turn): the 64^3 maps above are taken at the crossing itself and the t = 0 control is not round there
# (spread 1.18 / 0.99, peak 0.94: a 2-cell core is barely resolved), so they cannot settle it. The new 128^3 maps (gap 19,
# t = 1250-1425, before and during the pass) can: the front ring's core in each, both measures.
d=json.load(open(os.path.join(EV,'h102-maps-128-gap-38.json'))); out['h102_front']={}
for t,M in sorted(d['maps'].items(),key=lambda kv:int(kv[0])):
    M=np.array(M); A=np.abs(M); r0,z0=np.unravel_index(A.argmax(),A.shape); s=shape(M,[int(r0),int(z0)]); out['h102_front'][str(int(t)/4)]=s
    print('128^3 gap 19, t',int(t)/4,'front core: spread aspect',s['spread_aspect'],'peak aspect',s['peak_aspect'],'skew',s['skew_z'])
json.dump(out,open(os.path.join(EV,'h107-tail.json'),'w'))
