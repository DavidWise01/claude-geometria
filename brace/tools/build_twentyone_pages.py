# H086-H089: thick cores, what the lattice cores do, Re 300 at gap 8.5, the 160^3 line and the ring order.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']





TK=J('h086-thick.json'); CO=J('h086-cores.json'); ST=J('h087-stretch.json'); V=J('h089-v40.json')
E86={'meas':TK['meas'],'thin':TK['thin'],'ts':TK['thick_self'],'tm':TK['thick_mutual'],'th':TK['thick'],'err':TK['thick_err'],'C':TK['C_table']}
E87={'c':CO['cases'],'st':ST['stretch'],'sterr':ST['err'],'meas':ST['meas']}
E88={'r':V['re300_85'],'err':V['D3_err'],'shift':V['D3_shift'],'mshift':V['model_shift'],'r12':V['re300_12']}
E89={'l':V['l160'],'order':V['order'],'self':V['D4']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER86=r"""SER=()=>{const g=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y-200)/1100*0.75,y0:200,caption:'crossing time against gap · front: measured (128³) · then the thin model · then fat cores (self and mutual) — fatter is slower',rows:[['measured',g.map(k=>[+k,E.meas[k],'rgba(26,82,118,.85)']),0.15],['thin',g.map(k=>[+k,E.thin[k],'rgba(196,130,40,.85)']),0.45],['thick',g.map(k=>[+k,E.th[k],'rgba(192,57,43,.8)']),0.8]]}};"""
SER87=r"""SER=()=>{const k=['14','16'];return {X:x=>(x-12)/6,Y:y=>(y-2)/10*0.75,y0:2,caption:'core size at crossing (64³ units) · front: front ring radial and axial · back: rear ring radial and axial · gold: diffusion alone',rows:[['front',k.flatMap(g=>[[+g,E.c[g].at_cross.front_ar,'rgba(26,82,118,.9)'],[+g+0.4,E.c[g].at_cross.front_az,'rgba(26,82,118,.45)']]),0.2],['rear',k.flatMap(g=>[[+g,E.c[g].at_cross.rear_ar,'rgba(192,57,43,.9)'],[+g+0.4,E.c[g].at_cross.rear_az,'rgba(192,57,43,.45)']]),0.5],['model',k.map(g=>[+g+0.2,E.c[g].at_cross.model_a,'rgba(196,163,90,.95)']),0.8]]}};"""
SER88=r"""SER=()=>{return {X:x=>(x-1)/3,Y:y=>(y-250)/60*0.75,y0:250,caption:'96³ gap 8.5 · left Re 200, right Re 300 · blue measured, gold the thin model sealed first',rows:[['measured',[[1.5,272.47,'rgba(26,82,118,.85)'],[2.5,E.r.interp,'rgba(26,82,118,.85)']],0.3],['model',[[1.5,285.11,'rgba(196,130,40,.85)'],[2.5,283.3,'rgba(196,130,40,.85)']],0.7]]}};"""
SER89=r"""SER=()=>{const c=o=>o==='cross'?'rgba(26,82,118,.85)':'rgba(192,57,43,.85)';return {X:x=>(x-3.5)/5,Y:y=>y*0.5,y0:0,caption:'outcome by gap on four grids · red merge, blue cross · 160³ crosses even at 5',rows:[['64³',[[6,0.2,c('merge')],[7,0.2,c('merge')],[8,0.2,c('cross')]],0.1],['96³',[[5,0.2,c('merge')],[5.5,0.2,c('merge')],[6,0.2,c('cross')]],0.37],['128³',[[4,0.2,c('merge')],[5,0.2,c('merge')],[5.5,0.2,c('cross')]],0.63],['160³',[[5,0.2,c(E.l['5'].out)],[5.5,0.2,c(E.l['5.5'].out)]],0.9]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=86,slug='thick-cores',d=E86,title='Fat Round Cores Are Slower',eq='Gaussian cores in full: 23% and 33% late at gaps 14 and 16 (thin model: 2.3%, 3.7%) · self-speed constant C(a/R) from 0.56 to 1.17 · thin limit 0.5597 against 0.558',tier='[box · id] · the physics at zero, tested',
  tag='The cores are thick, and making them thick in the model makes it worse.',
  eli5='Our model pretended each smoke ring was a skinny wire. Real ones are fat. So we built a model where every ring is a fat, round tube of spin, and computed how fast a fat ring moves by adding up the push from every bit of it on every other bit. Fat round rings turned out to be slower, and the model got much later, not earlier. I guessed that would happen and wrote it down first. So the real rings are not fat and round.',
  body=['thick_model.py: each core a Gaussian; self-speed measured on two staggered fine grids (targets half a cell off the sources) as the speed of the impulse centre, including the 2r(z − Z)u_r term; mutual field averaged over 8×8 Gauss–Hermite points per core. Thin limit: C = 0.5597 at a/R = 0.005 (the thin-ring constant is 0.558). Two errors of mine were caught by that check on the way: dropping the self-terms (C about 1.9) and leaving out the impulse term (C = 1.559). Control: thin parts in this code reproduce 742.83 and 982.58 exactly.','Prediction written first (D1), with my expectation that it fails: within 1.5% at 14 and 16. DEAD (tombstone 144): 893.0 and 1260.4 (+23%, +33%). Fat self-speed alone: +16%, +22%. Fat mutual field alone: +6%, +9%.','C(a/R) rises from 0.56 (thin) to 1.17 at a/R = 0.8: a fat round ring is slower.'],
  draw=None,
  ids=[('D1: the thick-core model is within 1.5% at gaps 14 and 16',"Math.abs(E.err['14'])<=0.015&&Math.abs(E.err['16'])<=0.015",False),('the construction reaches the thin-ring constant in the thin limit',"Math.abs(E.C['0.005']-0.558)<0.005",True),('fat cores are slower at every gap',"['8.5','10','12','14','16'].every(g=>E.th[g]>E.thin[g])",True),('C rises with a/R',"E.C['0.8']>E.C['0.3']&&E.C['0.3']>E.C['0.01']",True)],
  bad="E.C['0.005']=1.559",limits='The core is assumed round and Gaussian throughout; H087 shows it is not.'),
 dict(n=87,slug='oval-cores',d=E87,title='The Cores Are Oval',eq='measured cores at crossing: front 3.7–3.9 radial; rear 4.7–5.2 radial, 9.4–10.8 along the axis · diffusion alone: 4.3–4.8 · model with measured radii and radial core sizes: −0.1%, +0.2%',tier='[box · id] · what the lattice actually does',
  tag='Feed the model the core size the lattice shows, across the ring, and it lands on the measurement.',
  eli5='We measured how fat each smoke ring\'s tube really is in the computer. Across the tube, the front ring is skinnier than our model thought and the back ring only a little fatter, but the back ring\'s tube is stretched long along the direction it travels, like a squashed doughnut seen from the side. When we told the model the real sizes across the tube, it guessed the passing time almost perfectly, within a fifth of a percent. We picked "across the tube" after seeing three choices, so we still have to prove it fairly.',
  body=['The runner\'s core shape is the swirl-weighted spread over the half-peak region; for a round Gaussian that spread is 0.3917 a (checked: 1.95 cells at t = 0 on 160³ for a = 5). So a_r = σ_r/0.3917 and a_z = σ_z/0.3917, per ring, every sample.','Model driven by the measured radii and the measured core size per ring, three readings of an oval (nobody asked): radial a_r −0.1% (gap 14), +0.2% (gap 16), +1.6% (Re 300, gap 12); the geometric mean and the axial size never cross at gap 14 or 16 inside the run. Chosen after seeing: AMBER.','First-principles stretching (D5, sealed first: a² = (a0² + 4νt) R0/R per ring): DEAD (tombstone 145), 12% and 16% late. The model fattens the rear core across; the lattice\'s rear core keeps its volume by lengthening along the axis.'],
  draw=None,scale='h082-basin-160-gap-35,h082-basin-160-gap-40,h084-re300-96-gap-18',
  ids=[('driven by measured radii and radial core size: within 0.5% at gaps 14 and 16 (AMBER, chosen after)',"Math.abs(E.c['14'].radial_err)<=0.005&&Math.abs(E.c['16'].radial_err)<=0.005",True),('the front core is thinner across than diffusion gives',"['14','16'].every(g=>E.c[g].at_cross.front_ar<E.c[g].at_cross.model_a)",True),('the rear core is about twice as long along the axis as across',"['14','16'].every(g=>E.c[g].at_cross.rear_az>1.8*E.c[g].at_cross.rear_ar)",True),('D5: stretching alone within 1.5%',"Math.abs(E.sterr['14'])<=0.015&&Math.abs(E.sterr['16'])<=0.015",False)],
  bad="E.c['16'].radial_err=0.05",limits='Post hoc. A model that predicts the oval cores from first principles does not exist yet.'),
 dict(n=88,slug='reynolds-300-gap-85',d=E88,title='Reynolds Number 300 at Gap 8.5',eq='96³: 267.3 measured, 283.3 sealed (−5.65%) · 5.2 steps earlier than Re 200 (model: 1.8)',tier='[box · id] · the viscosity term, second gap',
  tag='Just outside the line I drew.',
  eli5='We made the air less sticky again, this time with the rings closer together, and wrote down the model\'s guess first. The rings passed a little sooner than at normal stickiness, as expected, but the model\'s guess was 5.65 percent too slow, and the rule I wrote was 5 percent. So it failed, narrowly. The less-sticky air also helped more than the model said it would.',
  body=['96³, τ 0.51 (Reynolds number 300), gap 8.5, basin detector, sampled every 20 lattice steps (8.9 time units).','Prediction written first (D3): within 5% of 283.30 and 0–6 steps earlier than Re 200 (272.47). The shift holds (5.17); the 5% does not (−5.65%). DEAD (tombstone 146). The bracket 266.7–275.6 straddles the 5% line, so a finer sample could move it.','At gap 12 the Reynolds-number shift matched the model (6.4 against 7.1); at gap 8.5 it is nearly three times the model\'s (5.2 against 1.8).'],
  draw=None,scale='h088-re300-96-gap-12.75',
  ids=[('D3: within 5% of the sealed forecast',"Math.abs(E.err)<=0.05",False),('D3: 0 to 6 steps earlier than Re 200',"E.shift>=0&&E.shift<=6",True),('the shift is larger than the model\'s at gap 8.5',"E.shift>E.mshift",True)],
  bad="E.shift=-3",limits='One run, coarse sampling at the crossing.'),
 dict(n=89,slug='160-line-ring-order',d=E89,title='No Line Holds; The Front Ring First',eq='160³ crosses at gaps 5 and 5.5 (closest 0.02 cells at 5) · lines: 7|8, 5.5|6, 5|5.5, below 5 · ring order fixed: front ring = the one that has grown, checked in the gate',tier='(torroid · sid) · a fourth grid · [box · id] · the record',
  tag='Every finer grid lets them through from closer.',
  eli5='On the finest grid yet, the smoke rings got through each other even from 5 apart, where every coarser grid had them melt. They only just made it, missing by a sliver. So far, every time we look closer, the melting line moves. Also: the computer sometimes listed the back ring first and confused me last time. Now a rule says the front ring is always the one that grew, and a robot checks every file, including a fake one listed backwards, which it must fix.',
  body=['160³ (core 5), gaps 5 and 5.5, basin detector. Prediction written first (D2): 5 merges, 5.5 crosses. DEAD (tombstone 147): both cross; closest approaches 0.02 and 0.06 cells.','The merge line by grid: 7|8, 5.5|6, 5|5.5, below 5. It has moved at every refinement. At Reynolds number 200 it is read as a grid property (AMBER) until one holds.','Ring order (D4): brace/fluid/ringorder.py picks the front ring as the larger one at half the crossing time; the runner now records it; tools/ring_order_check.py, a required step, runs a known-swapped input first (it must be reordered) and then checks every evidence file with radii. Detector order was rear-first in 3 of 8 files.'],
  draw=None,scale='h087-basin-160-gap-12.5,h087-basin-160-gap-13.75',
  ids=[('D2: 160³ merges at gap 5',"E.l['5'].out==='merge'",False),('160³ crosses at 5 and 5.5',"E.l['5'].out==='cross'&&E.l['5.5'].out==='cross'",True),('D4: the ring-order self-test passes',"E.self===true",True),('the detector listed the rear ring first in some files',"E.order.some(o=>o.front===1)",True)],
  bad="E.l['5'].out='merge'",limits='Below 5 on 160³ is not tested; the closest approach at 5 is 0.02 cells.'),
]
DRAW86=SER86+GEN
DRAW87=SER87+GEN
DRAW88=SER88+GEN
DRAW89=SER89+GEN
BARS={86:DRAW86,87:DRAW87,88:DRAW88,89:DRAW89}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=352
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
    prev=slug(P[idx-1]) if idx else 'h085-lateness.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+40)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/thick_model.py · v40_thick.py · v40_cores.py · v40_stretch.py · v40.py · ringorder.py · PREDICTIONS-v0+40.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H086-H089; identities I352-I%03d'%(start-1))
