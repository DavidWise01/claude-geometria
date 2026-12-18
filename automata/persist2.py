# Recommendation 1 (v0+15): a persistence score that can rank (tombstone 94: "alive at each step" hit its 2400 ceiling).
# TIME TO EXTINCTION ON A CROWDED BOARD: the candidate holds one quadrant of a 64^2 torus; the other three are held by
# Day&Night (the rule that floods and holds a board). Score = mean step at which the candidate's last cell dies,
# capped at CAP, over 4 quadrant positions x 2 seeds. Gate before use: the known-bad B/S (no birth, no survival) must
# score 1, and Life and its 18 one-digit mutants must NOT all sit at the cap.
import sys, json, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
CAP=1000; DN=RULES['DayNight']
def fmt(r): return 'B'+''.join(map(str,r[0]))+'/S'+''.join(map(str,r[1]))
def flips(r): return [('B%d'%i,(tuple(sorted(set(r[0])^{i})),r[1])) for i in range(9)]+[('S%d'%i,(r[0],tuple(sorted(set(r[1])^{i})))) for i in range(9)]
def extinction(rule,seed0=0):
    tot=0
    for q in range(4):
        for s in range(2):
            p=[2,2,2,2]; p[q]=1; G=seed(64,p,np.random.default_rng(4400+q*10+s+seed0)); rm={1:rule,2:DN,3:DN,4:DN}; t_end=CAP
            for t in range(1,CAP+1):
                G=step(G,rm)
                if not (G==1).any(): t_end=t; break
            tot+=t_end
    return tot/8
if __name__=='__main__':
    t0=time.time(); bad=extinction(((),())); life=extinction(RULES['Life']); muts={n:extinction(r) for n,r in flips(RULES['Life'])}
    vals=list(muts.values())+[life]; gate={'known_bad_scores_1':bad==1.0,'not_all_at_cap':sum(v>=CAP for v in vals)<len(vals),'distinct_scores':len(set(vals))}
    print('known-bad B/S',bad,'| Life',life); print({k:v for k,v in sorted(muts.items(),key=lambda x:-x[1])}); print('GATE',gate,flush=True)
    assert gate['known_bad_scores_1'] and gate['not_all_at_cap'] and gate['distinct_scores']>=5,'the score cannot rank'
    lin=[]
    for L in range(3):
        rng=np.random.default_rng(910+L); champ=RULES['Life']; cs=life; hist=[fmt(champ)]; fits=[cs]
        for g in range(25):
            fl=flips(champ); cand=[fl[i][1] for i in rng.choice(len(fl),3,replace=False)]; sc=[extinction(c,seed0=1000*(g+1)) for c in cand]
            cs=extinction(champ,seed0=1000*(g+1)); b=int(np.argmax(sc))
            if sc[b]>cs: champ,cs=cand[b],sc[b]
            hist.append(fmt(champ)); fits.append(cs)
        lin.append({'chain':[hist[0]]+[x for i,x in enumerate(hist[1:],1) if x!=hist[i-1]],'final':hist[-1],'fitness_first':fits[0],'fitness_last':fits[-1]})
        print('lineage',L,'->',hist[-1],'| changes',len(lin[-1]['chain'])-1,'| score',fits[0],'->',fits[-1],flush=True)
    json.dump({'cap':CAP,'known_bad':bad,'life':life,'mutants':muts,'gate':gate,'lineages':lin,'seconds':round(time.time()-t0,1)},open('automata/persist2.json','w'))
