# H047-H050: sampling every 10 steps, circulation share, core 2.5, and the band.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))







V=J('h047-v30.json'); PN=J('h047-penetration.json'); G9=J('h047-fine-gap-9.json'); RE9=J('h047-fine-re300-gap-9.json')
pr={r['event']:r for r in PN['rows']}
E47={'rows':[r|{'penetration':pr[r['event']]['penetration'],'head_half_max':pr[r['event']]['head_half_max']} for r in V['rows']],'spearman':PN['spearman'],'order_breaks':PN['order_breaks'],
     'changed':[r['event'] for r in V['rows'] if r['kind']!=r['coarse_kind']],'R':10,'t':G9['t'][24:36],'dZ':G9['dZc'][24:36],'dR':G9['dRc'][24:36],'two':G9['two'][24:36]}
E48={'rows':[{k:r[k] for k in ('event','kind','rear_share','rear_share_t0')} for r in V['rows']],'share':V['share'],'S2':V['S2']}
C25=V['core25']; S25={g:{k:J(f'h049-core25-gap-{g}.json')[k][:16] for k in ('t','dZ','dR','two')} for g in (9,10,11)}
E49={'core25':C25,'S3':V['S3'],'R':10,'s':S25,'t':[S25[g]['t'][6] for g in (9,10,11)],'dZ':[S25[g]['dZ'][6] for g in (9,10,11)],'dR':[S25[g]['dR'][6] for g in (9,10,11)],'two':[S25[g]['two'][6] for g in (9,10,11)]}
E50={'cores':[{'core':1.5,'merge_max_gap':8,'pass_min_gap':9},{'core':2.0,'merge_max_gap':9,'pass_min_gap':10},{'core':2.5,'merge_max_gap':10,'pass_min_gap':11}],
     'pen':[{k:r[k] for k in ('event','head_half_max','penetration')} for r in PN['rows']],'spearman':PN['spearman'],
     'measures':{'half-peak':{'core 2 (40-step labels)':'separates 12','core 1.5':'inverts by 0.03 cells'},'cut-free':{'core 2':'broken by the 11th','core 1.5':'separates'},'0.7 cut':{'core 2':'does not separate'},'circulation share':{'core 2':'does not separate'}},
     'retracted':['H046 line 4.675-4.822','H042 narrowing']}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=47,slug='every-ten-steps',d=E47,title='Looking Four Times as Often',eq='12 core-2 events at 10-step sampling · 5 change from merge to pass · penetration rises with head start (rank 0.88)',tier='[box · id] · the label was in the sampling',
  tag='Look more often and some merges turn out to have nearly made it.',
  eli5='We watched the same smoke rings four times as often. Some that we had called "melted" actually got to the front ring, poked their nose a tiny bit through, and then melted. Checking only every 40 steps, we had missed the poke. So "got through" and "melted" are not two boxes. There is a whole range in between: how far through the back ring gets. And the skinnier the back ring is, the further through it gets.',
  body=['The twelve core-2 events rerun to step 920 with every quantity sampled every 10 steps (was 40).','Prediction written first (S1): one half-peak threshold still separates them, within 0.2 cells of 4.675–4.822. DEAD (tombstone 117): 5 of 12 change label from merge to pass, and the separation that remains sits near 3.7–4.2 cells.','Two of the five "passes" are whole-cell artifacts: the peak cells swap but the sub-cell centres never cross (penetration −0.56 and −0.51 cells). So the outcome is measured as a number: penetration, how far past the front ring\'s plane the rear ring got (sub-cell, both rings present, before one ring is gone for good). It rises with the largest head start (rank correlation 0.88, 3 order breaks in 11 neighbours). RETRACTED to AMBER: H046\'s line 4.675–4.822 and H042\'s narrowing, which rest on 40-step labels.'],
  draw="SERIES=()=>{const o=[];[0,3,5,6,7,9].forEach((i,n)=>{if(i<E.t.length)o.push([E.t[i],Math.round(E.dZ[i]*10)/10,Math.round(E.dR[i]*10)/10,E.two[i],n*16-40]);});o.R=E.R;return o;};",
  ids=[('S1: the labels and the line survive 10-step sampling',"E.changed.length===0",False),('five events change label from merge to pass',"E.changed.length===5",True),('two of the new "passes" never cross with sub-cell positions',"E.rows.filter(r=>E.changed.includes(r.event)&&r.penetration<0).length===2",True),('penetration rises with head start (rank correlation above 0.8)',"E.spearman>0.8",True),('every event with head start under 4 never reaches the plane',"E.rows.filter(r=>r.head_half_max<4).every(r=>r.penetration<-4)",True)],
  bad="E.changed=[]",limits='Penetration needs both rings present; a ring lost for one sample and found again is kept, one lost for three samples in a row ends the window. Those are my choices (AMBER).'),
 dict(n=48,slug='circulation-share',d=E48,title='What a Ring Carries',eq='rear ring\'s share of circulation at closest approach: passes 0.47–0.55, merges 0.52 · no threshold',tier='(torroid · sid) · the conserved quantity is not the deciding one',
  tag='The thing that is conserved is not the thing that decides.',
  eli5='When one smoke ring swallows another, the total spin is kept. So we wondered: maybe the back ring\'s share of the spin, just before the squeeze, decides whether it gets through. It doesn\'t. Rings that got through and rings that melted both had about half the spin each, and you can\'t tell them apart from it.',
  body=['Circulation share: the positive swirl summed over the cells nearer the rear ring\'s peak, divided by the total, at closest approach. No threshold.','Prediction written first (S2): it separates passes from merges among the twelve. DEAD (tombstone 118): passes run 0.47 to 0.55, merges 0.52.','The share moves by only a few hundredths over a whole approach (start: 0.50, or 0.57 for the stronger rear ring), less than it differs between runs. Circulation is what a merge conserves (H032), not what decides the outcome.'],
  draw=None,
  ids=[('S2: the circulation share separates passes from merges',"E.S2===true",False),('passes and merges overlap in share',"E.share.pass_min<E.share.merge_max&&E.share.pass_max>E.share.merge_min",True),('the share moves less than 0.06 over any approach',"E.rows.every(r=>Math.abs(r.rear_share-r.rear_share_t0)<0.06)",True),('the stronger rear ring starts with about 0.57',"E.rows.filter(r=>r.event.startsWith('unequal')).every(r=>Math.abs(r.rear_share_t0-0.566)<0.005)",True)],
  bad="E.S2=true",limits='Twelve events, labels at 10-step sampling (H047); the split between rings is by nearest peak.'),
 dict(n=49,slug='core-two-and-a-half',d=E49,title='A Fatter Core',eq='core 2.5: gaps 9 and 10 merge, 11 passes · boundary between 10 and 11',tier='(torroid · sid) · the third core',
  tag='Thicker rings need a longer run-up. One gap per half cell of core.',
  eli5='We made the smoke rings fatter. Fatter rings need more room: now rings 9 and 10 apart melt, and only 11 apart get through. Thin rings (1.5) switch between 8 and 9, medium rings (2) between 9 and 10, fat rings (2.5) between 10 and 11. Every half cell of extra thickness needs one more cell of starting room.',
  body=['64³, rings radius 10, core 2.5, Reynolds number 200, gaps 9, 10, 11; 2,400 steps sampled every 40, the same sampling as the core-1.5 and core-2 boundaries, so the three compare like for like.','Prediction written first (S3): gap 9 merges and at least one of 10 and 11 merges. LIT: 9 and 10 merge, 11 passes.','Boundary by core: 1.5 between gaps 8 and 9; 2 between 9 and 10; 2.5 between 10 and 11. With 40-step labels (H047: near the line, labels depend on sampling); the step of one gap per 0.5 of core is LIT as a 40-step result, AMBER as a property of the fluid.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],E.two[i],i*26-26]));o.R=E.R;return o;};",
  ids=[('S3: gap 9 merges and one of 10, 11 merges too',"E.S3===true",True),('gaps 9 and 10 merge, 11 passes',"E.core25[0].kind==='merge'&&E.core25[1].kind==='merge'&&E.core25[2].kind==='pass'",True),('the boundary moves up one gap from core 2',"E.core25.find(c=>c.gap===10).kind==='merge'",True),('core 2.5 passes at gap 10',"E.core25[1].kind==='pass'",False)],
  bad="E.core25[1].kind='pass'",limits='40-step labels, three gaps, one Reynolds number.'),
 dict(n=50,slug='the-band',d=E50,title='Not a Line: a Band',eq='near the switch the rear ring gets partway through · where the band sits moves with the core · its edges move with the ruler · its labels move with the sampling',tier='{brace · i} · the reckoning of H036–H049',
  tag='We went looking for a line and found a slope.',
  eli5='For several rounds we tried to find the exact line between "the back smoke ring gets through" and "they melt together". Here is what we learned. There isn\'t a sharp line. There is a zone where the back ring gets partway through before melting, and the skinnier it is, the further it gets. Fatter rings need more room, so the zone moves. Different rulers put the edges of the zone in slightly different places. And how often you look decides which side you put the close ones on.',
  body=['Where the switch sits, by core (40-step labels): 1.5, between gaps 8 and 9; 2, between 9 and 10; 2.5, between 10 and 11. One gap per 0.5 of core.','What decides it: the rear ring\'s head start (how much smaller it is) at the approach. No single number of cells works for every measure: the half-peak ruler fails at core 1.5, the cut-free ruler on one core-2 event, the 0.7 cut and the circulation share do not separate at all.','What happens in the band: the rear ring reaches the front ring\'s plane and gets a fraction of a cell to a few cells through before they merge or it fades (H047). Penetration rises with head start, rank correlation 0.88.','Retracted to AMBER: H046\'s "line pinned to 4.675–4.822" and H042\'s narrowing. Kept: every measurement, with the conditions it was made under.'],
  draw=None,
  ids=[('the switch moves one gap per 0.5 of core (8|9, 9|10, 10|11)',"E.cores.every((c,i)=>c.pass_min_gap===9+i&&c.merge_max_gap===8+i)",True),('penetration rises with head start',"E.spearman>0.8",True),('some event reaches the plane without crossing it (a partial)',"E.pen.some(p=>p.penetration>-1&&p.penetration<0.2)",True),('some measure separates at every core it was tried on',"Object.values(E.measures).some(m=>Object.values(m).every(v=>v.startsWith('separates')))",False),('the pinned line is retracted',"E.retracted.includes('H046 line 4.675-4.822')",True)],
  bad="E.cores[1].pass_min_gap=11",limits='Three cores, two Reynolds numbers, one board size, one ring radius. The band\'s width in cells is not yet measured: that needs many more gaps at 10-step sampling.'),
]
DRAW48=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const T=E.rows,n=T.length;
 const P=(x,y,z)=>{x-=n/2;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.72+Y*s*1.3,Z];};
 T.forEach((r,i)=>{const col=r.kind==='pass'?[26,82,118]:[192,57,43];[[r.rear_share_t0,0.35,0.35],[r.rear_share,1,0]].forEach(([v,a,dz])=>{const h=(v-0.44)*30,w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([p,q])=>P(i+p,0,q+dz)),top=F.map(([p,q])=>P(i+p,h,q+dz));
  [[0,1],[1,2],[2,3],[3,0]].forEach(([p,q],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgba("+col.map(v=>Math.round(v*l)).join(",")+","+a+")";g.beginPath();g.moveTo(bot[p][0],bot[p][1]);g.lineTo(bot[q][0],bot[q][1]);g.lineTo(top[q][0],top[q][1]);g.lineTo(top[p][0],top[p][1]);g.closePath();g.fill();});});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("rear ring's circulation share (height above 0.44): faint = at the start, solid = at closest approach · blue pass, red merge",10,H-8);}"""
DRAW50=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.45)-Z*Math.sin(.45);Z=y*Math.sin(.45)+Z*Math.cos(.45);const s=H*1.35/(Z+2.4);return[W/2+X*s*1.25,H*0.68-Y*s*1.25,Z];};
 const pts=E.pen.map(p=>[ (p.head_half_max-3)/3.4, (p.penetration+5)/11*0.8, 0.5, p]);
 g.strokeStyle="rgba(74,80,96,.5)";g.beginPath();let a=P(0,(5)/11*0.8,0.5),b=P(1,(5)/11*0.8,0.5);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 const band0=(4.45-3)/3.4,band1=(5.0-3)/3.4;g.fillStyle="rgba(196,163,90,.18)";g.beginPath();[[band0,0,0],[band1,0,0],[band1,0.8,0],[band0,0.8,0]].forEach((q,i)=>{const r=P(q[0],q[1],0.5);i?g.lineTo(r[0],r[1]):g.moveTo(r[0],r[1]);});g.closePath();g.fill();
 pts.forEach(([x,y,z,p])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,q=P(x+0.03*Math.cos(u),y,z+0.12*Math.sin(u));g.fillStyle=p.penetration>0?"rgba(26,82,118,.8)":"rgba(192,57,43,.8)";g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("each ring a small torus at (largest head start, penetration) · gold band 4.45–5.0 cells: the partials · zero line: the front ring's plane",10,H-8);
 E.cores.forEach((c,i)=>{g.fillStyle="#4a5060";g.fillText("core "+c.core+": switch between gaps "+c.merge_max_gap+" and "+c.pass_min_gap,10,20+i*15);});}"""
BARS={48:DRAW48,50:DRAW50}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=196
EXTRA={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
APPEND='''<div class="box"><h3>v0+1 · 2026-12-20 · read penetration as the aftermath</h3><p>Appended, not edited. H073 compared the 128³ and 160³ rings on one time scale: they are the same rings, within 5%, all the way to the crossing, and they cross at the same moment (crossing time 370, 364, 362, 360 on the 64³ scale across four grids, the differences halving). They differ only after it: penetration is how far the threading ring gets before it fades below the detector\'s 25% cut, and that is what the grids disagree on. So penetration, the outcome this page reckons with, is a post-crossing measure; the crossing time is the converged one. See <a href="h073-before-they-meet.html">H073</a>.</p></div>'''
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h046-line-pinned.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+30)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v30.py · brace/fluid/penetration.py · brace/fluid/PREDICTIONS-v0+30.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    if p['n']==50: html=html.replace('<div class="nav">',APPEND+'<div class="nav">')   # v0+37 appended block
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H047-H050; identities I196-I%03d'%(start-1))
