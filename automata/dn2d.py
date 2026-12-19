# Recommendation 1 (v0+17): the v0+16 3D cut, repeated on the flat board. 2D, 144^2, 48 games, 300 steps, exactly the
# tournament of automata/dims.py and automata/matching.py. If "Day&Night wins by its survival set" is general, giving it
# Life's S should sink it here too, and giving it Life's B should not.
import sys, json, time
sys.path.insert(0, __file__.rsplit('/',1)[0]); import dims, matching
if __name__=='__main__':
    t0=time.time(); base=dims.rules_for(2); out={'base':json.load(open('automata/dims.json'))['by_dim']['2']['wins']}
    for name,new in (('DN-S-of-Life',(base[3][0],base[1][1])),('DN-B-of-Life',(base[1][0],base[3][1]))):
        rm=dict(base); rm[3]=new; out[name]=matching.tournament(rm,2); print(name,out[name],flush=True)
    out['seconds']=round(time.time()-t0,1); json.dump(out,open('automata/dn2d.json','w')); print('base',out['base'])
