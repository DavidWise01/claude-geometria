# Recommendation 4 (v0+15): all 120 long games again, same seeds as automata/long_games.py, with a loop-finder whose
# window is 1000 steps instead of 12 (tombstone 93: the 12-step window missed periods 16 and 384).
# A game ENDS at the first repeated whole-board state; its period and when it first entered the loop are recorded.
import sys, json, itertools, hashlib, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
TMAX=int(sys.argv[1]) if len(sys.argv)>1 else 8000; WIN=1000
def run(G,rm,tmax=TMAX,win=WIN):
    seen={}
    for t in range(tmax+1):
        h=hashlib.blake2b(G.tobytes(),digest_size=12).digest()
        if h in seen and t-seen[h]<=win: return t,t-seen[h],G
        seen[h]=t
        if t%2000==0: seen={k:v for k,v in seen.items() if v>t-win-1}
        G=step(G,rm)
    return None,None,G
if __name__=='__main__':
    rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; rows=[]; t0=time.time()
    for p in itertools.permutations(range(1,5)):
        for sd in range(5):
            G=seed(96,p,np.random.default_rng(1000*sum(v*10**i for i,v in enumerate(p))+sd+500)); end,per,G=run(G,rm)
            pop=[int((G==k).sum()) for k in range(1,5)]; rows.append({'perm':p,'seed':sd,'end_t':end,'period':per,'loop_entered':None if end is None else end-per,'pop':pop,'alive':[NAMES[k] for k in range(4) if pop[k]]})
            print('.',end='',flush=True)
    ph={}
    for r in rows: ph[str(r['period'])]=ph.get(str(r['period']),0)+1
    summ={'games':len(rows),'ended':sum(r['end_t'] is not None for r in rows),'period_hist':ph,'sole_survivor':sum(len(r['alive'])==1 for r in rows),
          'sole_by_rule':{n:sum(r['alive']==[n] for r in rows) for n in NAMES},'alive_count_hist':[sum(len(r['alive'])==k for r in rows) for k in range(5)],
          'loop_entered_median':float(np.median([r['loop_entered'] for r in rows if r['end_t'] is not None])),'loop_entered_max':max(r['loop_entered'] for r in rows if r['end_t'] is not None),
          'seconds':round(time.time()-t0,1)}
    print('\n'+json.dumps(summ)); json.dump({'summary':summ,'rows':rows},open('automata/long_all.json','w'))
