# Recommendation 2, second half (v0+16): solo density does NOT predict the 3D winner (alone, Morley holds 0.52 and
# Day&Night 0.49, and Day&Night dies from 0.25). So which half of Day&Night's 3D rule wins it the 3-torus?
# Ablation, same tournament as automata/matching.py (fraction matching, 28^3, 48 games, 300 steps):
#   DN-S-of-Life : Day&Night keeps its births, takes Life's 3D survival set
#   DN-B-of-Life : Day&Night keeps its survival, takes Life's 3D birth set
import sys, json, time
sys.path.insert(0, __file__.rsplit('/',1)[0]); import dims, matching
if __name__=='__main__':
    t0=time.time(); base=dims.rules_for(3); out={'rules_3d':{k:[list(v[0]),list(v[1])] for k,v in base.items()}}
    for name,new in (('DN-S-of-Life',(base[3][0],base[1][1])),('DN-B-of-Life',(base[1][0],base[3][1]))):
        rm=dict(base); rm[3]=new; out[name]=matching.tournament(rm,3); print(name,out[name],flush=True)
    out['seconds']=round(time.time()-t0,1); json.dump(out,open('automata/dn3d.json','w'))
