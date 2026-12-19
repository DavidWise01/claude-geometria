# H043-H046: the core-1.5 line, a cut-free weighting, the forecast called late, the line pinned.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))






V=J('h043-v29.json'); FL=J('h045-forecast-late.json')
E43={'core15':V['core15'],'line':V['core15_line'],'core2':V['core2_line'],'w2':V['core15_w2'],'w2sep':V['core15_w2_separates'],'R':10,
     't':[c['t'] for c in V['core15']],'dZ':[0]*7,'dR':[c['head'] for c in V['core15']]}
T=V['w2_table']+[{'event':'unequal-gap-10','w2':V['R4'][0]['w2'],'half':V['R4'][0]['head'],'kind':'merge'},{'event':'equal-gap-9.5','w2':V['R4'][1]['w2'],'half':V['R4'][1]['head'],'kind':'merge'}]
E44={'table':T,'sep10':V['w2_sep'],'same':V['w2_reruns_match']}
adv=[r for r in FL['rows'] if r.get('forecast') and r['t_call']<r['t_outcome']]
E45={'rows':FL['rows'],'right':FL['right'],'n':FL['n'],'calls':sum(1 for r in FL['rows'] if r.get('forecast')),'wrong':FL['wrong'],'advance':len(adv),'advance_right':sum(1 for r in adv if r['right']),
     'R':10,'t':[r['t_call'] for r in adv][:6],'dZ':[r['gap_at_call'] for r in adv][:6],'dR':[r['head_at_call'] for r in adv][:6]}
