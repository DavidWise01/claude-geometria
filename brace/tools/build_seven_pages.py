# H034-H035: what decides a pass (and the gate on the 160^3 run), and the swallow seen in the energy flux.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))



C=J('h034-cutoff.json'); F=J('h035-swallow-flux.json')
pick=lambda run,ap:[r for r in C['rows'] if r['run']==run and r['approach']==ap][0]
SH=[pick('h029-gap-9',1),pick('h025-gap-10',1),pick('h028-leapfrog-128',1),pick('h028-leapfrog-128',2)]
E34={'rows':C['rows'],'prediction_4_cells':C['prediction_4_cells'],'cells':C['cells_min_pass_max_merge'],'cores':C['cores_min_pass_max_merge'],'separates_in_cores':C['separates_in_cores'],
     'first':C['first_pass_head_over_R_by_core'],'gate':C['gate_thinner_core_widens'],'R':12,'t':[r['t'] for r in SH],'dZ':[r['dZ'] for r in SH],'dR':[r['head_cells'] for r in SH],'two':[True]*4,'labels':[r['run'].replace('h0','H').split('-')[0]+' '+r['kind'] for r in SH]}
E35={k:F[k] for k in ('jump_at_swallow','rank_of_swallow_jump','largest_jumps','growth_1000_to_1200','low_shell_flux','prediction_holds')}|{'Pi':[F['Pi_shells'][t] for t in ('900','1000','1100','1200')]}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=34,slug='what-decides-a-pass',d=E34,title='What Decides a Pass',eq='13 approaches · head start at the crossing: passes 5–8 cells, merges 2–5 · no 4-cell rule',tier='(torroid · sid) · the cutoff, tested and the 160³ run gated',
  tag='Every pass had a head start. So did one merge. The ruler is one cell wide.',
  eli5='For a smoke ring to squeeze through another, it has to be skinnier. I guessed "4 cells skinnier is enough". We lined up every squeeze and every melt from every run so far. One ring that was 5 cells skinnier still melted, and one that was 5 cells skinnier got through. So my rule was wrong. The trouble is our ruler only measures whole cells, and the answer is hiding inside one cell. What we do know: on the first try the back ring is always about half the ring radius skinnier, and on the failed second tries it is only an eighth.',
  body=['Every approach on record (11 runs, 13 approaches): at the sample where both rings are present and the axial gap is smallest, the rear ring\'s head start |ΔR|, in cells, in grown core radii a(t) = √(a₀² + 4νt), and as a fraction of the ring radius.','Prediction written first (my v0+25 recommendation): every pass ≥ 4 cells, every merge < 4. DEAD: gap 9 merges with 5 (at Reynolds number 200 and 300), gap 10 passes with 5. In core radii the passes start at 1.43 and the merges reach 1.80, so that does not separate either (tombstone 109).','Gate, written with the prediction: the 160³ run with a thinner core is worth its cost only if thinner cores give a bigger head start at the first crossing. They do not: 0.5–0.6 of R for core 2, 0.5 for core 1.5, 0.5 for core 1.2. The run was not made, which saved about 25 minutes.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],true,i*24-36]));o.R=E.R;return o;};",
  ids=[('prediction: a 4-cell head start separates passes from merges',"E.prediction_4_cells===true",False),('a merge reaches as large a head start as the smallest pass (in cells)',"E.cells[1]>=E.cells[0]",True),('in grown core radii the head start separates them',"E.separates_in_cores===true",False),('every first crossing has a head start of 0.5–0.6 of the ring radius',"Object.values(E.first).flat().every(v=>v>=0.5&&v<=0.6)",True),('the failed second approaches reach only 2 cells (0.125 R)',"E.rows.filter(r=>r.approach===2).every(r=>r.head_cells===2&&r.head_over_R===0.125)",True),('gate: thinner cores widen the first head start (so run 160³)',"E.gate===true",False)],
  bad="E.rows.filter(r=>r.approach===2).forEach(r=>r.head_cells=6)",limits='Ring radii are whole-cell peak positions; the cutoff, if there is one, lies inside one cell. A sub-cell radius (the swirl-weighted centroid) is needed to locate it.'),
 dict(n=35,slug='swallow-in-the-flux',d=E35,title='The Swallow in the Flux',eq='largest flux ×2.35 in the 25 steps of the swallow · the ring-scale flux turns from backward to forward',tier='[box · id] · the merge, seen by the cascade meter',
  tag='When one ring swallowed the other, the energy changed direction.',
  eli5='While the two smoke rings were getting ready for their second squeeze, energy at the size of the rings was flowing the unusual way, from small swirls back up into big ones. At the moment one ring swallowed the other, that flipped: energy started pouring down from big swirls into small ones, and the flow kept growing, seven times bigger within 200 steps.',
  body=['No new run: H028\'s stored evidence. Π_max is the largest flux toward smaller scales, every 25 steps; Π(k) is stored every 100 steps.','Prediction written first: the 25-step jump in Π_max at the swallow (steps 1,000 to 1,025) is the largest of the run. DEAD as written: it ranks 2nd of 120 (×2.35). The 1st is the run\'s first step, when the flux starts from a field with no transfer at all (tombstone 110). Apart from that start-up step, no 25-step jump is larger: an observation, not a prediction.','Ring-scale flux (shells 2–4): negative (energy moving to larger scales) at every stored sample from step 600 to 900, through the second approach. Positive from step 1,000, peaking at 1,200. Π_max grows sevenfold from step 1,000 to 1,200.'],
  draw=None,
  ids=[('prediction: the swallow jump is the largest of the run',"E.prediction_holds===true",False),('the only larger jump is the start-up step',"E.rank_of_swallow_jump===2&&E.largest_jumps[0][0]===25",True),('the swallow jump more than doubles the flux',"E.jump_at_swallow>2",True),('ring-scale flux backward at 600–900, forward at 1,000–1,400',"['600','700','800','900'].every(k=>E.low_shell_flux[k]<0)&&['1000','1100','1200','1300','1400'].every(k=>E.low_shell_flux[k]>0)",True),('the flux grows more than fivefold from 1,000 to 1,200',"E.growth_1000_to_1200>5",True)],
  bad="E.low_shell_flux['800']=0.001",limits='Π(k) is stored every 100 steps only, so the flip is placed between 900 and 1,000, not at the swallow itself. One run.'),
]
BARS={35:"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=E.Pi,nt=S.length,nk=S[0].length;let mx=0;S.forEach(r=>r.forEach(v=>mx=Math.max(mx,Math.abs(v))));
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Z*Math.sin(.55);Z=y*Math.sin(.55)+Z*Math.cos(.55);const s=H*1.6/(Z+2.6);return[W/2+X*s*1.25,H*0.62-Y*s*1.25,Z];};
 for(let i=0;i<nt;i++){g.beginPath();for(let k=1;k<nk;k++){const v=S[i][k]/mx,q=P(k/nk,v*0.6,i/(nt-1));k>1?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.strokeStyle="rgba(192,57,43,"+(0.3+0.6*(1-i/nt))+")";g.stroke();}
 g.strokeStyle="rgba(74,80,96,.6)";g.beginPath();let a=P(0,0,0),b=P(1,0,0);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(0,0,1);b=P(1,0,1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("Π(k) for H028 at steps 900, 1000, 1100, 1200 (front to back): shell left to right; above zero = toward smaller scales",10,H-8);}"""}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=131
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
    prev=slug(P[idx-1]) if idx else 'h033-boundary-and-counter.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19 (v0+26)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/cutoff.py · brace/fluid/swallow_flux.py  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H034-H035; identities I131-I%03d'%(start-1))
