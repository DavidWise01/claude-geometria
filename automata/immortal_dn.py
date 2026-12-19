# v0+18 A, second half: is B3/S234 holding out, or did it win? Day&Night's cells over the same 8 mixed-arena games.
import sys, json, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import step; from persist2 import DN; from persist4 import board
S4=((3,),(2,3,4))
if __name__=='__main__':
    rows=[]
    for q in range(4):
        for s in range(2):
            G=board('mixed',q,s,0); rm={1:S4,2:DN,3:DN,4:DN}; first=None
            for t in range(1,3001):
                G=step(G,rm)
                if first is None and not (G==2).any(): first=t
            rows.append({'s234_cells':int((G==1).sum()),'dn_cells':int((G==2).sum()),'dn_extinct_at':first})
    out={'rows':rows,'dn_extinct_games':sum(r['dn_extinct_at'] is not None for r in rows)}
    print(json.dumps(out)); json.dump(out,open('automata/immortal_dn.json','w'))
