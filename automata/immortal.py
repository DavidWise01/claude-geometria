# v0+18 A: why can Day&Night not kill B3/S234 (Life + S4)? Mixed arena of automata/persist4.py, 8 games, 3000 steps.
# At the end, for B3/S234's cells: (1) FROZEN share: unchanged over the last 100 steps; (2) the histogram of each cell's
# TOTAL live neighbours; (3) CONTACT: share of its cells with at least one Day&Night neighbour; (4) Day&Night births
# next to it are impossible unless Day&Night holds a strict plurality of the empty cell's neighbours: count empty cells
# touching B3/S234 where Day&Night has the plurality. Null: Life (B3/S23) in the same arena, at the step it dies.
import sys, json, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import *; from persist2 import DN; from persist4 import board
S4=((3,),(2,3,4)); K=[(dy,dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy,dx)!=(0,0)]
def nb(M): return sum(np.roll(M,(dy,dx),(0,1)) for dy,dx in K)
def look(rule,T):
    rows=[]
    for q in range(4):
        for s in range(2):
            G=board('mixed',q,s,0); rm={1:rule,2:DN,3:DN,4:DN}; hist=[]
            for t in range(T):
                if t>=T-100: hist.append(G==1)
                G=step(G,rm)
                if not (G==1).any(): break
            me=(G==1); dn=(G==2)
            if not me.any(): rows.append({'dead_at':t+1}); continue
            frozen=np.logical_and.reduce(hist+[me]) if len(hist)==100 else me&False
            tot=nb((G>0).astype(np.int8)); h=np.bincount(tot[me],minlength=9)[:9]
            contact=(nb(dn.astype(np.int8))>0)&me
            emp=(G==0)&(nb(me.astype(np.int8))>0); nme=nb(me.astype(np.int8)); ndn=nb(dn.astype(np.int8))
            rows.append({'cells':int(me.sum()),'frozen':int(frozen.sum()),'total_nbr_hist':h.tolist(),'touching_dn':int(contact.sum()),
                         'empty_border':int(emp.sum()),'border_dn_plurality':int((emp&(ndn>nme)).sum()),'border_dn_birth_possible':int((emp&(ndn>nme)&np.isin(nb((G>0).astype(np.int8)),DN[0])).sum())})
    return rows
if __name__=='__main__':
    out={'B3/S234':look(S4,3000),'Life':look(RULES['Life'],3000)}
    for k,v in out.items():
        for r in v: print(k,r)
    json.dump(out,open('automata/immortal.json','w'))
