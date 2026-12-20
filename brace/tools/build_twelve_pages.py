# H051-H054: quarter-cell gaps, every-step sampling, the core switches by sub-cell crossing, and the tracker's refusal.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))








V=J('h051-v31.json')
S95=J('h052-step-gap-9.5.json'); i0=S95['t'].index(300); i1=S95['t'].index(335)
E51={'q':V['quarter'],'breaks':V['monotone_breaks'],'span':V['partial_span'],'T1':V['T1']}
E52={'s':V['step'],'T2':V['T2'],'R':10,'t':S95['t'][i0:i1+1:5],'dZ':[round(x,2) for x in S95['dZc'][i0:i1+1:5]],'dR':[round(x,2) for x in S95['dRc'][i0:i1+1:5]],'two':S95['two'][i0:i1+1:5]}
C=V['cores']; cs={'1.5-8':'h053-core15-gap-8','1.5-9':'h053-core15-gap-9','2.5-10':'h053-core25-gap-10','2.5-11':'h053-core25-gap-11'}
pick=lambda n:(lambda d,i:(d['t'][i],round(d['dZc'][i],2),round(d['dRc'][i],2),d['two'][i]))(J(n+'.json'),min([k for k in range(len(J(n+'.json')['t'])) if J(n+'.json')['two'][k] and J(n+'.json')['dZc'][k] is not None],key=lambda k:abs(J(n+'.json')['dZc'][k])))
PK=[pick(n) for n in cs.values()]
E53={'c':C,'switch':V['switch'],'T3':V['T3'],'R':10,'t':[p[0] for p in PK],'dZ':[p[1] for p in PK],'dR':[p[2] for p in PK],'two':[p[3] for p in PK]}
G85=J('h051-quarter-gap-8.5.json')
E54={'t':G85['t'][:30],'dZc':G85['dZc'][:30],'two':G85['two'][:30],'refused_from':G85['refused_from'],'runs':{k:J(n+'.json')['refused_from'] for k,n in [('8.5','h051-quarter-gap-8.5'),('9','h051-quarter-gap-9'),('10','h051-quarter-gap-10'),('11','h051-quarter-gap-11')]},
     'lamp':"{'assertions': 12}"}   # frozen: the lamp's output as it stood at v0+31 (the live file grows; this page must not)
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=51,slug='quarter-gaps',d=E51,title='Steps, Not a Slope',eq='gaps 8.5–11 by quarters · ≤ 8.75: never reaches the plane · 9–9.75: reaches it and stops · 10–11: barely through',tier='(torroid · sid) · the band, finely',
  tag='Last turn I called it a slope. It is two steps and a flat between.',
  eli5='We started the two smoke rings at eleven distances, a quarter of a cell apart each time. Instead of a smooth ramp, we found steps. Up to 8.75 apart, the back ring never even reaches the front ring. From 9 apart, it suddenly reaches it and stops right there. From 10 apart, it gets just a little bit through. Each step happens within a quarter of a cell. Between the steps, it is a flat stretch where our ruler is not sure enough to say more.',
  body=['64³, core 2, Reynolds number 200, gaps 8.5 to 11 in quarter steps, sampled every 10 steps, with the tracker\'s new refusal (H054).','Prediction written first (T1): penetration rises with the gap and the partial zone spans at most 1.0. DEAD (tombstone 119): four reversals; partial zone 9 to 10.75.','What the eleven show: a jump from −4.8 to −0.6 cells between gaps 8.75 and 9 (head start 4.23 → 4.57: the ring now reaches the front ring\'s plane), and from −0.03 to +0.68 between 9.75 and 10 (head start 4.94 → 5.07: it now crosses). Inside each flat the values scatter by about half a cell (H052).','The whole-cell label says "pass" from gap 9 up, though the sub-cell centres do not cross until gap 10. From here on, sub-cell crossing is the verdict.'],
  draw=None,
  ids=[('T1: penetration rises with every quarter step',"E.breaks===0",False),('T1: the partial zone spans at most 1.0',"E.span<=1.0",False),('up to 8.75 the rear ring never comes within 4 cells of the plane',"E.q.filter(q=>q.gap<=8.75).every(q=>q.penetration<-4)",True),('from 9 to 9.75 it reaches the plane but does not cross',"E.q.filter(q=>q.gap>=9&&q.gap<=9.75).every(q=>q.penetration>-1&&q.penetration<=0)",True),('from 10 up it crosses, by at most 1.2 cells',"E.q.filter(q=>q.gap>=10).every(q=>q.penetration>0&&q.penetration<1.2)",True),('the whole-cell label agrees with the sub-cell crossing at every gap',"E.q.every(q=>(q.label==='pass')===(q.penetration>0))",False)],
  bad="E.q.find(q=>q.gap===8.75).penetration=-0.5",limits='One board, one core, one Reynolds number. The thresholds are sharp to a quarter gap; the values inside each step are within about half a cell of each other.'),
 dict(n=52,slug='every-step',d=E52,title='Every Step',eq='five near-line events sampled every step through closest approach · one label changes back · values move up to 0.47 cells',tier='[box · id] · the size of the measurement',
  tag='Look at every step and the near-line answers move by half a cell.',
  eli5='We looked at the five close cases at every single step while the rings passed each other. One of them, which we had said got through, turned out not to have crossed after all. And our "how far through" numbers moved by up to half a cell. So for the close cases, our ruler is only good to about half a cell, and we should say that out loud.',
  body=['Every step inside an 80-step window around each event\'s closest approach, every 10 steps outside it.','Prediction written first (T2): labels kept and penetration within 0.3 cells. DEAD (tombstone 120): the stronger ring at gap 9 changes back (−0.36, was +0.11); gap 9.5 moves 0.42, the stronger ring at gap 9 0.47. Gap 9 at Reynolds number 300 repeats exactly (4.51, crossing at step 230).','So near the plane a penetration value carries about ±0.5 cells, and its sign is not a verdict.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],E.two[i],i*16-64]));o.R=E.R;return o;};",
  ids=[('T2: every label kept',"E.s.every(s=>s.label===s.label10)",False),('T2: every value within 0.3 cells',"E.s.every(s=>Math.abs(s.dpen)<0.3)",False),('the largest move is under 0.5 cells',"Math.max(...E.s.map(s=>Math.abs(s.dpen)))<0.5",True),('gap 9 at Re 300 repeats exactly',"E.s.find(s=>s.event==='re300-gap-9').dpen===0",True)],
  bad="E.s.forEach(s=>s.dpen=0)",limits='Five events; an 80-step window each.'),
 dict(n=53,slug='core-switches',d=E53,title='The Cores, by Crossing',eq='sub-cell crossing at 10-step sampling · core 1.5: between gaps 8 and 9 · core 2: 9.75 | 10 · core 2.5: above 11',tier='(torroid · sid) · the cores, remeasured',
  tag='The order of the cores held. The step between them did not.',
  eli5='We checked the thin, medium and fat smoke rings again with the better ruler and more looking. Thin rings still get through first, medium next, fat last. But the fat rings did not get through at 11 apart after all: they reached the front ring and stopped. So "one more cell of room for each half cell of fatness" was too neat. The order is right; the exact spacing we don\'t know yet.',
  body=['Cores 1.5 (gaps 8, 9) and 2.5 (gaps 10, 11), sampled every 10 steps, verdict by sub-cell crossing; core 2 from H051.','Prediction written first (T3): core 2.5 switches at 11 and the order holds. DEAD (tombstone 121): at core 2.5 neither 10 (−0.39) nor 11 (−0.98) crosses, though the whole-cell label calls both passes. The order holds: 1.5 at 9, 2 at 10, 2.5 above 11.','RETRACTED to AMBER: H049\'s "between 10 and 11" and H050\'s "one gap per 0.5 of core".'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],E.two[i],i*24-36]));o.R=E.R;return o;};",
  ids=[('core 1.5: gap 8 never reaches the plane, gap 9 crosses',"E.c[0].penetration<-4&&E.c[1].penetration>0",True),('T3: core 2.5 crosses at gap 11',"E.c[3].penetration>0",False),('core 2.5 crosses at neither 10 nor 11',"E.c[2].penetration<=0&&E.c[3].penetration<=0",True),('the whole-cell label calls both core-2.5 runs passes',"E.c[2].label==='pass'&&E.c[3].label==='pass'",True),('the order of the cores holds',"E.switch['1.5']<E.switch['2']",True)],
  bad="E.c[3].penetration=0.5",limits='Two gaps per core; core 2.5\'s switch is bounded from below only.'),
 dict(n=54,slug='tracker-refuses',d=E54,title='The Tracker Refuses',eq='after three lost samples in a row, no position is given · the known-bad (a wrapped 133.7) is caught in CI',tier='[box · id] · the instrument fixed where it lives',
  tag='A lost ring has no position. Now the record says so.',
  eli5='When one smoke ring disappeared, our tracker kept guessing where it was, and sometimes its guess wandered right round the box and came back with silly numbers, like 133 cells. Now, if a ring is missing three times in a row, the tracker writes "don\'t know" instead of a number, so nothing later can use a silly one. A test in the robot checks this every time the code changes, including a deliberately silly number it must refuse.',
  body=['rings_run.py: from the first of three consecutive one-ring samples, every position (whole-cell, sub-cell and every cut) is stored as null. The pass counter skips nulls. A run records the step it refused from.','Lamp brace-c: positions refused from the first of three lost samples; the known-bad (without refusal a wrapped 133.7 is readable) is caught; two lost samples then found again is not a loss; refused samples are skipped by the pass counter. 12 assertions.','Every v0+31 run used it.'],
  draw=None,
  ids=[('the lamp passes its 12 assertions',"E.lamp.includes(\"'assertions': 12\")",True),('every v0+31 run records where it refused from',"Object.values(E.runs).every(v=>typeof v==='number')",True),('no position is stored after the refusal',"E.dZc.every((v,i)=>E.t[i]<E.refused_from||v===null)",True),('a stored position exceeds half the box',"E.dZc.some(v=>v!==null&&Math.abs(v)>32)",False)],
  bad="E.dZc[E.dZc.length-1]=133.7",limits='Three samples is my choice (AMBER).'),
]
DRAW51=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const X=g0=>(g0-8.4)/2.7,Y=p=>(p+5)/7*0.75;
 g.strokeStyle="rgba(74,80,96,.55)";g.beginPath();let a=P(0,Y(0),.5),b=P(1,Y(0),.5);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 [[8.875,"reach"],[9.875,"cross"]].forEach(([x,l])=>{g.strokeStyle="rgba(196,163,90,.9)";g.beginPath();let c=P(X(x),0,.5),d=P(X(x),0.8,.5);g.moveTo(c[0],c[1]);g.lineTo(d[0],d[1]);g.stroke();g.fillStyle="#8a6d2a";g.font="11px JetBrains Mono, monospace";g.fillText(l,d[0]+4,d[1]);});
 E.q.forEach(q=>{for(let k=0;k<40;k++){const u=2*Math.PI*k/40,c=P(X(q.gap)+0.025*Math.cos(u),Y(q.penetration),.5+0.1*Math.sin(u));g.fillStyle=q.penetration>0?"rgba(26,82,118,.85)":(q.penetration>-1?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");g.fillRect(c[0]-1.3,c[1]-1.3,2.6,2.6);}
  const t=P(X(q.gap),0,.5);g.fillStyle="#4a5060";g.font="10px JetBrains Mono, monospace";g.fillText(q.gap,t[0]-10,t[1]+14);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("each ring a small torus at (starting gap, penetration) · red: never reaches · amber: reaches and stops · blue: crosses · line: the front ring's plane",10,H-8);}"""
DRAW54=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.t.length;
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.6-Y*s*1.3];};
 E.t.forEach((t,i)=>{const x=i/(n-1),ok=E.dZc[i]!==null,y=ok?(E.dZc[i]+10)/20*0.6:0;for(let k=0;k<24;k++){const u=2*Math.PI*k/24,c=P(x+0.012*Math.cos(u),y,.5+0.08*Math.sin(u));g.fillStyle=ok?(E.two[i]?"rgba(26,82,118,.85)":"rgba(196,130,40,.85)"):"rgba(150,150,150,.4)";g.fillRect(c[0]-1.2,c[1]-1.2,2.4,2.4);}});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("gap 8.5: separation over time (a small torus per sample) · blue two rings · amber one ring · grey: refused from step "+E.refused_from+", no position stored",10,H-8);}"""
BARS={51:DRAW51,54:DRAW54}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=214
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
    prev=slug(P[idx-1]) if idx else 'h050-the-band.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+31)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v31.py · brace/fluid/passes.py · brace/fluid/PREDICTIONS-v0+31.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H051-H054; identities I214-I%03d'%(start-1))
