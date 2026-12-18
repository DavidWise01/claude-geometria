# Offline. Continuum check of the SU(2) string scale: r0/a and sigma a^2 at several beta, and the
# dimensionless r0*sqrt(sigma), which must NOT change as the lattice gets finer if the scale is physics.
# Usage: python3 sommer_scan.py L beta nconf  (loops up to R,T = L/2; APE 0.5 x 10 on spatial links)
# Two extractions of r0: (A) Cornell fit A + sigma R - B/R over R = 2..L/2 (R = 1 dropped: lattice cutoff);
# (B) local force F(R - 1/2) = V(R) - V(R-1), r^2 F(r) = 1.65 solved by linear interpolation between R.
import numpy as np, sys, json, time
L=int(sys.argv[1]); beta=float(sys.argv[2]); nconf=int(sys.argv[3])
src=open(__file__.replace('offline/sommer_scan','yang-mills/wilson_su2')).read().split('# sanity of the algebra')[0]
sys.argv=['x',str(L)]; g={'__file__':__file__}; exec(src,g)
qm,cj,sh,hot,heatbath,line,jack=g['qm'],g['cj'],g['sh'],g['hot'],g['heatbath'],g['line'],g['jack']
H=L//2
def ape(U,alpha=0.5,n=10):
    S=[u.copy() for u in U]
    for _ in range(n):
        new=[]
        for i in range(3):
            A=np.zeros_like(S[i])
            for j in range(3):
                if j==i: continue
                A+=qm(qm(S[j],sh(S[i],j)),cj(sh(S[j],i))); b=sh(S[j],j,-1); A+=qm(qm(cj(b),sh(S[i],j,-1)),sh(b,i))
            X=S[i]+alpha*A; new.append(X/np.linalg.norm(X,axis=-1,keepdims=True))
        S=new+[S[3]]
    return S
def loops(U):
    S=ape(U); W=np.zeros((H,H)); Lt=[line(U,3,T) for T in range(1,H+1)]
    for i in range(3):
        for R in range(1,H+1):
            Ls=line(S,i,R)
            for T in range(1,H+1):
                w=qm(qm(Ls,sh(Lt[T-1],i,R)),qm(cj(sh(Ls,3,T)),cj(Lt[T-1]))); W[R-1,T-1]+=w[...,0].mean()/3
    return W
t0=time.time(); U=hot()
for _ in range(150): U=heatbath(U,beta)
Ws=[]
for k in range(nconf):
    U=heatbath(U,beta); U=heatbath(U,beta); Ws.append(loops(U))
Ws=np.array(Ws); B20=np.array([b.mean(0) for b in np.array_split(Ws,20)])
json.dump({'L':L,'beta':beta,'nconf':nconf,'bins':np.round(B20,7).tolist(),'seconds':round(time.time()-t0,1)},open(f'offline/sommer_bins_{L}x4_b{beta}.json','w'))
print(f'L={L} beta={beta} nconf={nconf} done in {time.time()-t0:.1f} s')
