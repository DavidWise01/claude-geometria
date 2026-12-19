# v0+18 CI lamp ca-reopen: the blinker finder, the crowd count and the B3/S234 still life, exactly, with a known-bad.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import step; from shapes import components
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
def blinkers(G,k):
    out=[]
    for c in components(G==k):
        if len(c)==3 and (len(set(c[:,0]))==1 or len(set(c[:,1]))==1): out.append(c)
    return out
def any3(G,k): return [c for c in components(G==k) if len(c)==3]
G=np.zeros((16,16),np.int8); G[2,2:5]=1; G[9:12,9]=1; G[9,2:4]=1; G[10,2]=1; G[4,3:5]=2
check(len(blinkers(G,1))==2,'the finder sees the horizontal and the vertical blinker and not the L')
check(len(any3(G,1))==3,'KNOWN-BAD: a finder that takes any 3 cells counts the L as well')
live=G>0; cs=[]
for c in blinkers(G,1):
    cy,cx=sorted(c.tolist())[1]; cs.append(int(np.roll(np.roll(live,3-cy,0),3-cx,1)[:7,:7].sum())-3)
check(sorted(cs)==[0,2],'crowd counts: 0 for the lone blinker, 2 for the one with two cells two rows below')
B=np.zeros((12,12),np.int8); B[5:7,5:7]=1; X=B
for _ in range(5): X=step(X,{k:((3,),(2,3,4)) for k in range(1,5)})
check(np.array_equal(X,B),'a block is still under B3/S234')
print({'assertions':n_})
