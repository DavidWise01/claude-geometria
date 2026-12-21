# H093-H095: how the rear core lengthens, a blind test at gaps 13 and 15, Re 200 at gap 8.5 every step.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']







LG=J('h093-lengthen.json'); V=J('h094-v42.json')
E93={'g':LG['gaps'],'abs':LG['abs_t'],'pw':LG['power'],'sf':LG['spread_by_frac'],'sz':LG['spread_by_dz']}
E94={'b':V['blind'],'curve':V['curve'],'thin':V['thin'],'cerr':V['curve_err'],'terr':V['thin_err']}
E95={'e':V['re200'],'coarse':V['coarse'],'diff':V['diff'],'shift':V['shift'],'ms':V['model_shift']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER93=r"""SER=()=>{const G=['8.5','10','12','14','16'],T=['25','50','100','150','200','250'];return {X:x=>x/280,Y:y=>(y-1)/1.6*0.75,y0:1,caption:'rear-core aspect (length along the path ÷ width across) against time, one row per starting gap, 8.5 in front to 16 at the back',rows:G.map((g,i)=>[g+'',T.map(t=>[+t,E.abs[g][t].rear,`rgba(${190-i*30},${70+i*25},${60+i*30},.9)`]),0.1+0.2*i])}};"""
SER94=r"""SER=()=>{return {X:x=>(x-12)/4,Y:y=>(y-560)/340*0.75,y0:560,caption:'gaps 13 and 15, never run before · blue: 160³ measured · green: the curve interpolated, sealed · gold: the thin model, sealed',rows:[['measured',[[13,E.b['13'].interp,'rgba(26,82,118,.9)'],[15,E.b['15'].interp,'rgba(26,82,118,.9)']],0.2],['curve',[[13,E.curve['13'],'rgba(42,120,90,.85)'],[15,E.curve['15'],'rgba(42,120,90,.85)']],0.5],['thin',[[13,E.thin['13'],'rgba(196,130,40,.85)'],[15,E.thin['15'],'rgba(196,130,40,.85)']],0.8]]}};"""
SER95=r"""SER=()=>{return {X:x=>(x-1)/3,Y:y=>(y-262)/16*0.75,y0:262,caption:'96³ gap 8.5 · left: Re 200 coarse and every step · right: Re 300 every step',rows:[['Re 200',[[1.3,E.coarse,'rgba(26,82,118,.5)'],[1.7,E.e.interp,'rgba(26,82,118,.95)']],0.3],['Re 300',[[2.5,266.99,'rgba(192,57,43,.9)']],0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=93,slug='rear-core-lengthens',d=E93,title='How the Rear Core Lengthens',eq='both cores lengthen along the path from about t = 25; the rear more · at fixed time (L − 1) ∝ gap^−2.2 for the rear ring · the closest starts peak near 2.3 and relax before the crossing; far starts keep growing to about 3',tier='(torroid · sid) · the core shape, measured',
  tag='It starts early, and it starts faster the closer the rings begin.',
  eli5='We looked back at the stored pictures of the smoke rings and measured, moment by moment, how stretched each ring\'s tube was. Both tubes start getting longer almost right away, and the back one stretches more. If the rings start close together, the stretching happens fast; if they start far apart, it happens slowly but keeps going for longer. Halve the starting distance and the stretching goes about four to five times faster.',
  body=['128³, gaps 8.5, 10, 12, 14, 16, Reynolds number 200, the runner\'s stored core spreads (swirl-weighted, half-peak region). Aspect L = σ_z/σ_r per ring; the rear ring is the one with the smaller radius at half the crossing time.','By the fraction of the crossing time: the gaps agree early (spread 1.3% at a quarter) and drift apart later (21% at nine tenths). By separation |dZ|: they agree only near |dZ| = 6 (6%). Neither time nor distance alone collapses the whole history.','At fixed absolute time, (L − 1) of the rear core falls with the starting gap about as gap^−2.2 (fits at t = 100 and 150; AMBER). Starting gaps 8.5 and 10 peak (about 2.2–2.3) and relax before crossing; 14 and 16 are still growing at crossing (2.0, 2.2; by |dZ| = 4, 2.6 and 3.3).'],
  draw=None,
  ids=[('the rear core lengthens more than the front at crossing, every gap',"['8.5','10','12','14','16'].every(g=>E.g[g].L_rear_at_cross>E.g[g].L_front_at_cross)",True),('at t = 100 the rear lengthening falls with the starting gap',"['8.5','10','12','14','16'].map(g=>E.abs[g]['100'].rear).every((v,i,a)=>i===0||v<a[i-1])",True),('lengthening follows the fraction of crossing time all the way (spread under 5% at 0.9)',"E.sf['0.9'][0]<0.05",False)],
  bad="E.abs['16']['100'].rear=3",limits='The spread is measured over the half-peak region only; the exponent is a two-time fit (AMBER).'),
 dict(n=94,slug='blind-gaps',d=E94,title='Blind: Gaps 13 and 15',eq='160³, never run before · measured 620.5 and 829.5 · the curve, sealed: 622.98, 833.21 · the thin model, sealed: 639.51, 856.87',tier='[box · id] · out of sample, for real',
  tag='Two gaps nobody had run, forecast before the first step.',
  eli5='This time we picked two races nobody had ever run, at distances 13 and 15, and wrote down two guesses before the computer started: one from the curve drawn through the other races, one from the model. Then we ran them on the finest grid. The curve guess was right to less than half a percent, both times. The model guess was about three percent slow, just as it always is, and we had said so.',
  body=['160³ (core 5), gaps 13 and 15 (64³ units), Reynolds number 200, basin detector. Neither gap had been run on any grid.','Predictions written first (F1): F1a, the crossing curve interpolated as a power law between 128³\'s neighbours, within 1.5% at both; F1b, the thin model late at both by 1–5%.','Both LIT. The curve: +0.40% and +0.45% (2.5 and 3.7 steps). The thin model: +3.1% and +3.3%, inside its band. The curve was drawn from 128³ and checked on 160³, so it carries across grids as well as between gaps.'],
  draw=None,scale='h094-blind-160-gap-32.5,h094-blind-160-gap-37.5',
  ids=[('F1a: the interpolated curve within 1.5% at gaps 13 and 15',"Math.abs(E.cerr['13'])<=0.015&&Math.abs(E.cerr['15'])<=0.015",True),('F1b: the thin model late by 1–5% at both',"['13','15'].every(g=>E.terr[g]>=0.01&&E.terr[g]<=0.05)",True),('both blind runs cross',"E.b['13'].out==='cross'&&E.b['15'].out==='cross'",True)],
  bad="E.cerr['13']=0.2;E.terr['13']=-0.3",limits='Two gaps, one grid.'),
 dict(n=95,slug='re200-every-step',d=E95,title='The Baseline Was Two Steps Off',eq='96³ Re 200 gap 8.5 every step: 274.44 (coarse: 272.47) · Re 300 every step: 266.99 · shift 7.45 (the model: 1.8)',tier='[box · id] · the comparison, remeasured',
  tag='Last turn\'s yardstick had a nick in it.',
  eli5='To see how much less sticky air speeds up the rings, we compare two races: normal and less sticky. Last time we measured the less-sticky race very carefully, but the normal race only roughly. Now we measured the normal one carefully too, and it was two steps different from the rough number. So the less-sticky air speeds the rings up by about seven and a half steps, four times what the model says.',
  body=['96³, τ 0.515, gap 8.5, every lattice step from 560 to 680, basin detector.','Prediction written first (F3): within 1 of the coarse 272.47, so the Re 300 shift stays 4.5–6.5. DEAD (tombstone 151): 274.44 (+1.97); the shift is 7.45.','The every-20 interpolation was 0.3 off at Re 300 and 2.0 off here: its error depends on where the samples fall.'],
  draw=None,scale='h096-re200-96-gap-12.75-every',
  ids=[('F3: within 1 of the coarse time',"Math.abs(E.diff)<=1",False),('Re 300 is earlier than Re 200 at gap 8.5',"E.shift>0",True),('the shift is more than three times the model\'s',"E.shift>3*E.ms",True)],
  bad="E.shift=-2",limits='One run each; the shift at other gaps rests on coarse Re 200 times.'),
]
DRAW93=SER93+GEN
DRAW94=SER94+GEN
DRAW95=SER95+GEN
BARS={93:DRAW93,94:DRAW94,95:DRAW95}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=375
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
    prev=slug(P[idx-1]) if idx else 'h092-re300-every-step.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+42)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v42_lengthen.py · v42.py · PREDICTIONS-v0+42.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H093-H095; identities I375-I%03d'%(start-1))
