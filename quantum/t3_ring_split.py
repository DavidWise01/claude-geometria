# v0+8. The ring pinches and splits: self-reconnection of the superfluid ring on T^3.
# Same run as t3_ring_shape.py (fast path). Between t = 42 and 56, sampled every 0.5:
# the ring (one flux-0 object) becomes TWO flux-0 objects of equal size, then ONE again.
# Measured at 64^3 here; the same times (47.0 split, 53.0 rejoin) at 128^3 offline
# (offline/ring_split_128.txt). Not a tracker artefact: each half conserves its flux through
# every slice, and the halves are equal to within 10% at every sample.
import sys, json
sys.argv=[sys.argv[0],'64','1']
src=open(__file__.replace('t3_ring_split','t3_ring_shape')).read().split("O=objects(windings(psi)); check(")[0]
g={'__file__':__file__.replace('t3_ring_split','t3_ring_shape')}; exec(src,g)
psi=g['psi']; kin,nl,half,full,dt=g['kin'],g['nl'],g['half'],g['full'],g['dt']; nxt=half; n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
rows=[]; frames={}
for s in range(1,int(round(56/dt))+1):
    psi=nl(kin(psi,nxt)); nxt=full; t=round(s*dt,2)
    if t>=42 and s%25==0:
        psi=kin(psi,half); nxt=half
        O=g['objects'](g['windings'](psi)); rs=[o for o in O if o['flux'][0]==0]
        for o in O: check(len(set(o['flux']))==1,'every object: same flux through every z-slice')
        check(all(o['flux'][0]==0 for o in O),'no wrapping lines left, only rings')
        rows.append([t,len(rs),sorted(len(o['pts']) for o in rs)])
        if t in (44.0,46.5,47.0,50.0,53.0,55.0): frames[str(t)]=[[[round(float(v),2) for v in p] for p in o['pts']] for o in rs]
split=[r[0] for r in rows if r[1]==2]; t_split=split[0] if split else None; t_join=next((r[0] for r in rows if t_split and r[0]>t_split and r[1]==1),None)
check(t_split is not None,'the ring splits into two')
check(all(r[1]==1 for r in rows if r[0]<t_split),'one ring before the split')
check(all(r[1]==2 for r in rows if t_split<=r[0]<t_join),'two rings throughout the split window')
check(all(abs(r[2][0]-r[2][1])<=0.1*max(r[2]) for r in rows if r[1]==2),'the two halves are equal in size (within 10%) at every sample')
check(t_join is not None and all(r[1]==1 for r in rows if r[0]>=t_join),'the halves rejoin into one ring and stay one')
res={'assertions':n_,'grid':'64^3','split_t':t_split,'rejoin_t':t_join,'halves_equal_within':'10%'}
print(res); json.dump({'rows':rows,'frames':frames},open('/tmp/split64.json','w'))
# v0+20 (appended): the planted bad input this lamp lacked (found by brace/tools/measure.py h003).
bad=[list(r) for r in rows]; i=next(j for j,r in enumerate(bad) if t_split<=r[0]<t_join); bad[i][1]=1
check(not all(r[1]==2 for r in bad if t_split<=r[0]<t_join),'KNOWN-BAD: one sample showing a single ring inside the split window is caught')
print({'known_bad':'a one-ring sample inside the split window is caught'})
