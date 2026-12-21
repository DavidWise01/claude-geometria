# H099-H101: gap 19 blind, gap 20 run twice as long, and why the front core lengthens.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']









V=J('h100-v44.json'); F=J('h102-front.json')
E99={'b':V['gap19'],'fc':V['forecast19'],'th':V['thin19']}
E100={'b':V['gap20'],'ser':V['gap20_series'],'below':V['gap20_ratio_below_quarter'],'lost':V['gap20_lost'],'cl':V['gap20_closest_dz']}
E101={'i':F['int'],'m':F['measured_lnL']}
g20=V['gap20']; lost=V['gap20_lost']; below=V['gap20_ratio_below_quarter']
L20=('crossed at %.1f'%g20['interp']) if g20['out']=='cross' else 'no crossing detected by t = 3150'
W20='from t = 1512.5 to about 1950 the detector sees one region holding both rings\' circulation (1.87) although they were 10 units apart at 1500; afterwards a weak rear ring reappears with 0.56 falling to 0.37 of a circulation'
LOST=''
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER99=r"""SER=()=>{return {X:x=>(x-17)/4,Y:y=>(y-1000)/500*0.75,y0:1000,caption:'gaps 18, 19, 20 on 128³ · blue: crossed · red: met and merged · grey: did not meet · gold: the curve',rows:[['outcome',[[18,1209.37,'rgba(26,82,118,.9)'],[19,E.b.first_single||1343.75,'rgba(192,57,43,.9)'],[20,1575,'rgba(120,120,120,.7)']],0.3],['curve',[[18,1197.19,'rgba(196,130,40,.85)'],[19,E.fc,'rgba(196,130,40,.85)'],[20,1476.14,'rgba(196,130,40,.85)']],0.7]]}};"""
SER100=r"""SER=()=>{return {X:x=>x/3200,Y:y=>y/20*0.75,y0:0,caption:'gap 20, run twice as long · blue: distance between the rings (64³ units) · red: weaker peak ÷ stronger peak ×20',rows:[['distance',E.ser.filter(r=>r.dz!==null).map(r=>[r.t,r.dz,'rgba(26,82,118,.85)']),0.3],['ratio',E.ser.filter(r=>r.ratio!==null).map(r=>[r.t,20*r.ratio,'rgba(192,57,43,.8)']),0.7]]}};"""
SER101=r"""SER=()=>{const G=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y+0.1)/0.6*0.75,y0:-0.1,caption:'front core, t = 100: ln(aspect) measured (blue) against the signed axial stretching from the other ring, its own curvature and the box copies (gold, summed)',rows:[['measured',G.map(g=>[+g,E.m[g]['100'].front,'rgba(26,82,118,.9)']),0.3],['pull sum',G.map(g=>{const s=E.i[g]['100'];return [+g,s.front_other+s.front_self+s.front_copies,'rgba(196,130,40,.9)']}),0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=99,slug='gap-19-meets',d=E99,title='Gap 19: The Detector Runs Out',eq='128³ gap 19, never run · the curve (sealed): 1352.9 · the rings close from 16.4 to 3.3 cells between t = 1300 and 1337.5, then the detector sees one region holding both rings\' circulation · crossing not detected; not ruled out',tier='[box · id] · the edge of the instrument',
  tag='They arrived on time; we could not see what happened next.',
  eli5='We raced the rings from distance 19. The back ring caught up with the front one almost exactly when our curve said it would. But right at that moment our ring-spotter lost track: the back ring had gotten weak, and the spotter decided the two rings were one blob. So we do not know if it slipped through. We have to build a better spotter to find out.',
  body=['128³ (core 4), gap 19 (64³ units), Reynolds number 200, basin detector.','Prediction written first (H3): crosses (detected), within 2% of 1352.87. DEAD by that rule (tombstone 155): the separation fell from 16.4 to 3.3 cells between t = 1300 and 1337.5 while the weaker ring\'s circulation share fell from 0.99 to 0.75; from 1350 one region holds both (1.89). At that closing speed a crossing within the next sample is possible and would not be seen.','The meeting time follows the curve (about 1340–1350 against 1352.87). Whether they pass through is open.'],
  draw=None,scale='h101-blind-128-gap-38',
  ids=[('H3: gap 19 crosses (detected) within 2%',"E.b.out==='cross'",False),('the detector\'s single region appears within 2% of the curve\'s time',"Math.abs(E.b.first_single/E.fc-1)<=0.02",True),('the last two-ring sample had them under 2 units (4 cells) apart',"E.b.closest<2",True)],
  bad="E.b.out='cross'",limits='The basin detector cannot keep a weak ring apart from a strong neighbour.'),
 dict(n=100,slug='gap-20-long',d=E100,title='Gap 20, Twice as Long',eq='128³ gap 20 to t = 3150 (12,600 steps) · '+L20+' · '+W20+LOST,tier='[box · id] · the long wait',
  tag='Twice as long, and the instrument, not the rings, ran out.',
  eli5='Last time we said the back ring at distance 20 faded away before reaching the front one. We ran the race twice as long and looked again. That was wrong: the back ring did not vanish. It got weak, and our ring-spotter started counting both rings as one blob even though they were still far apart. Later the spotter found the weak ring again. So last turn\'s story was the spotter\'s mistake, and we have taken it back.',
  body=['128³, gap 20, Reynolds number 200, 12,600 steps (to t = 3150), both rings\' peak swirl logged at every sample (the detector\'s two-ring rule needs the weaker at least a quarter of the stronger).','Prediction written first (H1): if they cross, before the end with the weaker ring above a quarter. Expectation: they never cross. Result: '+('H1 LIT' if V['H1'] else 'H1 DEAD (tombstone 156)')+'; '+L20+'; '+W20+LOST+'.','This retracts last turn\'s reading of gap 20 (tombstone 156): the rings had not met when the detector "lost" the rear ring; it folded a weak ring into the strong one\'s basin. At gaps 19 and 20 the outcome is undetermined with this detector; gap 18 (two rings throughout) crossed.'],
  draw=None,scale='h100-long-128-gap-40',
  ids=[('H1: gap 20 crosses (detected) inside the long run',"E.b.out==='cross'",bool(V['H1'])),('the detector\'s single region began while the last two-ring sample had them over 15 cells apart',"E.ser.some(r=>r.t>=1499&&r.t<=1501&&r.dz>9)",True),('the logged peaks cover the whole run (every 8th sample shown, to t = 3150)',"E.ser.length>50&&E.ser[E.ser.length-1].t>3000",True)],
  bad="E.b.out=(E.b.out==='cross'?'merge':'cross')",limits='One grid.'),
 dict(n=101,slug='front-core',d=E101,title='The Front Core Is Not Explained',eq='front core at t = 100: measured ln(aspect) +0.20 to +0.42 · signed axial stretching from the other ring −0.05 to +0.03, from its own curvature 0.000, from the box copies +0.001 to +0.003 · rear core: the same signed stretching gives a third of its measured ln(aspect)',tier='[box · id] · what it is not',
  tag='Three pulls, none of them in the right direction.',
  eli5='The front smoke ring\'s tube also gets longer in the direction it travels, but everything we can compute pushes it the other way or not at all: the back ring squeezes it, its own bend does nothing at its middle, and the copies in the repeating box barely touch it. So something we have not modelled is doing it. A good guess: the ring leaves a little tail of spin behind it, and our measure of the tube\'s length is counting the tail.',
  body=['Signed axial stretching D = ∂u_z/∂z − ∂u_r/∂r at each core centre (a blob\'s ln(aspect) grows as ∫D dt), from the exact filament law: the other ring; the ring\'s own Gaussian core on a fine grid with no source at the centre (its curvature part); the box\'s copies 64 and 128 units along the axis. Integrated along the thin model\'s path to t = 100. No prediction written ahead (AMBER).','Front: −0.05 to +0.03 from the other ring, 0.000 from its own curvature, +0.001 to +0.003 from the copies; measured +0.20 to +0.42. Rear: +0.05 to +0.21 from the other ring against measured +0.17 to +0.62.','This narrows H096: the unsigned strain magnitude (shear in any direction) gave 61–92% of the rear\'s stretch; the signed stretch along the path gives about a third. The front core\'s lengthening is unexplained.'],
  draw=None,
  ids=[('the computed sources stretch the front core along the path',"['8.5','10','12','14','16'].every(g=>{const s=E.i[g]['100'];return s.front_other+s.front_self+s.front_copies>0.1})",False),('the front core lengthens on the lattice at every gap',"['8.5','10','12','14','16'].every(g=>E.m[g]['100'].front>0.15)",True),('the curvature term is negligible at the core centre',"['8.5','10','12','14','16'].every(g=>Math.abs(E.i[g]['100'].front_self)<0.005)",True)],
  bad="E.m['12']['100'].front=-0.3",limits='Thin-model path; the half-peak shape measure may count a tail of shed vorticity as core length.'),
]
DRAW99=SER99+GEN
DRAW100=SER100+GEN
DRAW101=SER101+GEN
BARS={99:DRAW99,100:DRAW100,101:DRAW101}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=394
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
    prev=slug(P[idx-1]) if idx else 'h098-every-step-baselines.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+44)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v44_front.py · v44.py · PREDICTIONS-v0+44.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H099-H101; identities I394-I%03d'%(start-1))
