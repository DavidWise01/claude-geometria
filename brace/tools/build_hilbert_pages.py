# H021-H023: the leapfrog run read in Jacobi coordinates and in Hilbert space. Same form as H001-H020.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
L=json.load(open(os.path.join(EV,'h021-leapfrog.json'))); j=L['jacobi']
first_single=next(t for t,v in zip(j['t'],j['two_rings']) if not v)
E21={'nu':L['nu'],'Re':L['Re'],'d0':L['d0'],'R0':L['R0'],'a':L['a'],'t':j['t'],'dZ':j['dZ'],'dR':j['dR'],'Zmean':j['Zmean'],'Rmean':j['Rmean'],'two':j['two_rings'],'first_single':first_single,'umax':L['umax']}
E22={'nu':L['nu'],'t':j['t'],'E':L['energy'],'Omega':L['enstrophy'],'parseval_max_rel':L['parseval_max_rel'],'ratio_mean':L['balance_ratio_mean'],'ratio_min':L['balance_ratio_min'],'ratio_max':L['balance_ratio_max']}
E23={'t':L['shell_t'],'shell':L['shell'],'E_at':[L['energy'][j['t'].index(t)] for t in L['shell_t']]}
DRAW={
'h021':r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+60);return[W/2+X*s*1.15,H/2-Y*s*1.15,Z];};
 const idx=[0,2,4,6,8];const col=[[196,163,90],[26,82,118]];const pts=[];
 idx.forEach((i,n)=>{if(i>=E.t.length)return;const z0=n*14-28,R=[E.Rmean[i]+E.dR[i]/2,E.Rmean[i]-E.dR[i]/2],zz=[E.dZ[i]/2,-E.dZ[i]/2];
  [0,1].forEach(k=>{if(k===1&&!E.two[i])return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.6;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";idx.forEach((i,n)=>{if(i>=E.t.length)return;const q=P(26,n*14-28,0);g.fillText("t="+E.t[i]+(E.two[i]?"":" (one ring)"),q[0],q[1]);});
 g.fillText("measured rings at five moments, drawn as tori at their measured radius and separation · gold = ring A, blue = ring B",10,H-8);}''',
'h022':r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.t.length;
 const P=(x,y,z)=>{x-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.7/(Z+3);return[W/2+X*s*1.2,H*0.72-Y*s*1.2,Z];};
 const E0=E.E[0],O0=E.Omega[0];const line=(arr,norm,z,c)=>{g.strokeStyle=c;g.lineWidth=2.5;g.beginPath();arr.forEach((v,i)=>{const q=P(i/(n-1),v/norm*0.8,z);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();};
 const dE=E.E.map((v,i)=>i&&i<n-1?-(E.E[i+1]-E.E[i-1])/(E.t[i+1]-E.t[i-1]):null),nO=E.Omega.map(v=>E.nu*v),mx=Math.max(...nO);
 line(E.E,E0,0,"rgb(196,163,90)");line(E.Omega,O0,0.35,"rgb(26,82,118)");
 g.strokeStyle="rgb(192,57,43)";g.lineWidth=2.5;g.beginPath();let st=false;dE.forEach((v,i)=>{if(v===null)return;const q=P(i/(n-1),v/mx*0.8,0.7);st?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);st=true;});g.stroke();
 g.strokeStyle="rgba(125,60,152,.9)";g.setLineDash([6,4]);g.beginPath();nO.forEach((v,i)=>{const q=P(i/(n-1),v/mx*0.8,0.7);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();g.setLineDash([]);
 g.font="11px JetBrains Mono, monospace";[["energy E = ½‖u‖²",[196,163,90]],["enstrophy ‖ω‖²",[26,82,118]],["−dE/dt (measured)",[192,57,43]],["ν‖ω‖² (predicted), dashed",[125,60,152]]].forEach(([t,c],i)=>{g.fillStyle="rgb("+c.join(",")+")";g.fillText(t,12,20+i*16);});g.fillStyle="#4a5060";g.fillText("three lanes in depth, time left to right · the back lane is the Hilbert-space balance: red on purple",10,H-8);}''',
'h023':r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=E.shell,nt=S.length,nk=16;
 const lg=v=>Math.max(0,Math.log10(v+1e-12)+9)/9;const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Z*Math.sin(.55);Z=y*Math.sin(.55)+Z*Math.cos(.55);const s=H*1.6/(Z+2.6);return[W/2+X*s*1.25,H*0.7-Y*s*1.25,Z];};
 for(let i=0;i<nt;i++){g.strokeStyle="rgba(26,82,118,"+(0.35+0.6*(1-i/nt))+")";g.beginPath();for(let k=1;k<nk;k++){const q=P(k/nk,lg(S[i][k])*0.9,i/(nt-1));k>1?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.stroke();}
 for(let k=1;k<nk;k+=2){g.strokeStyle="rgba(196,163,90,.7)";g.beginPath();for(let i=0;i<nt;i++){const q=P(k/nk,lg(S[i][k])*0.9,i/(nt-1));i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.stroke();}
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("energy per Fourier shell |k| (log height) · shell left to right, time into the page · the Fourier modes are the Jacobi axes of the viscous form",10,H-8);}'''}
P=[
 dict(n=21,slug='leapfrog-jacobi',d=E21,tier='(torroid · sid) · two rings in Jacobi coordinates',title='Leapfrog, in Jacobi Coordinates',eq='the rear ring shrinks and closes in; at Re 200 the pair merges instead of passing',
  tag='Two bodies: their middle and their difference. The difference tells the story.',
  eli5='Two smoke rings, one behind the other, flying the same way. In the famous trick the back ring shrinks, speeds up and slips through the front one, then they swap again and again. We watched with two numbers: how far apart they are, and how different their sizes are. The back ring did shrink and close in, but our rings were too fat and the fluid too thick: instead of slipping through, they melted into one ring. Our first measurement said they had passed through each other. It was a trick of our ruler, and we threw it out.',
  body=['Two co-rotating rings (radius 10, core 2, 7 apart, Γ = 1) on a 64³ torus at τ = 0.515 (ν = 1/200, Reynolds number 200), 2,400 steps. Each sample: the angle-averaged swirl vorticity ω_θ(r, z), its strict local maxima = the rings.','Jacobi coordinates of the pair: mean position and separation ΔZ; mean radius and radius difference ΔR. A leapfrog is an orbit in the relative plane (ΔZ, ΔR) around zero.','Measured: by step 100 the front ring is 4 cells wider than the rear one (ΔR 0 → 4) and the gap has closed from 7 to 5; from step 120 only one ring remains (tombstone 105: the first run\'s "pass, then lock at −5" was the peak finder\'s mask edge). Positions are read on the integer grid, so ΔZ and ΔR move in whole cells.'],
  bars=None,ids=[('before the merge the rings separate in size (ΔR 0 → 4) while the gap closes (7 → 5)',"(()=>{const i=E.t.indexOf(E.first_single),r=E.dR.slice(0,i),z=E.dZ.slice(0,i);return r[0]===0&&Math.max(...r)>=4&&z[z.length-1]<z[0]})()",True),('the rings merge: from the merge on, one ring in most samples',"(()=>{const i=E.t.indexOf(E.first_single),a=E.two.slice(i);return a.filter(x=>!x).length/a.length>0.8})()",True),('a full leapfrog cycle (ΔZ changes sign with two rings present on both sides)',"E.dZ.some((v,i)=>i>0&&E.two[i]&&E.two[i-1]&&Math.sign(v)!==Math.sign(E.dZ[i-1]))",False)],
  bad="E.two=E.two.map(()=>true)",limits='One Reynolds number (200) and one core size; a true leapfrog needs thinner cores and higher Re, i.e. a finer grid (recommended).'),
 dict(n=22,slug='hilbert-balance',d=E22,tier='[box · id] · time in Hilbert space',title='Energy Balance in Hilbert Space',eq='dE/dt = −ν‖ω‖²: measured/predicted = 1.006 on average',
  tag='In the space of finite-energy fields, energy leaves through one door.',
  eli5='Think of all the possible ways the fluid could be moving as points in a huge space, where the distance from the middle is how much energy it has. The Navier–Stokes equations say the fluid can only lose energy one way: through how much it is spinning, times its stickiness. We measured both, every 20 ticks, through the whole two-ring run. They matched on average to better than one percent. And the energy counted directly and counted wave by wave agreed to 15 decimal places.',
  body=['Energy E = ½‖u‖² and enstrophy ‖ω‖² of the leapfrog run, every 20 steps. On a periodic domain the incompressible Navier–Stokes equations give exactly dE/dt = −ν‖ω‖² (the nonlinear term moves energy but cannot create or destroy it). The ratio −(dE/dt)/(ν‖ω‖²) must be 1.','Parseval: energy summed in space equals energy summed over Fourier modes (the Hilbert-space isometry).','The ratio\'s spread (0.92–1.11 sample to sample) comes from differencing E at 20-step intervals and the lattice\'s slight compressibility (Mach ≈ 0.17 at the start).'],
  bars=None,ids=[('the mean ratio −(dE/dt)/(ν‖ω‖²) is within 2% of 1',"Math.abs(E.ratio_mean-1)<0.02",True),('every sample within 15%',"E.ratio_min>0.85&&E.ratio_max<1.15",True),('Parseval: real-space and Fourier energy agree to 1e-14',"E.parseval_max_rel<1e-14",True),('energy never increases',"E.E.every((v,i)=>i===0||v<=E.E[i-1])",True)],
  bad="E.ratio_mean=2",limits='The identity holds for incompressible flow; the lattice fluid is weakly compressible, which bounds how close the ratio can get.'),
 dict(n=23,slug='fourier-shells',d=E23,tier='{brace · i} · the Jacobi axes of the viscous form',title='Fourier Shells',eq='the high-|k| share of energy falls from 8.9% to 1% · shells sum to E',
  tag='In the Fourier basis the viscous term is diagonal; each mode keeps its own clock.',
  eli5='Any swirl can be split into simple waves, big ones and small ones, the way a chord splits into notes. Stickiness is simple in that language: each wave fades on its own, the small ones fastest. We tracked how much energy sat in each size of wave. The small, sharp waves (the thin ring cores) faded first; by the end almost all the energy was in big, smooth waves.',
  body=['The energy of the leapfrog run split by Fourier shell |k| (shells 0–23 of 32), every 100 steps. In this basis the viscous quadratic form is diagonal (each mode decays at 2νk² on its own): these are its principal axes, the "Jacobi space" of the dissipation.','At Reynolds number 200 the share above shell 6 only falls: viscosity removes small scales faster than the rings\' interaction feeds them. No forward cascade is visible here.'],
  bars=None,ids=[('the shells sum to the total energy (Parseval, shells 0–23) within 0.1%',"E.shell.every((s,i)=>Math.abs(s.reduce((a,b)=>a+b,0)/E.E_at[i]-1)<0.001)",True),('the share above shell 6 starts above 8%',"(()=>{const s=E.shell[0];return s.slice(6).reduce((a,b)=>a+b,0)/s.reduce((a,b)=>a+b,0)>0.08})()",True),('and ends below 2%',"(()=>{const s=E.shell[E.shell.length-1];return s.slice(6).reduce((a,b)=>a+b,0)/s.reduce((a,b)=>a+b,0)<0.02})()",True),('it never rises (no forward cascade at Re 200)',"E.shell.map(s=>s.slice(6).reduce((a,b)=>a+b,0)/s.reduce((a,b)=>a+b,0)).every((v,i,a)=>i===0||v<=a[i-1]+1e-9)",True)],
  bad="E.shell[E.shell.length-1][10]=1",limits='Shells above 23 are not stored; at Re 200 they hold far below 0.1% of the energy.'),
]
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=71
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h020-the-fluid-reckoning.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+DRAW[f"h{p['n']:03d}"]
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 A PREDICTION THAT FAILED IS STAMPED DEAD, NOT HIDDEN",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/leapfrog.py 2400  →  brace/evidence/h021-leapfrog.json (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, the tube thickness of the drawn tori, colours, line weights. Positions, radii, curves and every number are measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
json.dump([{'n':p['n'],'title':p['title'],'ids':[[a,c] for a,_,c in p['ids']]} for p in P],open(os.path.join(EV,'pages_hilbert.json'),'w'),indent=1)
print('built H021-H023; identities I071-I%03d'%(start-1))
