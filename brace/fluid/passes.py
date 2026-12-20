# Pass-through counting, shared by rings_run.py and the post-processors.
# A pass: the axial separation dZ changes sign between the NEAREST NON-ZERO samples on either side, with both rings
# present at both. The runner's first counter compared neighbouring samples only, so a flip through an exact 0 sample
# (which is how every real pass was sampled) was never counted: tombstone 108.
sgn=lambda x:(x>0)-(x<0)   # pure Python: the page-rebuild gate runs without numpy
def threads(t,dZ,two):
    idx=[i for i,z in enumerate(dZ) if z is not None and z!=0]; out=[]   # None: a refused position (v0+31)
    for a,b in zip(idx[:-1],idx[1:]):
        if sgn(dZ[a])!=sgn(dZ[b]) and two[a] and two[b]: out.append([int(t[a]),int(t[b])])
    return out
def old_counter(dZ,two):   # kept for the known-bad check only
    return sum(1 for i in range(1,len(dZ)) if sgn(dZ[i])!=sgn(dZ[i-1]) and two[i] and two[i-1] and sgn(dZ[i])!=0 and sgn(dZ[i-1])!=0)

# v0+31: refuse positions once a ring has been gone for K samples in a row. After that the tracker may hand back a
# re-found peak anywhere, and unwrapped z positions wander round the periodic box (H047's first penetration pass read
# 133.7 cells). From the first sample of such a run on, every position is None, so no later analysis can read it.
def refuse_from(two,K=3):
    for i in range(len(two)-K+1):
        if not any(two[i:i+K]): return i
    return len(two)
def refused(values,stop):
    return [v if i<stop else None for i,v in enumerate(values)]

# v0+32: the verdict is whether the ring CENTRES cross (sub-cell dZc), not whether the whole-cell peaks swap. H051 and
# H053 found the peak cells swapping with the centres short of each other (core 2 gaps 9-9.75, core 2.5 gaps 10-11).
def crossings(t,dZc,two):
    return threads(t,dZc,two)
