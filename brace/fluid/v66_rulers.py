# v0+66 A1 (sealed in PREDICTIONS-v0+66.txt before this ran). The fitted ruler (v57_fit) with its own choices varied:
# the ratio window around the crossing and the crossing level itself. Six readings: tight and wide boxes at 24, 25, 26
# cells a radius. If the neighbour-to-neighbour jitter (~0.11 with the default ruler) survives every variant, it is not
# the fit's window or level.
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import evidence
def fit(name,tc,L,R,lo,hi,c,key_r='Rc',key_s='shape',places=3):   # v0+70: places (default 3, every earlier reading unchanged)
    d=evidence.load(name); t=np.array(d['t'])/L**2; sh=d[key_s]; Rc=np.array(d[key_r],float); dR=d['dRc']
    i=int(np.argmin(abs(t-tc/2))); rear=0 if dR[i]<0 else 1
    a=np.array([(s[rear][1]/s[rear][0]) if s and s[rear][0] else np.nan for s in sh]); r=Rc[:,rear]
    k=next((j for j in range(len(t)) if a[j]>=c),None)
    if k is None: return None   # the run ends (or the pair merges) before the ratio reaches this level: unreadable
    w=(a>=lo)&(a<=hi)&np.isfinite(a)&(t<=t[k]+100)&(t>=t[k]-250)
    p=np.polyfit(t[w],a[w],1); tx=(c-p[1])/p[0]; q=np.polyfit(t[w],r[w],1)
    return round(float(np.polyval(q,tx))*20.0/R,places)
SIX={'tight':[('h125-r24s-128-gap-42',1300,2.0,24),('h137-r25-133-gap-43.75',1135.65,2.5,25),('h143-r26-139-gap-45.5',1135.65,2.6,26)],
     'wide':[('h135-r24s-154-gap-42',1300,2.0,24),('h109-blind-160-gap-43.75',1135.65,2.5,25),('h143-r26-167-gap-45.5',1135.65,2.6,26)]}
VAR={'default 1.7-2.3 @2.0':(1.7,2.3,2.0),'window 1.6-2.4 @2.0':(1.6,2.4,2.0),'window 1.8-2.2 @2.0':(1.8,2.2,2.0),'level 1.8 (1.5-2.1)':(1.5,2.1,1.8),'level 2.2 (1.9-2.5)':(1.9,2.5,2.2)}
if __name__=='__main__':   # v0+67: importable without re-running the re-read (v67.py imports fit)
    out={}
    for v,(lo,hi,c) in VAR.items():
        rd={b:[fit(n,tc,L,R,lo,hi,c) for n,tc,L,R in rows] for b,rows in SIX.items()}
        if any(x is None for b in rd.values() for x in b):
            out[v]={'tight':rd['tight'],'wide':rd['wide'],'unreadable':[n for b,rows in SIX.items() for (n,*_),x in zip(rows,rd[b]) if x is None]}; print(v,out[v]); continue
        jit=max(abs(x[i+1]-x[i]) for x in rd.values() for i in range(2)); push=[round(rd['tight'][i]-rd['wide'][i],3) for i in range(3)]
        out[v]={'tight':rd['tight'],'wide':rd['wide'],'push':push,'jitter':round(jit,3)}; print(v,out[v])
    rd_=[v for v in VAR if not v.startswith('default') and 'jitter' in out[v]]
    out['A1_readable']=len(rd_); out['A1_holds_where_readable']=all(out[v]['jitter']>=0.08 for v in rd_)
    out['A1']='LIT' if len(rd_)==4 and out['A1_holds_where_readable'] else ('DEAD' if not out['A1_holds_where_readable'] else 'AMBER: holds on %d of 4; the rest unreadable'%len(rd_))
    print('A1',out['A1']); json.dump(out,open(os.path.join(EV,'h145-a1.json'),'w'))
