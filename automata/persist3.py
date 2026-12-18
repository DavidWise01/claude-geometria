# Recommendation 1 (v0+16): break the tie at the top of the crowded-board persistence score (v0+15: Life and 10 of its
# 18 mutants sat at the 1000-step cap, so evolution never moved). Same arena as automata/persist2.py.
# Score = mean over 8 games of: extinction step, or, for a rule still alive at the cap, CAP + its live cells at the cap
# (cells held while surrounded by Day&Night). Gate: B/S scores 1; no more than 2 rules tie at the top.
import sys, json, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from persist2 import CAP, DN, fmt, flips
def score(rule,seed0=0):
    tot=0
    for q in range(4):
        for s in range(2):
            p=[2,2,2,2]; p[q]=1; G=seed(64,p,np.random.default_rng(4400+q*10+s+seed0)); rm={1:rule,2:DN,3:DN,4:DN}; v=None
            for t in range(1,CAP+1):
                G=step(G,rm)
                if not (G==1).any(): v=t; break
            tot+=v if v is not None else CAP+int((G==1).sum())
    return tot/8
if __name__=='__main__':
    t0=time.time(); bad=score(((),())); life=score(RULES['Life']); muts={n:score(r) for n,r in flips(RULES['Life'])}
    vals=sorted(list(muts.values())+[life],reverse=True); gate={'known_bad_scores_1':bad==1.0,'top_tie_size':vals.count(vals[0]),'distinct':len(set(vals))}
    print('B/S',bad,'| Life',life); print({k:v for k,v in sorted(muts.items(),key=lambda x:-x[1])}); print('GATE',gate,flush=True)
    assert gate['known_bad_scores_1'] and gate['top_tie_size']<=2,'the score still ties at the top'
    lin=[]
    for L in range(3):
        rng=np.random.default_rng(920+L); champ=RULES['Life']; hist=[fmt(champ)]; fits=[]
        for g in range(20):
            fl=flips(champ); cand=[fl[i][1] for i in rng.choice(len(fl),3,replace=False)]; sd=1000*(g+1)
            cs=score(champ,sd); sc=[score(c,sd) for c in cand]; b=int(np.argmax(sc))
            if sc[b]>cs: champ,cs=cand[b],sc[b]
            hist.append(fmt(champ)); fits.append(cs)
        lin.append({'chain':[hist[0]]+[x for i,x in enumerate(hist[1:],1) if x!=hist[i-1]],'final':hist[-1],'fitness_first':fits[0],'fitness_last':fits[-1]})
        print('lineage',L,'->',hist[-1],'| chain',' > '.join(lin[-1]['chain']),'|',fits[0],'->',fits[-1],flush=True)
    json.dump({'cap':CAP,'known_bad':bad,'life':life,'mutants':muts,'gate':gate,'lineages':lin,'seconds':round(time.time()-t0,1)},open('automata/persist3.json','w'))
