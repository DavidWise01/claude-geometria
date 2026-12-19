# The measurements behind instruments H002-H009 of the {brace[box(torroid)]} build. Each writes brace/evidence/hNNN-*.json.
# Run: python3 -I brace/tools/measure.py h002 [h004 ...]   (no argument: all)
import sys, os, json, re, itertools, subprocess, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
sys.path.insert(0,os.path.join(ROOT,'automata')); sys.path.insert(0,os.path.join(BR,'box','torroid'))
from engine import RULES, NAMES, step, counts, seed
import dims
def save(name,obj): json.dump(obj,open(os.path.join(EV,name),'w')); print(name,json.dumps(obj)[:900],flush=True)
def flips(r): return [('B%d'%i,(tuple(sorted(set(r[0])^{i})),r[1])) for i in range(9)]+[('S%d'%i,(r[0],tuple(sorted(set(r[1])^{i})))) for i in range(9)]
def board_of(key,M=14):
    G=np.zeros((M,M),np.int8)
    for p in key.split(';'): y,x=map(int,p.split(',')); G[4+y,4+x]=1
    return G
def h002():
    """refine self: each rule's still shapes (H001, up to symmetry) under each of its 18 one-digit flips: still kept or lost."""
    S=json.load(open(os.path.join(EV,'h001-selves4.json'))); out={}
    for n in NAMES:
        keys=S[n]['still_D4_keys']; row={}
        for f,r in flips(RULES[n]):
            rm={k:r for k in range(1,5)}; row[f]=sum(int(np.array_equal(step(board_of(k),rm),board_of(k))) for k in keys)
        unchanged=[f for f,v in row.items() if v==len(keys)]; out[n]={'still_shapes':len(keys),'kept_by_flip':row,'flips_keeping_all':unchanged,
            'flips_killing_all':[f for f,v in row.items() if v==0]}
    save('h002-refine.json',out)
def h003():
    """fine self: the gates, counted from the repo itself."""
    y=open(os.path.join(ROOT,'.github/workflows/problems.yml')).read(); lamps=re.findall(r'id: ([\w-]+), path: ([\w/.-]+) }',y)
    kb=[]
    for i,p in lamps:
        src=open(os.path.join(ROOT,p+'.py')).read(); kb.append([i,bool(re.search(r'known.?bad',src,re.I))])
    heads=sorted(f for f in os.listdir(os.path.join(ROOT,'tools')) if re.match(r'headless_.*\.js$',f))
    hk={f:len(re.findall(r'KNOWN-BAD',open(os.path.join(ROOT,'tools',f)).read())) for f in heads}
    graves=sorted(f for f in os.listdir(os.path.join(ROOT,'graveyard')) if f[:2].isdigit())
    save('h003-fine.json',{'lamps':len(lamps),'lamps_with_known_bad':sum(b for _,b in kb),'lamps_without':[i for i,b in kb if not b],
        'headless_pages':len(heads),'headless_known_bads':sum(hk.values()),'headless_by_file':hk,'tombstones':len(graves),'automata_tombstones':[g for g in graves if 91<=int(g.split('_')[0])<=101]})
def h004():
    """time of self: the 38 period-16 long games. At the loop, which species' sub-board carries the period?"""
    LA=json.load(open(os.path.join(ROOT,'automata/long_all.json'))); rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; rows=[]
    for r in LA['rows']:
        if r['period']!=16: continue
        p=tuple(r['perm']); G=seed(96,p,np.random.default_rng(1000*sum(v*10**i for i,v in enumerate(p))+r['seed']+500))
        for _ in range(r['loop_entered']): G=step(G,rm)
        states=[G]
        for _ in range(16): states.append(step(states[-1],rm))
        assert np.array_equal(states[0],states[16]),'not a period-16 loop'
        per={}; changing={}
        for k in range(1,5):
            sub=[(s==k) for s in states]; pk=next(t for t in range(1,17) if np.array_equal(sub[t],sub[0]))
            per[NAMES[k-1]]=pk; changing[NAMES[k-1]]=int(np.logical_or.reduce([sub[t]!=sub[0] for t in range(16)]).sum())
        rows.append({'perm':r['perm'],'seed':r['seed'],'species_period':per,'changing_cells':changing})
    carriers={}
    for r in rows:
        c=tuple(sorted(n for n,v in r['species_period'].items() if v==16)); carriers[str(c)]=carriers.get(str(c),0)+1
    save('h004-period16.json',{'games':len(rows),'carriers_of_period_16':carriers,'rows':rows})
def h006():
    """past, present, future: is the record append-only, per git history?"""
    def git(*a): return subprocess.run(['git','-C',ROOT]+list(a),capture_output=True,text=True).stdout
    commits=int(git('rev-list','--count','HEAD').strip())
    pages=sorted(f for f in os.listdir(os.path.join(ROOT,'docs')) if re.match(r'rev\d+-\d+\.html$',f))
    touched={p:len(git('log','--format=%h','--','docs/'+p).split()) for p in pages}
    graves=sorted(f for f in os.listdir(os.path.join(ROOT,'graveyard')) if f[:2].isdigit())
    gt={g:len(git('log','--format=%h','--','graveyard/'+g).split()) for g in graves}
    def churn(path):
        a=d=0
        for line in git('log','--numstat','--format=','--',path).splitlines():
            parts=line.split('\t')
            if len(parts)==3 and parts[0].isdigit(): a+=int(parts[0]); d+=int(parts[1])
        return {'lines_added':a,'lines_deleted':d}
    save('h006-append-only.json',{'commits':commits,'ocho_pages':len(pages),'pages_touched_once':sum(v==1 for v in touched.values()),'pages_touched_more':{k:v for k,v in touched.items() if v>1},
        'tombstones':len(graves),'tombstones_touched_once':sum(v==1 for v in gt.values()),'AUTOMATA.md':churn('AUTOMATA.md'),'WORKFLOW.ascii':churn('WORKFLOW.ascii'),'lean/Torus.lean':churn('lean/Torus.lean')})
