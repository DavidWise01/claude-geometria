# Long games: do the four rules ever reduce to a SOLE survivor (the "1" of the brief)?
# 24 arrangements x SEEDS, up to TMAX steps on 96^2; a game ENDS when the board repeats a state with period <= 12
# (frozen ash, blinkers, small oscillators): after that nothing can change, so the final count is final.
# A game still changing at TMAX is reported as UNFINISHED (a glider loose on a torus can run forever).
import sys, json, itertools, hashlib, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 5; TMAX=int(sys.argv[2]) if len(sys.argv)>2 else 5000
rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; rows=[]; t0=time.time()
for p in itertools.permutations(range(1,5)):
    for sd in range(SEEDS):
        G=seed(96,p,np.random.default_rng(1000*sum(v*10**i for i,v in enumerate(p))+sd+500)); seen={}; end=None; period=None
        for t in range(TMAX+1):
            h=hashlib.blake2b(G.tobytes(),digest_size=12).digest()
            if h in seen and t-seen[h]<=12: end=t; period=t-seen[h]; break
            seen[h]=t
            if len(seen)>64: seen={k:v for k,v in seen.items() if v>t-20}
            G=step(G,rm)
        pop=[int((G==k).sum()) for k in range(1,5)]; alive=[NAMES[k] for k in range(4) if pop[k]>0]
        rows.append({'perm':p,'seed':sd,'end_t':end,'period':period,'pop':pop,'alive':alive})
summ={'games':len(rows),'finished':sum(r['end_t'] is not None for r in rows),'sole_survivor':sum(len(r['alive'])==1 for r in rows),
      'alive_count_hist':{n:sum(len(r['alive'])==n for r in rows) for n in range(5)},
      'end_t_median':float(np.median([r['end_t'] for r in rows if r['end_t'] is not None])) if any(r['end_t'] is not None for r in rows) else None,
      'end_t_max':max([r['end_t'] for r in rows if r['end_t'] is not None],default=None),
      'sole_by_rule':{n:sum(r['alive']==[n] for r in rows) for n in NAMES},'seconds':round(time.time()-t0,1)}
print(json.dumps(summ)); json.dump({'summary':summ,'rows':rows},open('automata/long_games.json','w'))