SA=V['series_h046-unequal-gap-10']; SB=V['series_h046-equal-gap-9.5']
E46={'R4':V['R4'],'line':V['line_after'],'old':[4.603,4.822],'w2sep':V['w2_sep'],'R':10,'t':SA['t'],'dZ':SA['dZ'],'dR':SA['dR'],'two':SA['two'],'tb':SB['t'],'dZb':SB['dZ'],'dRb':SB['dR'],'twob':SB['two']}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=43,slug='core-15-line',d=E43,title='The Thinner Core\'s Line',eq='core 1.5: gaps 6, 7, 8 merge, 9–12 pass · the half-peak measure inverts by 0.03 cells · the cut-free one separates',tier='(torroid · sid) · the line on the thinner ring',
  tag='Found the line. The old ruler could not read it; the new one could.',
  eli5='With thinner smoke rings we finally found the melting side: rings 6, 7 and 8 apart melt together, rings 9 or more apart get through. But when we measured how much skinnier the back ring was, the old ruler got it backwards by a hair: a ring that melted read slightly skinnier than one that got through. The new ruler, which has no setting to choose, got it the right way round.',
  body=['64³, core 1.5, Reynolds number 200: gaps 6, 7, 8 (new) beside 9–12 (H039). The outcome boundary is between gaps 8 and 9; at core 2 it was between 9 and 10.','Prediction written first (R1): a merge is found (LIT), and the half-peak line lies wholly below core 2\'s. DEAD (tombstone 115): gap 8 merges at 0.461 R, gap 9 passes at 0.458 R, so the half-peak measure does not separate at all.','With the cut-free weighting (H044), gaps 9 and 10 rerun briefly to record it: merges ≤ 4.49 cells (0.449 R), passes ≥ 4.94 (0.494 R). Separated.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],true,i*16-48]));o.R=E.R;return o;};",
  ids=[('R1: core 1.5 merges somewhere in gaps 6–8',"E.core15.filter(c=>c.gap<=8).every(c=>c.kind==='merge')",True),('the outcome boundary is between gaps 8 and 9',"E.core15.find(c=>c.gap===8).kind==='merge'&&E.core15.find(c=>c.gap===9).kind==='pass'",True),('R1: the half-peak line lies below core 2\'s',"E.line[0]<E.line[1]&&E.line[1]<E.core2[0]",False),('the half-peak measure inverts: a merge reads above a pass',"E.line[0]>E.line[1]",True),('the cut-free weighting separates at core 1.5',"E.w2sep===true",True)],
  bad="E.core15.find(c=>c.gap===8).kind='pass'",limits='One core besides 2. The two core-1.5 passes in the cut-free comparison are short reruns.'),
 dict(n=44,slug='cut-free',d=E44,title='A Ruler With No Setting',eq='swirl² over each ring\'s whole share · separates the ten v0+27 events (4.94 | 5.07) · broken by the eleventh (5.085)',tier='[box · id] · removing my choice from the measurement',
  tag='No setting to choose. It sorted ten. The eleventh broke it.',
  eli5='Our ruler for finding the middle of a smoke ring had a knob: how strong the spin has to be before we count it. Different knob settings moved the answer. So we built a ruler with no knob: every bit of spin counts, and stronger spin counts more. It sorted our ten old cases perfectly. Then we added the new case, the stronger ring from 10 apart, and it put a melting ring on the wrong side of the line, by a hair.',
  body=['Each ring\'s position: the average of r and z over every positive cell nearer its peak, weighted by the swirl squared. No threshold. The ten events rerun briefly with it; they repeat the earlier reruns exactly.','Prediction written first (R2): it separates the ten with one threshold. LIT: merges ≤ 4.94 cells, passes ≥ 5.07.','Then H046\'s two new merges: the stronger ring at gap 10 reads 5.085, above the smallest pass (5.072). The cut-free measure does not survive the eleventh event. The half-peak measure, which failed at core 1.5 (H043), does survive all twelve core-2 events. Neither measure separates everything on record.'],
  draw=None,
  ids=[('the reruns repeat the earlier reruns exactly',"E.same===true",True),('R2: the cut-free weighting separates the ten',"E.sep10[0]>E.sep10[1]",True),('the eleventh event (stronger ring, gap 10) is a merge above the smallest pass',"E.table.find(r=>r.event==='unequal-gap-10').w2>E.sep10[0]",True),('the cut-free weighting separates all twelve core-2 events',"Math.min(...E.table.filter(r=>r.kind==='pass').map(r=>r.w2))>Math.max(...E.table.filter(r=>r.kind==='merge').map(r=>r.w2))",False),('the half-peak measure separates all twelve',"Math.min(...E.table.filter(r=>r.kind==='pass').map(r=>r.half))>Math.max(...E.table.filter(r=>r.kind==='merge').map(r=>r.half))",True)],
  bad="E.table.find(r=>r.event==='unequal-gap-10').kind='pass'",limits='Twelve events at core 2; the margins on both measures are fractions of a cell.'),
 dict(n=45,slug='late-forecast',d=E45,title='The Late Call',eq='called at a gap of 2: never wrong, but only 10 of 15 called, and 4 of those at the outcome itself',tier='(torroid · sid) + [box · id] · a forecast that waits',
  tag='Wait long enough and you are never wrong. And never early.',
  eli5='Last time we guessed too early and got the close ones wrong. So this time we waited until the rings were nearly touching before guessing. We never guessed wrong! But rings that melt usually melt before they get that close, so for most melts we never got to guess at all. And for four of our guesses, the answer had already happened. A guess made at the finish line isn\'t really a guess.',
  body=['Rule written first (R3): at the first two-ring sample with an axial gap of 2 or less, call MERGE if the head start is under 4.71 cells × R/10. At least 13 of 15 right.','10 of 15: DEAD (tombstone 116). It made 10 calls and none was wrong. Five approaches got no call: three merges never came within 2, one pass was stepped over by the 40-step sampling, and gap 7 merged first.','Four of the ten calls fell on the sample where the pass was already recorded. Counting only calls made strictly before the outcome: 6 of 6 right, three merges (gap 9 at Reynolds number 200 and 300, the stronger ring at gap 9) and three passes (the 96³ and both 128³ first passes).'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],true,i*18-45]));o.R=E.R;return o;};",
  ids=[('R3: at least 13 of 15 right',"E.right>=13",False),('no call was wrong',"E.wrong.length===0",True),('five approaches got no call',"E.n-E.calls===5",True),('four calls fell on the outcome sample',"E.calls-E.advance===4",True),('every call made before the outcome was right',"E.advance_right===E.advance&&E.advance===6",True)],
  bad="E.wrong=[['h036-sub-gap-9',1]]",limits='The 40-step sampling is coarse for a gap that closes in about 80 steps.'),
 dict(n=46,slug='line-pinned',d=E46,title='The Line, Pinned Tighter',eq='stronger ring at gap 10: merges (4.675) · equal rings at gap 9.5: merge (4.667) · half-peak line now 4.675–4.822',tier='(torroid · sid) · narrowing',
  tag='Two more melts, both just under the line. The unknown zone shrinks again.',
  eli5='Two more tries right next to the line. The stronger ring starting 10 apart melted, and so did equal rings starting 9 and a half apart. Both were just a little less skinny than the line needs, and both landed in our "don\'t know" zone, so the zone got smaller again: now between 4.68 and 4.82 cells.',
  body=['64³, core 2, Reynolds number 200: the stronger rear ring (1.3×) at gap 10, and equal rings at gap 9.5 (a start between whole cells).','Prediction written first (R4): each lands outside 4.60–4.82 on its matching side, or inside and narrows the line. Both merged inside: 4.675 and 4.667. The line moves up to 4.675–4.822 cells (half-peak cut, core 2).','The stronger ring merged at gap 10 where it passed at gap 11 (H042) and equal rings pass at gap 10.'],
  draw="SERIES=()=>{const o=[];[2,5,7].forEach((i,n)=>o.push([E.t[i],E.dZ[i],E.dR[i],E.two[i],n*20-50]));[3,6,8].forEach((i,n)=>o.push([E.tb[i],E.dZb[i],E.dRb[i],E.twob[i],n*20+10]));o.R=E.R;return o;};",
  ids=[('both runs merge',"E.R4.every(r=>r.kind==='merge')",True),('both land inside the old line',"E.R4.every(r=>r.verdict==='inside')",True),('the line narrows from below to the larger of the two',"E.line[0]===Math.max(...E.R4.map(r=>r.head))&&E.line[1]===E.old[1]",True),('either contradicts the half-peak line',"E.R4.some(r=>r.verdict==='contradicts')",False)],
  bad="E.R4[0].kind='pass'",limits='Half-peak cut, core 2 only; 0.15 cells now separate the classes.'),
]
DRAW44=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const C=["half","w2"],T=E.table,n=T.length;
 const P=(x,y,z)=>{x-=n/2;z-=0.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3,Z];};
 const B=[];T.forEach((r,i)=>C.forEach((c,j)=>B.push([i,j,r[c]/7*4,r.kind])));B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
 B.forEach(([i,j,h,k])=>{const w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,j+b)),top=F.map(([a,b])=>P(i+a,h,j+b)),col=k==='pass'?[26,82,118]:[192,57,43];
  [[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],q)=>{const l=[.6,.8,.65,.85][q];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
  g.fillStyle="rgb("+col.join(",")+")";g.beginPath();top.forEach((q,m)=>m?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";C.forEach((c,j)=>{const q=P(n+0.3,0,j);g.fillText(c==='half'?'half-peak cut':'swirl² (no cut)',q[0],q[1]);});
 g.fillText("head start at closest approach: 12 events (left to right) × 2 measures (into the page) · blue pass, red merge · height ∝ cells",10,H-8);}"""
BARS={44:DRAW44}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=177
EXTRA={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h042-stronger-at-eleven.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19 (v0+29)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v29.py · brace/fluid/forecast_late.py · brace/fluid/PREDICTIONS-v0+29.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H043-H046; identities I177-I%03d'%(start-1))
