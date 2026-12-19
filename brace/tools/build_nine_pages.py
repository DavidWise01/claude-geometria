# H039-H042: the cutoff at core 1.5, the cut tested, the cutoff as a forecast, a stronger ring at gap 11.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))





X=J('h039-cuts-core.json'); FC=J('h041-forecast.json')
s15=[X[f'core15_series_{g}'] for g in (9,10,11,12)]
E39={'core15':X['core15'],'Q1':X['Q1_passes_at_least_050R'],'merges':X['Q1_testable_merges'],'R':10,'t':[c['t'] for c in X['core15']],'dZ':[0]*4,'dR':[c['head'] for c in X['core15']],'core2_merge_max':0.46}
E40={'table':X['cuts_table'],'sep':X['separation_by_cut'],'same':X['short_reruns_match']}
E41={'rows':FC['rows'],'right':FC['right'],'n':FC['n'],'wrong':FC['wrong'],'R':10,'t':[r.get('t_call',0) for r in FC['rows'] if r.get('forecast')][:6],'dZ':[r['gap_at_call'] for r in FC['rows'] if r.get('forecast')][:6],'dR':[r['head_at_call'] for r in FC['rows'] if r.get('forecast')][:6]}
U11=J('h042-unequal-gap-11.json')
E42={'u':X['unequal11'],'Q4':X['Q4'],'R':10,'t':U11['t'][:14],'dZ':U11['dZ'][:14],'dR':U11['dR'][:14],'two':U11['two'][:14],'core2_gap':[4.603,4.983]}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=39,slug='core-one-and-a-half',d=E39,title='A Thinner Core',eq='core 1.5 · gaps 9, 10, 11, 12 all pass · gap 9 passes with 0.458 R',tier='(torroid · sid) · the line on another ring',
  tag='A thinner ring fits through a smaller gap.',
  eli5='We made the smoke rings thinner, like a thin rope instead of a fat one. Then rings that used to melt together at 9 apart got through instead, even though the back ring was not as much skinnier as before. A thinner rope needs less room to slip through a hoop. So the line between melting and passing is not the same for every ring: it depends on how fat the ring is.',
  body=['64³, rings radius 10, core 1.5 (was 2), Γ = 1, Reynolds number 200, gaps 9 to 12.','Prediction written first (Q1): every pass has a head start of at least 0.50 R. DEAD (tombstone 112): gap 9 passes with 0.458 R, below the 0.46 R that core-2 rings merged with. All four gaps pass, so the line at core 1.5 is not located here; it lies below 0.458 R and needs a gap of 8 or less.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],true,i*24-36]));o.R=E.R;return o;};",
  ids=[('every gap from 9 to 12 passes at core 1.5',"E.core15.every(c=>c.kind==='pass')",True),('Q1: every pass is at least 0.50 R ahead',"E.Q1===true",False),('gap 9 passes below the 0.46 R core-2 rings merged at',"E.core15[0].kind==='pass'&&E.core15[0].head_over_R<E.core2_merge_max",True),('the head start grows with the gap (9 < 10 < 11 < 12)',"E.core15.every((c,i)=>i===0||c.head>E.core15[i-1].head)",True),('a merge happened at core 1.5',"E.merges>0",False)],
  bad="E.core15[0].kind='merge'",limits='No merge in range, so the core-1.5 line is bounded on one side only.'),
 dict(n=40,slug='the-cut',d=E40,title='The Cut Matters',eq='cut 0.3: separates near 5.1 · cut 0.5: near 4.8 · cut 0.7: does not separate',tier='[box · id] · testing my own ruler',
  tag='How much of a ring counts as the ring changes where the line falls.',
  eli5='To find the middle of a smoke ring, we only count the part that is spinning hard enough. "Hard enough" is a choice: half as hard as the fastest bit, or a third, or seven tenths. We tried all three. With a third or a half, there is still a clean line between rings that got through and rings that melted, just in a slightly different place. With seven tenths, we only see the very centre of each ring, which wobbles, and the line gets muddled.',
  body=['The ten v0+27 events rerun briefly (to step 920, past every outcome) with all three cuts recorded. They repeat the full runs exactly.','Prediction written first (Q2): one threshold separates the classes at every cut. DEAD (tombstone 113): at 0.7 the Re-300 gap-9 merge (4.71) lies above the gap-10 pass (4.61). At 0.3 merges reach 5.05, passes start at 5.22; at 0.5, 4.60 and 4.98.','So H036\'s "4.6 to 5.0 cells" is a measurement with the half-peak cut: LIT as that, AMBER as a property of the fluid.'],
  draw=None,
  ids=[('the short reruns repeat the full runs exactly',"E.same===true",True),('cut 0.3 separates passes from merges',"E.sep['0.3'][2]===true",True),('cut 0.5 separates passes from merges',"E.sep['0.5'][2]===true",True),('Q2: cut 0.7 separates them too',"E.sep['0.7'][2]===true",False),('the line moves with the cut (0.3 higher than 0.5)',"E.sep['0.3'][1]>E.sep['0.5'][0]",True)],
  bad="E.sep['0.5'][2]=false",limits='Three cuts, ten events, one board. The classes are a fraction of a cell apart at every cut.'),
 dict(n=41,slug='forecast',d=E41,title='The Forecast',eq='called at a gap of 5, before the outcome: 10 of 15 right · wrong near the line, right far from it',tier='(torroid · sid) + [box · id] · the cutoff used before the fact',
  tag='Far from the line the forecast works. Near it, it calls too early.',
  eli5='We tried to guess, before it happened, whether two smoke rings would squeeze through or melt. The guess: when they get within 5 cells of each other, check how much skinnier the back ring is. We got 10 out of 15 right. The ones we got wrong were the close calls, where the back ring kept getting skinnier after we had already guessed. We did get both failed second squeezes right, easily.',
  body=['Rule written first (Q3): at the first two-ring sample where the axial gap is 5 or less, call MERGE if the head start is under 4.6 cells × R/10, else PASS. Run blind over 15 approaches; outcomes read afterwards.','10 of 15 (needed 12): DEAD, tombstone 114. Wrong: gap 10 and gap 9 at Re 300, the two closest to the line; the first passes on the 96³ and 128³ boards, where scaling the threshold by R set it too high; and gap 7 got no call (it merged before the gap reached 5).','Right with a wide margin: both failed second passes (head start 2 against 7.36).'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],true,i*18-45]));o.R=E.R;return o;};",
  ids=[('Q3: at least 12 of 15 right',"E.right>=12",False),('10 of 15 right',"E.right===10&&E.n===15",True),('both failed second passes called right',"E.rows.filter(r=>r.approach===2).every(r=>r.right===true)",True),('both near-line 64³ cases called wrong',"E.wrong.some(w=>w[0]==='h036-sub-gap-10')&&E.wrong.some(w=>w[0]==='h036-sub-re300-gap-9')",True),('gap 7 got no call',"E.rows.find(r=>r.run==='h036-sub-gap-7').forecast===null",True)],
  bad="E.right=14",limits='One rule, one call point; the larger boards have whole-cell radii only.'),
 dict(n=42,slug='stronger-at-eleven',d=E42,title='A Stronger Ring at Eleven',eq='rear 1.3× at gap 11 · passes with 4.82 cells · inside the old gap: the line narrows to 4.60–4.82',tier='(torroid · sid) · pinning the line',
  tag='It landed in the gap. That makes the gap smaller.',
  eli5='We sent the stronger back ring in from 11 apart, between where it melted (9) and where it got through (12). It got through, 4.82 cells skinnier. That number is inside the "we don\'t know" zone between 4.60 and 4.98. So it did not test the line, but it made the unknown zone smaller: the line is now between 4.60 and 4.82.',
  body=['64³, core 2, Reynolds number 200 (front ring), rear Γ = 1.3, gap 11. It passes at steps 320–360; one ring left by 400.','Prediction written first (Q4): its head start at closest approach lands on the matching side of 4.60–4.98, or, if inside, the test is inconclusive and the gap narrows. It landed inside: 4.82, and it passed. Inconclusive, and the half-peak line is now between 4.60 and 4.82 cells.'],
  draw="SERIES=()=>{const o=[];[0,3,6,8,9].forEach((i,n)=>o.push([E.t[i],E.dZ[i],E.dR[i],E.two[i],n*20-40]));o.R=E.R;return o;};",
  ids=[('it passes at gap 11',"E.u.kind==='pass'",True),('its head start lies inside the old gap (inconclusive)',"E.Q4==='inside'",True),('the line narrows: the upper bound falls to its head start',"E.u.head<E.core2_gap[1]&&E.u.head>E.core2_gap[0]",True),('it contradicts the cutoff',"E.Q4==='contradicts'",False)],
  bad="E.u.kind='merge'",limits='One run; the bound it sets is for the half-peak cut and core 2 (H039, H040).'),
]
DRAW40=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const C=["0.3","0.5","0.7"],T=E.table,n=T.length;
 const P=(x,y,z)=>{x-=n/2;z-=1;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3,Z];};
 const B=[];T.forEach((r,i)=>C.forEach((c,j)=>B.push([i,j,r[c]/7*4,r.kind])));B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
 B.forEach(([i,j,h,k])=>{const w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,j+b)),top=F.map(([a,b])=>P(i+a,h,j+b)),col=k==='pass'?[26,82,118]:[192,57,43];
  [[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],q)=>{const l=[.6,.8,.65,.85][q];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
  g.fillStyle="rgb("+col.join(",")+")";g.beginPath();top.forEach((q,m)=>m?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";C.forEach((c,j)=>{const q=P(n+0.3,0,j);g.fillText("cut "+c,q[0],q[1]);});
 g.fillText("head start at closest approach: 10 events (left to right) × 3 cuts (into the page) · blue pass, red merge · height ∝ cells",10,H-8);}"""
BARS={40:DRAW40}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=158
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
    prev=slug(P[idx-1]) if idx else 'h038-flux-every-25.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19 (v0+28)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/cuts_core.py · brace/fluid/forecast.py · brace/fluid/PREDICTIONS-v0+28.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H039-H042; identities I158-I%03d'%(start-1))
