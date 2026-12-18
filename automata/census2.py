# Recommendation 3 (v0+15): census AT THE MOMENT HighLife loses ground, not at step 600.
# Same arena and seeds as automata/census.py. Per game: HighLife's cells in the originally-empty quadrants every 10
# steps; t_peak = the step of its maximum. At t_peak: classify every component (both rules) lying in the empty
# quadrants (same classifier). Then FATE: every cell HighLife held in the empty quadrants at t_peak, looked at again
# 150 steps later: still HighLife, now Life, or empty. NULL: the same question for Life's cells at the same step. That separates "overrun by Life" from "decays on its own".
import sys, json, itertools, time, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from shapes import components; from census import classify
SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 10; N=96; LAG=150
if __name__=='__main__':
    t0=time.time(); cen={'Life':{},'HighLife':{}}; fate={'HighLife':0,'Life':0,'empty':0}; lfate={'HighLife':0,'Life':0,'empty':0}; peaks=[]; games=0
    for p in sorted(set(itertools.permutations((1,2,3,3)))):
        empty=np.zeros((N,N),bool); h=N//2
        for q,(y0,x0) in enumerate(((0,0),(0,h),(h,0),(h,h))):
            if p[q]==3: empty[y0:y0+h,x0:x0+h]=True
        rm={1:RULES['Life'],2:RULES['HighLife'],3:RULES['Life'],4:RULES['Life']}
        for sd in range(SEEDS):
            G=seed(N,p,np.random.default_rng(3100+sd*17+sum(v*10**i for i,v in enumerate(p)))); G[G==3]=0; snaps={}
            for t in range(601):
                if t%10==0: snaps[t]=G.copy()
                if t<600: G=step(G,rm)
            inv={t:int(((S==2)&empty).sum()) for t,S in snaps.items()}; tp=max(inv,key=lambda t:(inv[t],-t))
            if tp+LAG>600: tp=600-LAG
            peaks.append(tp); S=snaps[tp]
            for k,name in ((1,'Life'),(2,'HighLife')):
                for c in components((S==k)&empty):
                    cl=classify(c,RULES[name]); cen[name][cl]=cen[name].get(cl,0)+len(c)
            held=(S==2)&empty; L=snaps[tp+LAG]
            fate['HighLife']+=int((held&(L==2)).sum()); fate['Life']+=int((held&(L==1)).sum()); fate['empty']+=int((held&(L==0)).sum())
            for k,nm in ((2,'HighLife'),(1,'Life'),(0,'empty')): lfate[nm]+=int(((S==1)&empty&(L==k)).sum())
            games+=1
    res={'games':games,'lag':LAG,'t_peak_median':float(np.median(peaks)),'t_peak_hist':np.histogram(peaks,bins=[0,100,200,300,400,451])[0].tolist(),
         'census_cells_at_peak':cen,'fate_of_highlife_cells':fate,'null_fate_of_life_cells':lfate,'seconds':round(time.time()-t0,1)}
    print(json.dumps(res,indent=1)); json.dump(res,open('automata/census2.json','w'))
