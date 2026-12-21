# H096-H098: the other ring's pull and the rear core's stretch, a blind test past the last gap (18, 20), every-step baselines at gaps 10 and 12.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']








ST=J('h096-strain.json'); V=J('h097-v43.json')
E96={'pw':ST['power'],'p':ST['passive_100'],'share':ST['passive_100_stretch_share'],'sg':ST['signs']}
E97={'b':V['blind'],'curve':V['curve'],'thin':V['thin'],'cerr':V['curve_err'],'terr':V['thin_err'],'G1a':V['G1a'],'G1b':V['G1b']}
E98={'e':V['every'],'coarse':V['coarse'],'diff':V['diff'],'s12':V['shift12'],'s85':V['shift85'],'ms':V['model_shift']}
B=V['blind']; f=lambda x:('%.1f'%x) if x is not None else 'none'; pc=lambda x:('%+.2f%%'%(100*x)) if x is not None else 'none'
R18=B['18'].get('interp'); R20=B['20'].get('interp')
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER96=r"""SER=()=>{const G=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y-1)/1*0.75,y0:1,caption:'rear-core aspect at t = 100 against starting gap · blue: the lattice · gold: a passive blob in the front ring\'s strain, exp(2∫e dt)',rows:[['lattice',G.map(g=>[+g,E.p[g].rear_meas,'rgba(26,82,118,.9)']),0.3],['pull only',G.map(g=>[+g,E.p[g].rear_pred,'rgba(196,130,40,.9)']),0.7]]}};"""
SER97=r"""SER=()=>{const pts=[[18,E.b['18']],[20,E.b['20']]].filter(p=>p[1].out==='cross');return {X:x=>(x-16)/6,Y:y=>(y-1000)/800*0.75,y0:1000,caption:'gaps 18 and 20, past every measured gap · blue: 128³ measured · green: the curve extended, sealed · gold: the thin model, sealed',rows:[['measured',pts.map(p=>[p[0],p[1].interp,'rgba(26,82,118,.9)']),0.2],['curve',[[18,E.curve['18'],'rgba(42,120,90,.85)'],[20,E.curve['20'],'rgba(42,120,90,.85)']],0.5],['thin',[[18,E.thin['18'],'rgba(196,130,40,.85)'],[20,E.thin['20'],'rgba(196,130,40,.85)']],0.8]]}};"""
SER98=r"""SER=()=>{return {X:x=>(x-1)/4,Y:y=>y/10*0.75,y0:0,caption:'how much Reynolds number 300 speeds the crossing (steps) · blue: measured every step · gold: the thin model',rows:[['measured',[[1.6,E.s85,'rgba(26,82,118,.9)'],[3.4,E.s12,'rgba(26,82,118,.9)']],0.3],['model',[[1.6,E.ms['8.5'],'rgba(196,130,40,.9)'],[3.4,E.ms['12'],'rgba(196,130,40,.9)']],0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=96,slug='pull-and-stretch',d=E96,title='The Pull and the Stretch',eq='the front ring stretches the rear core along the path (s_zz > 0 there) · integrated pull to t = 100 scales as gap^−2.18 against the measured gap^−2.21 · a passive blob in that pull gives 84% and 92% of the stretch at gaps 8.5 and 10, 61–73% at 12–16',tier='[box · id] · the physics at zero, measured against',
  tag='Most of the stretch is the other ring\'s pull; less of it the further apart they start.',
  eli5='The front smoke ring makes a flow, like a river, and the back ring\'s tube sits in it like a blob of jelly. We worked out from the basic rules how hard that river pulls the jelly long. When the rings start close, the river\'s pull explains most of the stretching we saw. When they start far apart, it explains only about two thirds. So something else stretches the tube too, and matters more when the pull is weak.',
  body=['From the exact filament law (no smoothing), the velocity gradient of the OTHER ring at each core centre: axial stretching s_zz = ∂u_z/∂z and the deviatoric strain e, at t = 0 and integrated along the thin model\'s own path. Nothing fitted; no prediction was written ahead (AMBER).','Direction: s_zz > 0 at the rear core (stretched along the path, as the lattice shows) and < 0 at the front core. Scaling: ∫s_zz dt to t = 100 goes as gap^−2.18, the measured (L − 1) as gap^−2.21; at t = 150, −2.52 against −2.17.','Size: a passive blob held in the strain stretches to exp(2∫e dt). Share of the measured stretch (pred − 1)/(meas − 1) at t = 100: 0.84, 0.92, 0.73, 0.61, 0.66 at gaps 8.5–16. My first summary compared whole aspects (0.91–0.97) and overstated it; the ledger page that counts the figures caught it. The front core also lengthens on the lattice although its s_zz is negative: not explained.'],
  draw=None,
  ids=[('the rear core is stretched along the path (s_zz > 0) at every gap',"['8.5','10','12','14','16'].every(g=>E.sg[g].rear_szz>0)",True),('the integrated pull scales with gap within 0.1 of the measured exponent at t = 100',"Math.abs(E.pw['100_rear_szz']-E.pw['meas_100_L-1'])<0.1",True),('the pull explains at least 80% of the stretch at every gap',"Object.values(E.share).every(v=>v>=0.8)",False)],
  bad="E.sg['12'].rear_szz=-0.001",limits='A passive-blob estimate; the core is not passive. The front core\'s lengthening is not explained.'),
 dict(n=97,slug='blind-far-gaps',d=E97,title='Blind, Past the Last Gap',eq='128³ gaps 18 and 20, never run · measured '+f(R18)+' and '+f(R20)+' · curve extended (sealed): 1197.2, 1476.1 ('+pc(V['curve_err']['18'])+', '+pc(V['curve_err']['20'])+') · thin model (sealed): 1273.1, 1623.4 ('+pc(V['thin_err']['18'])+', '+pc(V['thin_err']['20'])+')',tier='[box · id] · extrapolation, blind',
  tag='Beyond the edge of the map.',
  eli5='This time we guessed races further apart than any we had ever run, so the curve had to be stretched past its end. Two sealed guesses: the curve, and the model. The page shows what happened. They could not both be right at distance 20, because they disagreed by ten percent. In the end neither was: at distance 18 the curve was right and the model a bit too slow, and at distance 20 the back ring faded before it ever caught up.',
  body=['128³ (core 4), gaps 18 and 20 (64³ units), Reynolds number 200, basin detector. Neither gap had been run; both lie beyond 16, the last measured gap.','Predictions written first (G1): G1a, the curve extended from 14–16 (exponent 1.988), within 2%; G1b, the thin model late by 1–5%. The two forecasts differ by 6% at 18 and 10% at 20.','Results: G1a '+('LIT' if V['G1a'] else 'DEAD')+'; G1b '+('LIT' if V['G1b'] else 'DEAD')+' (tombstones 153, 154). Gap 18 crossed at 1209.4: the curve was 1.0% early, inside its 2%; the thin model 5.3% late, just outside its 5%. Gap 20 did not cross by t = 1575, where the curve said 1476: at t = 1500 the rings were still 10 units apart, and the rear ring\'s peak swirl had fallen to 0.42 of the front\'s; the detector lost the rear ring at 1506 (an abrupt drop, AMBER as physics). The detector files gap 20 as "merge"; the rings never met.'],
  draw=None,scale='h097-blind-128-gap-36,h097-blind-128-gap-40',
  ids=[('G1a: the extended curve within 2% at gaps 18 and 20',"E.cerr['18']!==null&&E.cerr['20']!==null&&Math.abs(E.cerr['18'])<=0.02&&Math.abs(E.cerr['20'])<=0.02",bool(V['G1a'])),('G1b: the thin model late by 1–5% at both',"['18','20'].every(g=>E.terr[g]!==null&&E.terr[g]>=0.01&&E.terr[g]<=0.05)",bool(V['G1b'])),('both far runs cross',"E.b['18'].out==='cross'&&E.b['20'].out==='cross'",B['18']['out']=='cross' and B['20']['out']=='cross')],
  bad="E.cerr={'18':0,'20':0}",limits='One grid. At gap 20 the box\'s other copies are 44 cells away along the axis.'),
 dict(n=98,slug='every-step-baselines',d=E98,title='Every-Step Baselines',eq='96³ every step: Re 200 gap 10 367.31 (coarse 369.80) · Re 200 gap 12 527.25 (526.18) · Re 300 gap 12 519.50 (519.82) · Re 300 speeds the crossing by 7.75 at gap 12 and 7.45 at gap 8.5; the model says 7.1 and 1.8',tier='[box · id] · the comparison, on solid ground',
  tag='The Reynolds-number effect is about the same at both gaps; the model\'s is not.',
  eli5='We re-measured the normal-stickiness races carefully, every single step, so the comparison with less-sticky air is fair everywhere. Less-sticky air speeds the rings up by about seven and a half steps at both distances we checked. The model thinks it matters a lot at one distance and hardly at all at the other. The model is wrong about that. Also, one of these races had already been measured carefully weeks ago, and we ran it again by mistake: same answer, wasted time.',
  body=['96³, every lattice step in a window around each crossing, basin detector.','Predictions written first (G3): within 2 of the coarse times. G3a DEAD (tombstone 152): Re 200 gap 10 is 367.31, 2.49 off; v0+37 had already measured it every step (H077, 367.31), and I re-ran it. G3b LIT (+1.07). G3c LIT (−0.32). G3d LIT: the Re 300 shift at gap 12 is 7.75 (sealed 4–9).','Measured every step at both gaps, the shift is 7.45 (gap 8.5) and 7.75 (gap 12): nearly the same. The thin model\'s viscosity term gives 1.8 and 7.1.'],
  draw=None,scale='h099-re200-96-gap-15-every,h099-re200-96-gap-18-every,h099-re300-96-gap-18-every',
  ids=[('G3a: Re 200 gap 10 within 2 of the coarse time',"Math.abs(E.diff.re200_10)<=2",False),('G3b: Re 200 gap 12 within 2',"Math.abs(E.diff.re200_12)<=2",True),('G3d: the Re 300 shift at gap 12 between 4 and 9',"E.s12>=4&&E.s12<=9",True),('the measured shift is within 1 step at gaps 8.5 and 12',"Math.abs(E.s12-E.s85)<=1",True)],
  bad="E.s12=1",limits='Two gaps, one grid, one Reynolds number pair.'),
]
DRAW96=SER96+GEN
DRAW97=SER97+GEN
DRAW98=SER98+GEN
BARS={96:DRAW96,97:DRAW97,98:DRAW98}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=384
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
    prev=slug(P[idx-1]) if idx else 'h095-re200-every-step.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+43)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v43_strain.py · v43.py · PREDICTIONS-v0+43.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H096-H098; identities I384-I%03d'%(start-1))
