# {brace} `i` · sec 1 define self, sec 2 refine self, sec 3 fine self — for each rule ALONE, what is the smallest
# self that keeps? Every pattern inside a 3x3 box (511 non-empty), on a 12^2 torus, run 40 steps under one rule:
# STILL (unchanged after 1 step), OSCILLATOR (returns in place, period <= 30), or neither. Counted up to translation.
# The smallest still self per rule (fewest cells) is its "define self"; the count of distinct still/oscillating
# selves is the room it has to "refine"; a rule with NO small still self has nothing to "fine" down to.
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,os.path.join(ROOT,'automata')); from engine import RULES, NAMES, step; from shapes import canon
def selves(rule,M=12):
    rm={k:rule for k in range(1,5)}; still=set(); osc={}
    for code in range(1,512):
        G=np.zeros((M,M),np.int8)
        for b in range(9):
            if code>>b&1: G[5+b//3,5+b%3]=1
        pos0=G.copy(); X=step(G,rm)
        if np.array_equal(X,pos0): still.add(canon(np.argwhere(G==1),M)); continue
        for t in range(2,31):
            X=step(X,rm)
            if np.array_equal(X,pos0): osc.setdefault(canon(np.argwhere(G==1),M),t); break
    return still,osc
if __name__=='__main__':
    out={}
    for n in NAMES:
        s,o=selves(RULES[n]); sizes=sorted(len(x) for x in s)
        out[n]={'still_selves':len(s),'smallest_still_cells':sizes[0] if sizes else None,'still_sizes':sizes,
                'oscillating_selves':len(o),'periods':sorted(set(o.values()))}
        print(n,out[n],flush=True)
    json.dump(out,open(os.path.join(HERE,'self.json'),'w'))
