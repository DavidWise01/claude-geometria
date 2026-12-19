# H039, H040, H042 post-processing (Q1, Q2, Q4 in PREDICTIONS-v0+28.txt, written before the runs).
# Head start at closest approach, as in cutoff_sub.py, for any cut: the two-ring sample with the smallest sub-cell gap,
# up to the event (end of the pass, or the first one-ring sample).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def head(d,cut='0.5'):
    Z=d['dZc'] if cut=='0.5' else d['cuts'][cut]['dZc']; R=d['dRc'] if cut=='0.5' else d['cuts'][cut]['dRc']
    th=threads(d['t'],d['dZ'],d['two']); end=th[0][1] if th else d['first_single']
    idx=[i for i,t in enumerate(d['t']) if t<=end and d['two'][i]]; i=min(idx,key=lambda j:(abs(Z[j]),-d['t'][j]))
    return {'kind':'pass' if th else 'merge','t':d['t'][i],'head':round(abs(R[i]),3),'threads':th,'first_single':d['first_single']}
out={}
# Q1: core 1.5
C=[]
for g in (9,10,11,12):
    d=J(f'h039-core15-gap-{g}'); h=head(d); C.append({'gap':g}|h|{'head_over_R':round(h['head']/d['R'],3)})
out['core15']=C; out['core15_all_pass']=all(c['kind']=='pass' for c in C)
out['Q1_passes_at_least_050R']=all(c['head_over_R']>=0.5 for c in C if c['kind']=='pass')
out['Q1_merges_at_most_046R']=all(c['head_over_R']<=0.46 for c in C if c['kind']=='merge')
out['Q1_testable_merges']=sum(1 for c in C if c['kind']=='merge')
# Q2: cuts, ten events
EVN={'gap-7':'h036-sub-gap-7','gap-8':'h036-sub-gap-8','gap-9':'h036-sub-gap-9','gap-10':'h036-sub-gap-10','gap-12':'h036-sub-gap-12','gap-14':'h036-sub-gap-14',
     're300-gap-9':'h036-sub-re300-gap-9','re300-gap-10':'h036-sub-re300-gap-10','unequal-gap-9':'h037-unequal-gap-9','unequal-gap-12':'h037-unequal-gap-12'}
same=True; table=[]
for k,old in EVN.items():
    d=J('h040-cuts-'+k); o=J(old); n=len(d['dZ'])
    same&=(d['dZ']==o['dZ'][:n] and d['first_single']==o['first_single'] and d['dRc']==o['dRc'][:n])
    table.append({'event':k}|{c:head(d,c)['head'] for c in ('0.3','0.5','0.7')}|{'kind':head(d)['kind']})
out['cuts_table']=table; out['short_reruns_match']=bool(same); sep={}
for c in ('0.3','0.5','0.7'):
    P=[r[c] for r in table if r['kind']=='pass']; M=[r[c] for r in table if r['kind']=='merge']; sep[c]=[min(P),max(M),min(P)>max(M)]
out['separation_by_cut']=sep; out['Q2_every_cut_separates']=all(v[2] for v in sep.values())
# Q4: unequal gap 11
d=J('h042-unequal-gap-11'); h=head(d); out['unequal11']=h|{'cut_lo':4.603,'cut_hi':4.983}
out['Q4']=('inside' if 4.603<h['head']<4.983 else ('matches' if (h['kind']=='pass')==(h['head']>=4.983) else 'contradicts'))
for g in (9,10,11,12): out[f'core15_series_{g}']={k:J(f'h039-core15-gap-{g}')[k][:20] for k in ('t','dZ','dR','two')}
json.dump(out,open(os.path.join(EV,'h039-cuts-core.json'),'w'))
print({k:v for k,v in out.items() if not k.startswith('core15_series')})
