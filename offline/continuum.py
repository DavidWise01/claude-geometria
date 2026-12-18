# Offline. Continuum check: r0*sqrt(sigma) at beta 2.3 (8^4), 2.4 (10^4), 2.5 (12^4) from the saved 20-bin Wilson loops.
# Cornell fit over R = 1..L/2; r0 from r0^2 F(r0) = 1.65, F = sigma + B/R^2; jackknife over 20 bins.
# Representative T: the largest extraction window whose r0*sqrt(sigma) error is below 0.01 (stated, AMBER choice).
import json, numpy as np
RUNS=[('offline/sommer_bins_8x4.json',8,2.3),('offline/sommer_bins_10x4_b2.4.json',10,2.4),('offline/sommer_bins_12x4_b2.5.json',12,2.5)]
def jk(B,f):
    nb=len(B); full=f(B.mean(0)); js=np.array([f(np.delete(B,i,0).mean(0)) for i in range(nb)]); return float(full),float(np.sqrt((nb-1)*np.mean((js-js.mean())**2)))
pred=float(np.sqrt(1.65-np.pi/12)); rows=[]
for p,L,beta in RUNS:
    B=np.array(json.load(open(p))['bins']); H=B.shape[1]
    def cornell(W,T): v=np.log(W[:,T-1]/W[:,T]); R=np.arange(1,H+1); return np.linalg.lstsq(np.c_[np.ones(H),R,-1/R],v,rcond=None)[0]
    best=None
    for T in range(1,H):
        r0=jk(B,lambda W:np.sqrt((1.65-cornell(W,T)[2])/cornell(W,T)[1])); x=jk(B,lambda W:np.sqrt((1.65-cornell(W,T)[2])/cornell(W,T)[1])*np.sqrt(cornell(W,T)[1]))
        s=jk(B,lambda W:cornell(W,T)[1]); print(f'beta {beta} L {L} T {T}->{T+1}: sigma a^2 {s[0]:.4f}+-{s[1]:.4f}  r0/a {r0[0]:.3f}+-{r0[1]:.3f}  r0*sqrt(sigma) {x[0]:.4f}+-{x[1]:.4f}')
        if x[1]<0.01: best=(T,r0,x,s)
    rows.append([beta,L,best[0],best[1][0],best[1][1],best[2][0],best[2][1],best[3][0],best[3][1]])
print('\nREPRESENTATIVE (largest T with error < 0.01):')
for r in rows: print(f'  beta {r[0]} L {r[1]} T {r[2]}: r0/a {r[3]:.3f}+-{r[4]:.3f}  r0*sqrt(sigma) {r[5]:.4f}+-{r[6]:.4f}')
x=np.array([1/r[3]**2 for r in rows]); y=np.array([r[5] for r in rows]); w=np.array([1/r[6]**2 for r in rows])
A=np.c_[np.ones(3),x]; cov=np.linalg.inv(A.T@(A*w[:,None])); c=cov@(A.T@(w*y))
print(f'continuum (linear in (a/r0)^2): r0*sqrt(sigma) = {c[0]:.4f} +- {np.sqrt(cov[0,0]):.4f}; slope {c[1]:.3f}')
print(f'spread across the three spacings: {y.max()-y.min():.4f} ({100*(y.max()-y.min())/y.mean():.2f}%)')
print(f'string prediction sqrt(1.65 - pi/12) = {pred:.4f}; continuum value is {100*(c[0]-pred)/pred:+.2f}% from it')
print(f'with r0 := 0.5 fm (a convention): sqrt(sigma) = {c[0]/0.5*197.327:.0f} +- {np.sqrt(cov[0,0])/0.5*197.327:.0f} MeV')
json.dump({'rows':rows,'continuum':[float(c[0]),float(np.sqrt(cov[0,0]))],'pred':pred},open('offline/continuum.json','w'))
