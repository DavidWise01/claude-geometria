# Recommendation 2 (v0+15): is the dimension curve (sole survivors 0, 17, 0 of 48) a property of DIMENSION or of how
# the rules were MATCHED across dimensions? Three schemes, declared before any tournament was run:
#   fraction : v0+14's scheme (digit k covers neighbour fractions [(k-1/2)/8, (k+1/2)/8))
#   count    : the 2D digits used unchanged as raw counts (B3/S23 stays B3/S23 with 26 or 80 neighbours)
#   tuned    : fraction-matched, then every digit of every rule shifted by one shared integer delta per dimension,
#              delta in -4..4 chosen so the most rules SUSTAIN ALONE (a single-rule soup at density 0.375 keeps a
#              density in [0.02, 0.7] after 100 steps); ties go to the smaller |delta|. Chosen from solo soups only.
# Tournament per scheme and dimension exactly as automata/dims.py (same boards, seeds, 48 games, 300 steps).
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import RULES, NAMES; import dims
def shift(rule,delta,n): return tuple(tuple(sorted({m+delta for m in part if 0<=m+delta<=n})) for part in rule)
def scheme(name,d,delta=0):
    n=3**d-1
    if name=='count': return {k+1:RULES[nm] for k,nm in enumerate(NAMES)}
    fr=dims.rules_for(d); return fr if name=='fraction' else {k:shift(r,delta,n) for k,r in fr.items()}
def sustains(rule,d):
    N=dims.SIZES[d]; sh=[s for s in itertools.product((-1,0,1),repeat=d) if any(s)]; G=(np.random.default_rng(31).random((N,)*d)<0.375).astype(np.int8)
    for _ in range(100): G=dims.stepd(G,{1:rule,2:rule,3:rule,4:rule},sh)
    return 0.02<=G.mean()<=0.7
def tune(d):
    best=None; table={}
    for delta in range(-4,5):
        rm=scheme('tuned',d,delta); ns=int(sum(bool(sustains(rm[k],d)) for k in range(1,5))); table[delta]=ns
        key=(ns,-abs(delta),-delta)
        if best is None or key>best[0]: best=(key,delta)
    return best[1],table
def tournament(rm,d,T=300,SEEDS=2):
    N=dims.SIZES[d]; sh=[s for s in itertools.product((-1,0,1),repeat=d) if any(s)]; w={k:0 for k in ['none']+NAMES}; alive=[0]*5
    for p in itertools.permutations(range(1,5)):
        for sd in range(SEEDS):
            G=dims.seedd(d,N,p,np.random.default_rng(6000+sd*7+sum(v*10**i for i,v in enumerate(p))))
            for _ in range(T): G=dims.stepd(G,rm,sh)
            pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); w['none' if (m==0 or pop.count(m)>1) else NAMES[pop.index(m)]]+=1; alive[sum(x>0 for x in pop)]+=1
    return {'wins':w,'alive_hist':alive,'sole_survivor':alive[1]}
if __name__=='__main__':
    t0=time.time(); out={'fraction':{str(d):{'wins':v['wins'],'alive_hist':v['alive_hist'],'sole_survivor':v['sole_survivor']} for d,v in json.load(open('automata/dims.json'))['by_dim'].items()}}
    out['tuning']={}
    for d in (2,3,4):
        delta,table=tune(d); out['tuning'][str(d)]={'delta':delta,'rules_sustaining_by_delta':table}; print('tuned',d,'D delta',delta,table,flush=True)
    for name in ('count','tuned'):
        out[name]={}
        for d in (2,3,4):
            rm=scheme(name,d,out['tuning'][str(d)]['delta']) if name=='tuned' else scheme(name,d)
            if d==2 and rm==scheme('fraction',2): out[name]['2']=dict(out['fraction']['2'],same_rules_as_fraction=True); continue
            out[name][str(d)]=tournament(rm,d); print(name,d,'D',out[name][str(d)],flush=True)
    out['seconds']=round(time.time()-t0,1); json.dump(out,open('automata/matching.json','w'))
    print('SOLE SURVIVORS of 48:',{s:[out[s][str(d)]['sole_survivor'] for d in (2,3,4)] for s in ('fraction','count','tuned')})
