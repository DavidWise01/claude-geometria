# Pass-through counting, shared by rings_run.py and the post-processors.
# A pass: the axial separation dZ changes sign between the NEAREST NON-ZERO samples on either side, with both rings
# present at both. The runner's first counter compared neighbouring samples only, so a flip through an exact 0 sample
# (which is how every real pass was sampled) was never counted: tombstone 108.
import numpy as np
def threads(t,dZ,two):
    idx=[i for i,z in enumerate(dZ) if z!=0]; out=[]
    for a,b in zip(idx[:-1],idx[1:]):
        if np.sign(dZ[a])!=np.sign(dZ[b]) and two[a] and two[b]: out.append([int(t[a]),int(t[b])])
    return out
def old_counter(dZ,two):   # kept for the known-bad check only
    dZ=np.asarray(dZ); two=np.asarray(two)
    return int(np.sum((np.sign(dZ[1:])!=np.sign(dZ[:-1]))&two[1:]&two[:-1]&(np.sign(dZ[1:])!=0)&(np.sign(dZ[:-1])!=0)))
