# Offline, not CI. A physical scale for SU(2) confinement on an 8^4 torus at beta = 2.3.
# Static potential from Wilson loops in (space, time) planes, time = axis 3:
#   V(R) = ln[ W(R,T) / W(R,T+1) ]  at the largest T with signal,
# spatial links APE-smeared (alpha = 0.5, 10 steps; projection back to SU(2) = normalising the quaternion)
# so the loop overlaps the ground-state flux tube; temporal links untouched.
# Fit V(R) = A + sigma R - B/R; force F = sigma + B/R^2; Sommer scale r0 from r0^2 F(r0) = 1.65.
# Physical units: r0 := 0.5 fm (a CONVENTION borrowed for QCD; SU(2) has no world to measure it in),
# so lattice spacing a = 0.5 fm / r0, and sqrt(sigma) in MeV = sqrt(sigma)/a * 197.327 MeV fm.
import numpy as np, sys
src=open(__file__.replace('offline/sommer_su2','yang-mills/wilson_su2')).read().split('# sanity of the algebra')[0]
sys.argv=['x','8']; g={'__file__':__file__}; exec(src,g)
qm,cj,sh,hot,heatbath,line,jack=g['qm'],g['cj'],g['sh'],g['hot'],g['heatbath'],g['line'],g['jack']
L=8; beta=2.3
def ape(U,alpha=0.5,n=10):
    S=[u.copy() for u in U]
    for _ in range(n):
        new=[]
        for i in range(3):
            A=np.zeros_like(S[i])
            for j in range(3):
                if j==i: continue
                A+=qm(qm(S[j],sh(S[i],j)),cj(sh(S[j],i)))
                b=sh(S[j],j,-1); A+=qm(qm(cj(b),sh(S[i],j,-1)),sh(b,i))
            X=S[i]+alpha*A; new.append(X/np.linalg.norm(X,axis=-1,keepdims=True))
        S=new+[S[3]]
    return S
def loops(U,Rmax,Tmax):
    S=ape(U); W=np.zeros((Rmax+1,Tmax+1))
    for i in range(3):
        for R in range(1,Rmax+1):
            Ls=line(S,i,R)
            for T in range(1,Tmax+1):
                Lt=line(U,3,T); w=qm(qm(Ls,sh(Lt,i,R)),qm(cj(sh(Ls,3,T)),cj(Lt))); W[R,T]+=w[...,0].mean()/3
    return W
# check APE keeps links in SU(2) and leaves a cold field cold
cold=[np.zeros((L,)*4+(4,)) for _ in range(4)]
for c in cold: c[...,0]=1
assert all(np.allclose(s_[...,0],1) for s_ in ape(cold)), 'APE on a cold field must stay cold'
U=hot()
for _ in range(100): U=heatbath(U,beta)
Ws=[]
for k in range(300):
    U=heatbath(U,beta); U=heatbath(U,beta)
    Ws.append(loops(U,4,4))
Ws=np.array(Ws)
import json
B20=np.array([b.mean(0) for b in np.array_split(Ws,20)])
json.dump({'bins':np.round(B20[:,1:5,1:5],6).tolist(),'note':'20 bins of 15 configs; W[R][T] for R,T=1..4; 8^4, beta 2.3, APE 0.5x10, seed 20261218'},open('/tmp/sommer_bins.json','w'))
def Vof(W,T): return np.array([np.log(W[R,T]/W[R,T+1]) for R in range(1,5)])
for T in (1,2,3):
    v,e=zip(*[jack(Ws,lambda W,R=R,T=T:np.log(W[R,T]/W[R,T+1]),nb=20) for R in range(1,5)])
    print(f'V(R) from T={T}->{T+1}:',[f'{a:.4f}+-{b:.4f}' for a,b in zip(v,e)])
T=3
def fit(W):
    V=Vof(W,T); R=np.arange(1,5); M=np.c_[np.ones(4),R,-1/R]; return np.linalg.lstsq(M,V,rcond=None)[0]
def r0f(W):
    A,s,B=fit(W); return np.sqrt((1.65-B)/s)
(A,s,B)=fit(Ws.mean(0)); _,es=jack(Ws,lambda W:fit(W)[1],nb=20); _,eB=jack(Ws,lambda W:fit(W)[2],nb=20)
r0,er0=jack(Ws,r0f,nb=20)
a_fm=0.5/r0; sq=np.sqrt(s)/a_fm*197.327; esq=sq*np.sqrt((es/(2*s))**2+(er0/r0)**2)
print(f'fit T={T}: A={A:.4f} sigma={s:.4f}+-{es:.4f} B={B:.4f}+-{eB:.4f}')
print(f'r0/a = {r0:.3f} +- {er0:.3f}   a = {a_fm:.4f} fm   sqrt(sigma) = {sq:.0f} +- {esq:.0f} MeV   (r0 := 0.5 fm, a convention)')
print(f'pure-string check: B (Coulomb) / (pi/12) = {B/(np.pi/12):.2f}   [a free string predicts B = pi/12 = 0.2618]')
