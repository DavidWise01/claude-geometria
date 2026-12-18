# Life vs HighLife alone: why does the rule with MORE births lose?
# (1) duel win rates over the 6 placements of two rules in four quadrants (2 each), and the Life-vs-Life null;
# (2) HighLife's extra births (6 neighbours, which Life cannot make): how many, how long they live, vs its 3-neighbour births;
# (3) CAUSAL: at sampled steps, delete just that step's extra births and run both boards 30 more steps; the difference
#     in each species' population is what those births did.
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *
N=96; T=600; SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 20
PLACE=sorted(set(itertools.permutations((1,1,2,2))))          # 6 placements
def rmap(a,b): return {1:RULES[a],2:RULES[b],3:RULES['Life'],4:RULES['Life']}
def duel(a,b):
    w=[0,0,0]
    for p in PLACE:
        for sd in range(SEEDS):
            G=seed(N,p,np.random.default_rng(7000+sd*13+hash(p)%997))
            for _ in range(T): G=step(G,rmap(a,b))
            n1,n2=int((G==1).sum()),int((G==2).sum()); w[0 if n1==n2 else (1 if n1>n2 else 2)]+=1
    return w
t0=time.time(); W=duel('Life','HighLife'); W0=duel('Life','Life'); print('duel Life vs HighLife (tie, Life, HighLife):',W,' null Life vs Life:',W0,round(time.time()-t0,1),'s')
# (2)+(3) instrumented games
rm=rmap('Life','HighLife'); life6=[]; life3=[]; cnt6=cnt3=0; cf=[]
for gi,p in enumerate(PLACE):
    for sd in range(4):
        G=seed(N,p,np.random.default_rng(9000+gi*31+sd)); born_t=np.full(G.shape,-1); born_kind=np.zeros(G.shape,np.int8)
        for t in range(T):
            C=counts(G); tot=C[1:].sum(0); new=step(G,rm)
            b6=(G==0)&(new==2)&(tot==6); b3=(G==0)&(new==2)&(tot==3); cnt6+=int(b6.sum()); cnt3+=int(b3.sum())
            died=(born_t>=0)&(new!=2)
            for kind,lst in ((6,life6),(3,life3)): lst+=list((t+1-born_t[died&(born_kind==kind)]).tolist())
            born_t[died]=-1; born_kind[died]=0
            born_t[b6]=t+1; born_kind[b6]=6; born_t[b3]=t+1; born_kind[b3]=3
            if t%15==0 and t<450 and b6.any():
                A=new.copy(); Bc=new.copy(); Bc[b6]=0
                for _ in range(30): A=step(A,rm); Bc=step(Bc,rm)
                cf.append([int(b6.sum()),int((A==2).sum()-(Bc==2).sum()),int((A==1).sum()-(Bc==1).sum())])
            G=new
cf=np.array(cf); l6=np.array(life6); l3=np.array(life3)
res={'duel_tie_life_high':W,'null_life_life':W0,'births_B6':cnt6,'births_B3':cnt3,'B6_share':round(cnt6/(cnt6+cnt3),4),
     'lifetime_B6_median':float(np.median(l6)),'lifetime_B3_median':float(np.median(l3)),'B6_die_in_1_step':round(float((l6==1).mean()),3),'B3_die_in_1_step':round(float((l3==1).mean()),3),
     'counterfactual_samples':len(cf),'per_B6_birth_dHighLife_after30':round(float(cf[:,1].sum()/cf[:,0].sum()),3),'per_B6_birth_dLife_after30':round(float(cf[:,2].sum()/cf[:,0].sum()),3),
     'samples_where_B6_hurt_HighLife':round(float((cf[:,1]<0).mean()),3),'seconds':round(time.time()-t0,1)}
print(json.dumps(res,indent=1)); json.dump(res,open('automata/duel.json','w'))
