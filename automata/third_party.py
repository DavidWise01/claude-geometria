# The 4-way paradox is not a duel effect (head to head Life 66 : HighLife 54, same as Life vs Life). So: which THIRD rule
# makes HighLife fall behind Life? Games with Life (1), HighLife (2) and two quadrants of one other rule X (3),
# every placement of the multiset {1,2,3,3} (12), SEEDS each; score = who of Life/HighLife ends with more cells.
# Control: X = Life itself (then it is Life, HighLife and two more Lifes).
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
# ABLATION (v0+13): the third party with the 6 removed from its births. If HighLife's deficit vanishes, the shared
# 6-neighbour birth is the mechanism.
RULES=dict(RULES); RULES['DayNight-no6']=((3,7,8),(3,4,6,7,8)); RULES['Morley-no6']=((3,8),(2,4,5)); RULES['EMPTY']=RULES['Life']   # rule unused: no cells
SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 10; out={}; t0=time.time()
for X in (sys.argv[2].split(',') if len(sys.argv)>2 else ('DayNight','Morley','Life')):
    rm={1:RULES['Life'],2:RULES['HighLife'],3:RULES[X],4:RULES[X]}; w=[0,0,0]; xsum=0
    for p in sorted(set(itertools.permutations((1,2,3,3)))):
        for sd in range(SEEDS):
            G=seed(96,p,np.random.default_rng(3100+sd*17+sum(v*10**i for i,v in enumerate(p))))
            if X=='EMPTY': G[G==3]=0      # the two third-party quadrants left empty: open space, no opponent
            for _ in range(600): G=step(G,rm)
            a,b=int((G==1).sum()),int((G==2).sum()); w[0 if a==b else (1 if a>b else 2)]+=1; xsum+=int((G==3).sum())
    out[X]={'tie_life_high':w,'third_party_cells_mean':round(xsum/(12*SEEDS),1)}
    print(X,out[X],round(time.time()-t0,1),'s',flush=True)
import os
prev=json.load(open('automata/third_party.json')) if os.path.exists('automata/third_party.json') else {}
prev.update(out); json.dump(prev,open('automata/third_party.json','w'))
