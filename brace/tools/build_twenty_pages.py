# H082-H085: 160^3 at gaps 14 and 16, the 128^3 line found, Reynolds number 300, the lateness hunted.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']




V=J('h082-v39.json'); LT=J('h085-lateness.json'); IM=J('h085-images.json'); C128=J('h078-v38.json')['curve128']
E82={'c':V['c160'],'diff':V['C1_diff'],'c128':C128}
E83={'m':V['m128']}
E84={'r':V['re300'],'model':V['re300_model'],'re200':V['re200_96'],'err':V['C3_err'],'shift':V['C3_shift']}
E85={'drv':V['driven'],'drv3':V['driven_re300'],'radii':V['radii16'],'cfit':LT['C_fit'],'img':IM['err_K2'],'k0':IM['K0'],'k2':IM['K2']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER82=r"""SER=()=>{const g=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y-200)/800*0.75,y0:200,caption:'crossing time against gap · front: 128³ over five gaps · back: 160³ at 14 and 16',rows:[['128³',g.map(k=>[+k,E.c128[k],'rgba(42,120,90,.85)']),0.3],['160³',[[14,E.c['14'].interp,'rgba(90,60,150,.85)'],[16,E.c['16'].interp,'rgba(90,60,150,.85)']],0.7]]}};"""
SER83=r"""SER=()=>{const c=o=>o==='cross'?'rgba(26,82,118,.85)':'rgba(192,57,43,.85)';return {X:x=>(x-3.5)/5,Y:y=>y*0.5,y0:0,caption:'outcome by gap · red merge, blue cross · each grid lets the rings through from closer',rows:[['64³',[[6,0.2,c('merge')],[7,0.2,c('merge')],[8,0.2,c('cross')]],0.15],['96³',[[5,0.2,c('merge')],[5.5,0.2,c('merge')],[6,0.2,c('cross')]],0.5],['128³',[[4,0.2,c('merge')],[5,0.2,c('merge')],[5.5,0.2,c('cross')],[6,0.2,c('cross')]],0.85]]}};"""
SER84=r"""SER=()=>{return {X:x=>(x-1)/3,Y:y=>(y-500)/60*0.75,y0:500,caption:'96³ gap 12 crossing time · left: Re 200 · right: Re 300 · gold: the model, sealed first',rows:[['measured',[[1.5,E.re200,'rgba(26,82,118,.85)'],[2.5,E.r.interp,'rgba(26,82,118,.85)']],0.3],['model',[[1.5,546.03,'rgba(196,130,40,.85)'],[2.5,E.model,'rgba(196,130,40,.85)']],0.7]]}};"""
SER85=r"""SER=()=>{return {X:x=>x/1000,Y:y=>(y-4)/10*0.75,y0:4,caption:'ring radius against time, gap 16 · front: measured (front ring grows, rear shrinks) · back: the model · the rear ring is where they part',rows:[['measured',E.radii.flatMap(r=>[[r.t,r.meas_front,'rgba(26,82,118,.85)'],[r.t,r.meas_rear,'rgba(26,82,118,.5)']]),0.3],['model',E.radii.flatMap(r=>[[r.t,r.model_front,'rgba(196,130,40,.85)'],[r.t,r.model_rear,'rgba(196,130,40,.5)']]),0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=82,slug='160-far-curve',d=E82,title='The Far End on a Third Grid',eq='160³ at gaps 14 and 16: 721.8 and 948.5 · 128³: 726.4 and 947.3 · within 5 steps',tier='(torroid · sid) · the converged curve',
  tag='A third grid lands on the same two times.',
  eli5='We tried the two farthest-apart races on an even finer grid. The finer grid said almost the same thing about when the back ring gets through: within about four and a half steps at the closer race and one step at the farther one. Three grids agreeing means the answer is about the smoke rings, not about the grid.',
  body=['160³ (L 2.5, core 5), gaps 14 and 16 in 64³ units, basin detector, Reynolds number 200. Run one at a time: two 160³ runs side by side ran out of memory, and the first was killed and rerun.','Prediction written first (C1): within 5 steps of 128³. LIT: −4.7 at gap 14, +1.2 at gap 16. Gap 14 is close to the edge.','The curve now holds on three grids at 8.5, 10, 12 (96/128/160) and at 14, 16 (96/128/160).'],
  draw=None,scale='h082-basin-160-gap-35,h082-basin-160-gap-40',
  ids=[('C1: 160³ within 5 steps of 128³ at gaps 14 and 16',"['14','16'].every(g=>Math.abs(E.diff[g])<=5)",True),('both 160³ runs cross',"E.c['14'].out==='cross'&&E.c['16'].out==='cross'",True)],
  bad="E.diff['16']=9",limits='Gap 14 sits 0.3 steps inside the tolerance.'),
 dict(n=83,slug='128-merges',d=E83,title='Where 128³ Merges',eq='128³ merges at gaps 4 and 5, crosses from 5.5 · lines: 64³ 7|8, 96³ 5.5|6, 128³ 5|5.5',tier='(torroid · sid) · the line, found',
  tag='The fine grid has a line after all.',
  eli5='We moved the rings closer and closer on the fine grid. At 5 apart and at 4 apart they melted together. So the fine grid has a melting line too, between 5 and 5.5. It is still lower than on the medium grid, but it moved less this time than last time. If it keeps moving less each time, it may settle somewhere just below 5; we cannot tell yet from two moves.',
  body=['128³, gaps 4 and 5 (64³ units), basin detector. Gap 5: closest approach 0.38 cells, then one ring from 112.5. Gap 4: closest 2.36, one ring from 50.','Prediction written first (C2): both merge. LIT.','Line midpoints by grid: 7.5, 5.75, 5.25. The moves shrink, 1.75 then 0.5, but two moves do not show where it settles. AMBER as fluid behaviour.'],
  draw=None,scale='h083-basin-128-gap-8,h083-basin-128-gap-10',
  ids=[('C2: 128³ merges at gaps 4 and 5',"E.m['4'].out==='merge'&&E.m['5'].out==='merge'",True),('the merge comes earlier at the smaller gap',"E.m['4'].first_single<E.m['5'].first_single",True),('the line has stopped moving',"false",False)],
  bad="E.m['5'].out='cross'",limits='Two moves; whether the line settles needs 160³ near 5.'),
 dict(n=84,slug='reynolds-300',d=E84,title='Reynolds Number 300, Forecast First',eq='96³ gap 12 at Re 300: model 538.9 (sealed) · measured 519.8 (−3.5%) · 6.4 steps earlier than Re 200 (model: 7.1)',tier='[box · id] · the viscosity term, tested',
  tag='Less stickiness, a little sooner, by about the amount the model said.',
  eli5='We made the air less sticky and asked the model first how much sooner the back ring would get through. It said 7 steps sooner. The computer said 6. The model was still a bit slow overall, by the same few percent as before, so the stickiness part of the model works and the slowness comes from somewhere else.',
  body=['96³ (L 1.5, core 3), τ 0.51 (ν 1/300, Reynolds number 300), gap 12, basin detector. The model is v0+38\'s (no core smoothing), now a switch in ring_model.py; the switch reproduces the v0+38 numbers exactly.','Prediction written first (C3): within 5% of 538.92 and earlier than Re 200 (526.18) by 2 to 15 steps. LIT: 519.82 (−3.5%), 6.36 earlier.','The model is late by the same amount at both Reynolds numbers, so its viscosity term is not where the lateness lives.'],
  draw=None,scale='h084-re300-96-gap-18',
  ids=[('C3: within 5% of the sealed forecast',"Math.abs(E.err)<=0.05",True),('C3: earlier than Re 200 by 2–15 steps',"E.shift>=2&&E.shift<=15",True),('the model is late here too',"E.model>E.r.interp",True)],
  bad="E.shift=40",limits='One gap, one grid at Re 300.'),
 dict(n=85,slug='lateness',d=E85,title='Hunting the Lateness',eq='measured radii: still 2.0–3.0% late (C4 DEAD) · box copies: no help · one Kelvin constant: drifts 0.00 → 0.40 with gap · unexplained',tier='[box · id] · what it is not',
  tag='Three suspects, three alibis.',
  eli5='The model is always a little slow. We checked three suspects. First: maybe it gets the rings\' sizes wrong. It does get the back ring too small, but when we give it the true sizes it is still slow. Second: the computer box repeats, so copies of the rings push on each other. Adding the copies changed almost nothing. Third: maybe one number in the speed formula is a bit off. But the fix it needs changes from race to race, so it is not one number. The slowness is still a mystery. Our next suspect is that the rings are fat, not thin like the model assumes.',
  body=['Measured radii into the model (C4, sealed first: within 1.5%). DEAD (tombstone 141): 2.0% late at gap 14, 2.9% at 16 (160³), 3.0% at Re 300 (96³), against 2.3–3.7% with the model\'s own radii. The model\'s rear ring does shrink too far (4.9 against 6.6 cells at gap 16). The detector\'s ring order differs between runs; the front ring is now read off the data (the one that has grown).','Copies of the rings 64 and 128 cells along the axis (tombstone 142, nobody asked): crossings move by −0.1 to +5 steps, the wrong way at gaps 12–16.','Solving for the Kelvin constant gap by gap (tombstone 143, nobody asked, fitted so AMBER): −0.01, 0.00, 0.27, 0.40, 0.34 at Re 200 and 0.24 at Re 300. Not one number. The cores are not thin: at gap 16 the core is about 4.8 cells and the rear ring 6.6, a ratio near 0.7, where the thin-ring formula is outside its range.'],
  draw=None,scale='h082-basin-160-gap-35,h082-basin-160-gap-40,h084-re300-96-gap-18',
  ids=[('C4: measured radii bring the model within 1.5%',"Object.values(E.drv).every(v=>Math.abs(v.rel_err)<=0.015)",False),('measured radii reduce the lateness at gap 16',"E.drv['16'].rel_err<(982.58/948.47-1)",True),('the model\'s rear ring ends smaller than the measured one',"E.radii[4].model_rear<E.radii[4].meas_rear",True),('the box copies leave the model late at every gap',"Object.values(E.img).every(v=>v>0.02)",True),('one Kelvin constant fits every gap',"Math.max(...E.cfit.map(c=>c.C))-Math.min(...E.cfit.map(c=>c.C))<0.05",False)],
  bad="E.cfit.forEach(c=>c.C=0.3)",limits='The cause is not found. Fat-core self-speed is the next test.'),
]
DRAW82=SER82+GEN
DRAW83=SER83+GEN
DRAW84=SER84+GEN
DRAW85=SER85+GEN
BARS={82:DRAW82,83:DRAW83,84:DRAW84,85:DRAW85}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=339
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
    prev=slug(P[idx-1]) if idx else 'h081-frozen-pages.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+39)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v39.py · brace/fluid/lateness.py · brace/fluid/images.py · PREDICTIONS-v0+39.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H082-H085; identities I339-I%03d'%(start-1))
