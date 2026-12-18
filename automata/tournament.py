# The 4 x 3 x 2 x 1 tournament: every one of the 4! = 24 assignments of the four rules to the four quadrants,
# SEEDS random fields each, T steps. Winner = largest population at T (ties: no winner); also counts sole survivors.
# NULL: all four species run the SAME rule (Life); a fair arena must give each label ~25% of wins.
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 96; SEEDS=int(sys.argv[2]) if len(sys.argv)>2 else 20; T=int(sys.argv[3]) if len(sys.argv)>3 else 600
def tourney(rule_of_label):
    rows=[]
    for p in itertools.permutations(range(1,5)):
        rm={k:rule_of_label[k] for k in range(1,5)}
        for sd in range(SEEDS):
            G,h=run(N,p,rm,1000*sum(v*10**i for i,v in enumerate(p))+sd,T,T)
            pop=h[-1].tolist(); m=max(pop); win=[k+1 for k in range(4) if pop[k]==m]
            rows.append({'perm':p,'seed':sd,'pop':pop,'winner':win[0] if (len(win)==1 and m>0) else 0,'sole':(sum(x>0 for x in pop)==1)})
    return rows
if __name__=='__main__':
    t0=time.time()
    real=tourney({k+1:RULES[n] for k,n in enumerate(NAMES)})
    null=tourney({k:RULES['Life'] for k in range(1,5)})
    def tally(rows): return [sum(r['winner']==k for r in rows) for k in range(5)]
    tr,tn=tally(real),tally(null)
    # diagonal-pair classes: on a 2x2 quad torus each quad touches two others along edges and one only at corners
    def cls(p): return tuple(sorted([tuple(sorted((p[0],p[3]))),tuple(sorted((p[1],p[2])))]))
    classes={}
    for r in real: classes.setdefault(str(cls(r['perm'])),[0]*5)[r['winner']]+=1
    out={'N':N,'seeds':SEEDS,'T':T,'runs':len(real),'wins_real':dict(zip(['none']+NAMES,tr)),'wins_null':dict(zip(['none','L1','L2','L3','L4'],tn)),
         'sole_survivor_real':sum(r['sole'] for r in real),'sole_survivor_null':sum(r['sole'] for r in null),'by_diagonal_class':classes,'seconds':round(time.time()-t0,1)}
    print(json.dumps(out,indent=1)); json.dump({'summary':out,'real':real,'null':null},open('automata/tournament.json','w'))
