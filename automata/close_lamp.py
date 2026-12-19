# v0+17 CI lamp ca-close: the closing instruments, checked exactly, with known-bads.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import RULES, step; import persist4, dims
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
B=np.zeros((12,12),np.int8); B[5,4:7]=1
def run(G,rule,n):
    rm={k:rule for k in range(1,5)}
    for _ in range(n): G=step(G,rm)
    return G
check(all(np.array_equal(run(B,RULES['Life'],t),run(B,RULES['HighLife'],t)) for t in range(1,5)),'a blinker is identical under Life and HighLife')
check(np.array_equal(run(B,RULES['Life'],2),B),'a blinker returns after 2 steps')
check(not np.array_equal(run(B,((2,3,6),(2,3)),1),run(B,RULES['HighLife'],1)),'KNOWN-BAD: a HighLife that births on 2 changes the blinker')
check(persist4.score(((),()),'mixed')==1.0 and persist4.score(((),()),'quadrant')==1.0,'KNOWN-BAD rule B/S scores 1 in both v4 arenas')
b=dims.rules_for(2); check((b[3][0],b[1][1])==((3,6,7,8),(2,3)) and (b[1][0],b[3][1])==((3,),(3,4,6,7,8)),'the 2D cut, digit for digit')
print({'assertions':n_})
