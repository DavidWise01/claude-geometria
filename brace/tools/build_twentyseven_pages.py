# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h105-v46.json'); RG=J('h107-ridge.json'); HD=J('h105-head.json')
E105={'g':V['17.5'],'sha':V['head_sha16'],'ok':V['J1']}
E106={'g':V['18'],'ok':V['J2'],'g175':V['17.5']}
E107={'r':{k:{'corr':v['corr'],'dl':v['dlnL_total'],'iz':v['int_szz'],'win':v['window'],'len0':v['series'][0]['len'],'len1':v['series'][-1]['len']} for k,v in RG.items()}}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER105=r"""SER=()=>{return {X:x=>(x-1100)/200,Y:y=>y*0.5,y0:0,caption:'gap 17.5, never run · gold: the sealed forecast (1140.7) · blue: where the sealed ridge measure saw the pass (1135.6) · grey: the basin detector (1135.4)',rows:[['forecast',[[1140.74,0.3,'rgba(196,130,40,.95)']],0.3],['ridge',[[E.g.mid,0.3,'rgba(26,82,118,.95)']],0.5],['detector',[[E.g.detector.interp,0.3,'rgba(120,120,120,.8)']],0.7]]}};"""
SER106=r"""SER=()=>{return {X:x=>(x-1180)/80,Y:y=>y*0.5,y0:0,caption:'gap 18 · grey: the basin detector\'s crossing (1209.4) · blue: the ridge middle passing (1217.2) · light blue: the ridge tail passing',rows:[['detector',[[E.g.detector.interp,0.3,'rgba(120,120,120,.85)']],0.3],['ridge middle',[[E.g.mid,0.3,'rgba(26,82,118,.95)']],0.5],['ridge tail',[[Math.min(E.g.tail,1258),0.3,'rgba(26,82,118,.45)']],0.7]]}};"""
SER107=r"""SER=()=>{const K=Object.keys(E.r);return {X:x=>(x+0.5)/K.length,Y:y=>(y+1.5)/2*0.75,y0:-1.5,caption:'over each saved window · blue: the change in ln(ridge length) · gold: the front ring\'s pull integrated at the ridge centre · they do not match (gap 20 is the one exception)',rows:[['ln length',K.map((k,i)=>[i,E.r[k].dl,'rgba(26,82,118,.9)']),0.3],['pull',K.map((k,i)=>[i,E.r[k].iz,'rgba(196,130,40,.9)']),0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=105,slug='blind-ridge',d=E105,title='The Ridge Measure, Blind',eq='128³ gap 17.5, never run · forecast (sealed): 1140.7 · the ridge measure (sealed by its file\'s hash, 41ed9185…): passes at 1135.6 · −0.45%',tier='[box · id] · out of sample, for real',
  tag='Last turn\'s after-the-fact measure, frozen and tested on a race it had never seen.',
  eli5='Last time we invented a new way to tell when the stretched back ring passes the front one, but we invented it after looking, which is a bit like drawing the target after shooting the arrow. So this time we locked the method (we even saved a fingerprint of the file so nobody could change it), guessed the answer for a brand-new race at distance 17.5, and ran it. The guess and the answer were less than half a percent apart.',
  body=['128³ (core 4), gap 17.5, Reynolds number 200, swirl maps every 25 steps from lattice step 4100 to 5000.','Predictions written first (J1): the measure is v45_head.py as committed, frozen by the SHA-256 prefix 41ed918546175483 (rechecked after the run: unchanged); the forecast is the power law through 128³\'s 16 and 18, 1140.74. Pass within 2%. LIT: 1135.6, −0.45%. The ridge\'s tail passes at 1200.','The basin detector, which failed from gap 19 on, sees this one too: 1135.4. At 17.5 the two instruments agree within 0.2 steps.'],
  draw=None,scale='h105-blind-128-gap-35',
  ids=[('J1: the sealed ridge measure passes within 2% of the forecast',"Math.abs(E.g.err)<=0.02",True),('the measure\'s file is the sealed one (hash prefix)',"E.sha==='41ed918546175483'",True),('the basin detector agrees within a step',"Math.abs(E.g.detector.interp-E.g.mid)<1",True)],
  bad="E.g.err=0.05",limits='One blind gap, one grid.'),
 dict(n=106,slug='gap-18-anchor',d=E106,title='Gap 18, Re-anchored',eq='128³ gap 18 with maps: the ridge middle passes at 1217.2, the tail at 1275 · the basin detector said 1209.4 · +0.65%',tier='[box · id] · the curve\'s anchor, checked',
  tag='The anchor holds, by a step and a half more than we had it.',
  eli5='Our curve was pinned at distance 18 by the old ring-spotter\'s answer. Since the spotter turned out to be wrong further out, we checked this pin with the new noodle-measure. It moved by less than one percent: the old spotter called it about eight steps early. Our pin was almost exactly right, and the race we guessed blind still comes out within one percent using the new pin.',
  body=['128³, gap 18, rerun with swirl maps every 25 steps from lattice step 4400 to 5300.','Prediction written first (J2): the ridge middle within 1% of the detector\'s 1209.37. LIT: 1217.2 (+0.65%).','So the power law through 16 and 18 that forecast J1 used the detector\'s 1209.37; with 1217.2 it would have said 1146.4 at 17.5, still within 1% of the measured 1135.6 (+0.95%). At 17.5 and 18 the detector and the ridge agree within 1%; from 19 on the detector fails (H099–H103).'],
  draw=None,scale='h106-maps-128-gap-36',
  ids=[('J2: the ridge middle within 1% of the detector at gap 18',"Math.abs(E.g.err)<=0.01",True),('the ridge passes after the detector\'s time',"E.g.mid>E.g.detector.interp",True)],
  bad="E.g.err=-0.03",limits='One run.'),
 dict(n=107,slug='what-makes-the-ridge',d=E107,title='The Pull Does Not Make the Ridge',eq='five runs with maps: over each window the ridge shortens (ln length falls by 0.9–1.2) while the front ring\'s pull at its centre integrates to about zero (stretching before the pass, squeezing after) · the ridge is already 28–52 cells long when the maps begin',tier='[box · id] · a cause ruled out',
  tag='Not this force; and it formed before we started looking.',
  eli5='We checked whether the front ring\'s pull is what stretches the back ring into a noodle. While the noodle is behind, the pull does stretch it a little, and once it gets through, the pull squashes it, so the two cancel out. But the noodle shrinks a lot as it passes, much more than the pull can explain. And the noodle was already long before our pictures started. So the pull is not what makes it, and to see what does, we need pictures from the very beginning of the race.',
  body=['For every saved map in five runs (128³ gaps 17.5, 18, 19, 20; 160³ gap 19): the rear ridge\'s length along the axis and its swirl-weighted centre, and the front ring\'s axial stretching s_zz there from the exact filament law. No prediction written ahead (AMBER).','The ridge shortens over every window (ln length −0.92 to −1.23); the integrated pull is +0.30, −1.24, +0.03, +0.01, +0.03. Only gap 20 matches, where the window runs long after the pass. Step-by-step correlation between pull and stretching rate: −0.13 to 0.78.','The ridge is 28–52 cells long at the first map of every run. Whatever forms it acts earlier than any window saved so far.'],
  draw=None,
  ids=[('the integrated pull matches the ridge\'s change in every run',"Object.values(E.r).every(v=>Math.abs(v.dl-v.iz)<0.2)",False),('the ridge shortens over every window',"Object.values(E.r).every(v=>v.dl<-0.5)",True),('the ridge is already long at the first saved map',"Object.values(E.r).every(v=>v.len0>=25)",True)],
  bad="Object.values(E.r).forEach(v=>v.iz=v.dl)",limits='Windows start late; the pull is from a thin front filament.'),
]
DRAW105=SER105+GEN
DRAW106=SER106+GEN
DRAW107=SER107+GEN
BARS={105:DRAW105,106:DRAW106,107:DRAW107}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=412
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
    prev=slug(P[idx-1]) if idx else 'h104-front-core-not-a-tail.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+46)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v46.py · v46_ridge.py · PREDICTIONS-v0+46.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H105-H107; identities I412-I%03d'%(start-1))
