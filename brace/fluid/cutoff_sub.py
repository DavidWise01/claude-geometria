# H036/H037/H038 post-processing (predictions P1-P4 in PREDICTIONS-v0+27.txt, written before the runs).
# Sub-cell head start: at the two-ring sample of closest approach (smallest |dZc|, swirl-weighted centroids) before the
# event (end of the pass, or the first one-ring sample), the rear ring's radius deficit |dRc|; also its largest value
# over the approach. Passes counted by passes.py on the whole-cell separations, as before.
import sys, os, json, math
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def approach(d):
    th=threads(d['t'],d['dZ'],d['two']); end=th[0][1] if th else d['first_single']
    idx=[i for i,t in enumerate(d['t']) if t<=end and d['two'][i]]
    i=min(idx,key=lambda j:(abs(d['dZc'][j]),-d['t'][j]))
    return {'kind':'pass' if th else 'merge','threads':th,'first_single':d['first_single'],'t_closest':d['t'][i],'dZc':d['dZc'][i],
            'head_sub':round(abs(d['dRc'][i]),3),'head_sub_max':round(max(abs(d['dRc'][j]) for j in idx),3),'head_cells':abs(d['dR'][i]),
            'a_t':round(math.sqrt(d['a']**2+4*d['nu']*d['t'][i]),3)}
RUNS=[f'h036-sub-gap-{g}' for g in (7,8,9,10,12,14)]+['h036-sub-re300-gap-9','h036-sub-re300-gap-10']
rows=[]
for n in RUNS:
    d=J(n); r={'run':n,'gap':d['d0'],'Re':round(d['Re'])}|approach(d); rows.append(r); print(r)
P=[r for r in rows if r['kind']=='pass']; M=[r for r in rows if r['kind']=='merge']
sep=lambda key:[min(r[key] for r in P),max(r[key] for r in M)]
out={'rows':rows,'pass_min_merge_max':{k:sep(k) for k in ('head_sub','head_sub_max','head_cells')}}
out['P1_threshold_separates']=out['pass_min_merge_max']['head_sub'][0]>out['pass_min_merge_max']['head_sub'][1]
out['P1_threshold_separates_max']=out['pass_min_merge_max']['head_sub_max'][0]>out['pass_min_merge_max']['head_sub_max'][1]
# consistency: the sub-cell reruns repeat the stored runs exactly (same balance and first_single)
OLD={'h036-sub-gap-7':'h025-gap-7','h036-sub-gap-8':'h029-gap-8','h036-sub-gap-9':'h029-gap-9','h036-sub-gap-10':'h025-gap-10','h036-sub-gap-12':'h034-gap-12','h036-sub-gap-14':'h025-gap-14','h036-sub-re300-gap-9':'h033-re300-gap-9','h036-sub-re300-gap-10':'h033-re300-gap-10'}
out['reruns_identical']=all(J(a)['balance_ratio_mean']==J(b)['balance_ratio_mean'] and J(a)['first_single']==J(b)['first_single'] and J(a)['dZ']==J(b)['dZ'] for a,b in OLD.items())
U=[]
for g in (9,12):
    d=J(f'h037-unequal-gap-{g}'); th=threads(d['t'],d['dZ'],d['two'])
    U.append({'run':f'h037-unequal-gap-{g}','gap':g,'G2_over_G':d['G2']/d['Gamma'],'threads':th,'first_single':d['first_single'],'balance':d['balance_ratio_mean'],
              'head':approach(d),'t':d['t'][:30],'dZ':d['dZ'][:30],'dR':d['dR'][:30],'two':d['two'][:30],'strengths':d['strengths'][:30]})
    print(U[-1]['run'],th,d['first_single'],U[-1]['head'])
out['unequal']=U; out['P2_gap9_passes']=len(U[0]['threads'])>=1; out['P3_no_second_pass']=all(len(u['threads'])<=1 for u in U)
s=J('h038-swallow-128'); st=s['shell_t']; low=[sum(p[2:5]) for p in s['Pi']]
flip=[st[i] for i in range(1,len(st)) if low[i-1]<0<=low[i] and st[i]>800]
out['swallow']={'first_single':s['first_single'],'shell_t':st,'low_flux':[round(v,9) for v in low],'flip_times':flip,
               'same_as_h028':s['first_single']==J('h028-leapfrog-128')['first_single'] and s['dZ']==J('h028-leapfrog-128')['dZ'][:len(s['dZ'])],
               'Pi_every':st[1]-st[0]}
out['P4_flip_within_25']=bool(flip) and abs(flip[0]-s['first_single'])<=25
json.dump(out,open(os.path.join(EV,'h036-subcell.json'),'w'))
print({k:v for k,v in out.items() if k not in ('rows','unequal','swallow')}); print('swallow',{k:v for k,v in out['swallow'].items() if k in ('first_single','flip_times','same_as_h028','Pi_every')})
print('low flux 850-1100',[(t,v) for t,v in zip(st,out['swallow']['low_flux']) if 850<=t<=1100])
