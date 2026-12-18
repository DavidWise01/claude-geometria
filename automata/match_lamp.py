# v0+15 CI lamp ca-match: the instruments behind the four follow-ups, checked exactly, each with a known-bad.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import RULES, NAMES, step
import dims, matching, long_all, persist2
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
L=RULES['Life']; rm={k:L for k in range(1,5)}
G=np.zeros((16,16),np.int8); G[[0,1,2,2,2],[1,2,0,1,2]]=1
check(long_all.run(G.copy(),rm,tmax=200)[1]==64,'loop-finder: a glider on a 16-torus has period 4 x 16 = 64')
check(long_all.run(G.copy(),rm,tmax=200,win=12)[1] is None,'KNOWN-BAD: the old 12-step window misses that loop')
B=np.zeros((16,16),np.int8); B[5,4:7]=1
check(long_all.run(B,rm,tmax=20)[1]==2,'loop-finder: a blinker has period 2')
check(persist2.extinction(((),()))==1.0,'KNOWN-BAD rule B/S dies on step 1 of the crowded board: score 1')
check(matching.scheme('count',3)[1]==L and matching.scheme('count',4)[2]==RULES['HighLife'],'count matching keeps the 2D digits')
check(matching.scheme('tuned',3,0)==matching.scheme('fraction',3),'tuned with delta 0 is exactly fraction matching')
check(matching.shift(((0,1),(25,26)),-1,26)==((0,),(24,25)) and matching.shift(((26,),()),1,26)==((),()),'shift drops counts outside 0..n')
check(all(matching.scheme('fraction',2)[k+1]==RULES[n] for k,n in enumerate(NAMES)),'all schemes agree in 2D (fraction = original)')
print({'assertions':n_})
