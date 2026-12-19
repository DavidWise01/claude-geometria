# Pass-through counting, shared by rings_run.py and the post-processors.
# A pass: the axial separation dZ changes sign between the NEAREST NON-ZERO samples on either side, with both rings
# present at both. The runner's first counter compared neighbouring samples only, so a flip through an exact 0 sample
# (which is how every real pass was sampled) was never counted: tombstone 108.
sgn=lambda x:(x>0)-(x<0)   # pure Python: the page-rebuild gate runs without numpy
def threads(t,dZ,two):
    idx=[i for i,z in enumerate(dZ) if z!=0]; out=[]
    for a,b in zip(idx[:-1],idx[1:]):
        if sgn(dZ[a])!=sgn(dZ[b]) and two[a] and two[b]: out.append([int(t[a]),int(t[b])])
    return out
def old_counter(dZ,two):   # kept for the known-bad check only
    return sum(1 for i in range(1,len(dZ)) if sgn(dZ[i])!=sgn(dZ[i-1]) and two[i] and two[i-1] and sgn(dZ[i])!=0 and sgn(dZ[i-1])!=0)