def h007():
    """self to others: under the shared law, how many survivals and deaths are decided by OTHER species' cells?"""
    rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; owe={n:[0,0,0,0] for n in NAMES}  # [survived, survived only because of others, died, died only because of others]
    for p in list(itertools.permutations(range(1,5)))[:12]:
        G=dims.seedd(2,144,p,np.random.default_rng(6000+sum(v*10**i for i,v in enumerate(p))))
        for t in range(300):
            C=counts(G); tot=C[1:].sum(0); N=step(G,rm)
            for k in range(1,5):
                S=RULES[NAMES[k-1]][1]; me=(G==k); s_tot=np.isin(tot,S); s_own=np.isin(C[k],S)
                o=owe[NAMES[k-1]]; o[0]+=int((me&s_tot).sum()); o[1]+=int((me&s_tot&~s_own).sum()); o[2]+=int((me&~s_tot).sum()); o[3]+=int((me&~s_tot&s_own).sum())
            G=N
    save('h007-owed.json',{'games':12,'steps':300,'board':144,'by_rule':{n:{'survived':v[0],'survived_only_with_others':v[1],'died':v[2],'died_only_because_of_others':v[3]} for n,v in owe.items()}})
def h008():
    """receive, deceive (mirror), reflect: bitwise symmetries of the law on fresh boards, and the mirror null."""
    rm={k+1:RULES[n] for k,n in enumerate(NAMES)}; rng=np.random.default_rng(808); res={'mirror_lr':0,'transpose':0,'rotate180':0,'shift':0,'trials':40}
    for _ in range(40):
        G=rng.integers(0,5,(64,64)).astype(np.int8); G[rng.random((64,64))<0.5]=0; A=G
        for _ in range(20): A=step(A,rm)
        for name,f in (('mirror_lr',lambda X:X[:,::-1]),('transpose',lambda X:X.T),('rotate180',lambda X:X[::-1,::-1]),('shift',lambda X:np.roll(X,(17,29),(0,1)))):
            B=f(G).copy()
            for _ in range(20): B=step(B,rm)
            res[name]+=int(np.array_equal(B,f(A)))
    T=json.load(open(os.path.join(ROOT,'automata/tournament.json')))['summary']
    res['null_wins']=T['wins_null']; res['real_wins']=T['wins_real']
    save('h008-mirror.json',res)
def stepd_own(G,rm,sh):
    C=np.zeros((5,)+G.shape,np.int16)
    for s in sh:
        R=np.roll(G,s,tuple(range(G.ndim)))
        for k in range(1,5): C[k]+=(R==k)
    new=np.zeros_like(G); el=np.zeros((5,)+G.shape,bool)
    for k in range(1,5):
        B,S=rm[k]; new[(G==k)&np.isin(C[k],S)]=k; el[k]=(G==0)&(C[k]>0)&np.isin(C[k],B)
    n=el[1:].sum(0); arg=el[1:].argmax(0)+1; new[n==1]=arg[n==1]; return new
def h009():
    """others != not self, in 3D: the own-count variant on the 3-torus (fraction-matched rules), vs the law."""
    d=3; N=dims.SIZES[d]; rm=dims.rules_for(d); sh=[s for s in itertools.product((-1,0,1),repeat=d) if any(s)]; w={k:0 for k in ['none']+NAMES}; alive=[0]*5
    for p in itertools.permutations(range(1,5)):
        for sd in range(2):
            G=dims.seedd(d,N,p,np.random.default_rng(6000+sd*7+sum(v*10**i for i,v in enumerate(p))))
            for _ in range(300): G=stepd_own(G,rm,sh)
            pop=[int((G==k).sum()) for k in range(1,5)]; m=max(pop); w['none' if (m==0 or pop.count(m)>1) else NAMES[pop.index(m)]]+=1; alive[sum(x>0 for x in pop)]+=1
    O=json.load(open(os.path.join(BR,'box','torroid','others.json'))); L3=json.load(open(os.path.join(ROOT,'automata/dims.json')))['by_dim']['3']
    save('h009-others3d.json',{'2D':{'law':O['law']['wins'],'others_as_not_self':O['others_as_not_self']['wins']},'3D':{'law':L3['wins'],'law_alive':L3['alive_hist'],'others_as_not_self':w,'others_alive':alive},
        'complement_symmetric':O['complement_symmetric']})
if __name__=='__main__':
    todo=sys.argv[1:] or ['h002','h003','h004','h006','h007','h008','h009']
    for t in todo: t0=time.time(); globals()[t](); print(t,'seconds',round(time.time()-t0,1),flush=True)
