# v0+14 CI lamp: the instruments behind the census and the dimension sweep, checked exactly.
import sys, itertools, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import RULES, NAMES; from shapes import components, canon
from scipy import ndimage; from census import classify; import dims
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
check(dims.rules_for(2)=={k+1:RULES[nm] for k,nm in enumerate(NAMES)},'2D matched rules are exactly the original rules')
check(dims.scale((3,),26)==(9,10,11) and dims.scale((3,),80)==tuple(range(25,35)),'Life\'s B3 band: 9-11 of 26, 25-34 of 80')
N=16; G=np.zeros((N,N),bool); G[[0,0,N-1,N-1],[0,N-1,0,N-1]]=True
check(len(components(G))==1,'a block straddling the corner is ONE seam-joined component')
check(ndimage.label(G,structure=np.ones((3,3),int))[1]==4,'KNOWN-BAD: an ordinary labeller splits it into four, and the test sees it')
L=RULES['Life']
check(classify(np.array([(0,1),(1,2),(2,0),(2,1),(2,2)]),L)=='ship','classifier: glider is a ship')
check(classify(np.array([(0,0),(0,1),(1,0),(1,1)]),L)=='still','classifier: block is still')
check(classify(np.array([(0,0),(0,1),(0,2)]),L)=='oscillator','classifier: blinker is an oscillator')
check(classify(np.array([(0,0)]),L)=='dies','classifier: a lone cell dies')
for d,Nd in ((3,8),(4,6)):
    rm=dims.rules_for(d); sh=[s for s in itertools.product((-1,0,1),repeat=d) if any(s)]
    g=dims.seedd(d,Nd,(1,2,3,4),np.random.default_rng(3)); A=g.copy(); B=np.roll(g,Nd//2,1)
    for _ in range(8): A=dims.stepd(A,rm,sh); B=dims.stepd(B,rm,sh)
    check(np.array_equal(np.roll(A,Nd//2,1),B),f'{d}-torus: shift commutes with the matched-rule law, bitwise')
print({'assertions':n_})
