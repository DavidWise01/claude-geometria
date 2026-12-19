# H036-H038: sub-cell ring radii and the cutoff, unequal rings, the energy flux every 25 steps at the swallow.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))




S=J('h036-subcell.json'); RW=S['rows']; pick=lambda n:[r for r in RW if r['run']==n][0]
SH=[pick('h036-sub-gap-9'),pick('h036-sub-gap-10'),pick('h036-sub-re300-gap-9'),pick('h036-sub-re300-gap-10')]
E36={'rows':RW,'sep':S['pass_min_merge_max'],'P1':S['P1_threshold_separates'],'P1max':S['P1_threshold_separates_max'],'reruns_identical':S['reruns_identical'],
     'R':10,'t':[r['t_closest'] for r in SH],'dZ':[round(r['dZc'],2) for r in SH],'dR':[r['head_sub'] for r in SH],'unequal':[{k:u[k] for k in ('run','threads','first_single')}|{'head_sub':u['head']['head_sub']} for u in S['unequal']]}
U=S['unequal']
E37={'R':10,'u':[{k:u[k] for k in ('gap','G2_over_G','threads','first_single','balance')}|{'head_sub':u['head']['head_sub']} for u in U],'eq':{str(int(r['gap'])):{'threads':r['threads'],'first_single':r['first_single']} for r in RW if r['Re']==200},
     'P2':S['P2_gap9_passes'],'P3':S['P3_no_second_pass'],'cut':S['pass_min_merge_max']['head_sub'],'t':U[1]['t'],'dZ':U[1]['dZ'],'dR':U[1]['dR'],'two':U[1]['two'],'t9':U[0]['t'],'dZ9':U[0]['dZ'],'dR9':U[0]['dR'],'two9':U[0]['two']}
SW=S['swallow']; i0=SW['shell_t'].index(925); i1=SW['shell_t'].index(1100)
H38=J('h038-swallow-128.json')
E38={'first_single':SW['first_single'],'flip':SW['flip_times'],'same_as_h028':SW['same_as_h028'],'Pi_every':SW['Pi_every'],'P4':S['P4_flip_within_25'],
     'low':dict(zip([str(t) for t in SW['shell_t'][i0-4:i1+1]],SW['low_flux'][i0-4:i1+1])),'Pi':[p[:24] for p in H38['Pi'][i0:i1+1]]}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=36,slug='sub-cell-cutoff',d=E36,title='The Cutoff, Below One Cell',eq='swirl-weighted radii · every merge ≤ 4.60 cells ahead, every pass ≥ 4.98 · the cutoff is about 0.48 R',tier='(torroid · sid) · the ruler made finer',
  tag='Measured to a fraction of a cell, the line appears.',
  eli5='Last time our ruler only measured whole cells, and a ring 5 cells skinnier sometimes melted and sometimes got through. So we made a finer ruler: instead of the single brightest cell, we find the middle of each ring\'s swirl, which can land between cells. With the finer ruler the answer is clean. Every ring that melted was at most 4.6 cells skinnier, and every ring that got through was at least 5.0. The line is just under 5 cells, about half the ring\'s size.',
  body=['A ring\'s position is now the swirl-weighted centroid of the cells nearer its peak whose swirl is at least half the peak\'s, in r and z. The eight 64³ runs were rerun (gaps 7, 8, 9, 10, 12, 14 at Reynolds number 200; 9, 10 at 300). They repeat the stored runs exactly: same separations, same balance, same merge times.','At the sample of closest approach before each pass or merge: merges have head starts of 2.49, 3.68, 4.57 and 4.60 cells; passes 4.98, 5.15, 5.62 and 6.07. Prediction written first: one threshold separates them. LIT, with a gap of 0.38 cells, between 4.60 and 4.98 (0.46 to 0.50 of the ring radius 10).','The two unequal-ring runs of H037 fall on the same sides: the merge at 4.43, the pass at 5.20.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],true,i*24-36]));o.R=E.R;return o;};",
  ids=[('the sub-cell reruns repeat the stored runs exactly',"E.reruns_identical===true",True),('P1: one threshold separates every pass from every merge',"E.sep.head_sub[0]>E.sep.head_sub[1]",True),('whole cells could not: the smallest pass and the largest merge both read 5',"E.sep.head_cells[0]===5&&E.sep.head_cells[1]===5",True),('the cutoff lies between 4.6 and 5.0 cells',"E.sep.head_sub[1]>=4.6&&E.sep.head_sub[0]<=5.0",True),('the unequal-ring runs fall on the same sides of it',"E.unequal.every(u=>(u.threads.length>0)===(u.head_sub>E.sep.head_sub[1]))",True),('a merge had a bigger sub-cell head start than some pass',"Math.max(...E.rows.filter(r=>r.kind==='merge').map(r=>r.head_sub))>Math.min(...E.rows.filter(r=>r.kind==='pass').map(r=>r.head_sub))",False)],
  bad="E.rows.find(r=>r.run==='h036-sub-gap-9').head_sub=5.3",limits='Ten events on one board size and one core; a 0.38-cell gap between the classes. The centroid uses a half-peak cut, a choice (AMBER); a different cut would move every value a little.'),
 dict(n=37,slug='unequal-rings',d=E37,title='A Stronger Ring Behind',eq='rear ring 1.3× circulation · gap 9: merges sooner · gap 12: passes sooner',tier='(torroid · sid) · changing the dancers',
  tag='A stronger ring behind is faster at everything. Including crashing.',
  eli5='We made the back smoke ring stronger, 1.3 times as strong as the front one, to help it squeeze through. When they started 9 apart it didn\'t help: the strong ring rushed up so fast that it crashed into the front ring before it got skinny enough, and they melted together even sooner. When they started 12 apart it got through, and sooner than equal rings did. Neither time did a second squeeze happen.',
  body=['64³, rings radius 10, core 2, Reynolds number 200 (by the front ring\'s circulation), rear ring Γ = 1.3; gaps 9 and 12.','Predictions written first: P2, it passes at gap 9. DEAD (tombstone 111): it merges at step 280, sooner than equal rings (320). P3, no second pass at 64³. LIT. At gap 12 it passes at steps 360–400 (equal rings: 440–520) and one ring is left by step 440 (equal: 600).','At closest approach the head start was 4.43 cells at gap 9 and 5.20 at gap 12, on either side of H036\'s cutoff.'],
  draw="SERIES=()=>{const o=[];[[3,'9'],[6,'9'],[3,'12'],[8,'12'],[10,'12']].forEach(([i,g],n)=>{const s=g==='9'?{t:E.t9,dZ:E.dZ9,dR:E.dR9,two:E.two9}:E;o.push([s.t[i],s.dZ[i],s.dR[i],s.two[i],n*20-40]);});o.R=E.R;return o;};",
  ids=[('P2: the stronger rear ring passes at gap 9',"E.u[0].threads.length>0",False),('at gap 9 it merges sooner than equal rings',"E.u[0].first_single<E.eq['9'].first_single",True),('at gap 12 it passes, and sooner than equal rings',"E.u[1].threads.length===1&&E.u[1].threads[0][0]<E.eq['12'].threads[0][0]",True),('P3: no second pass in either run',"E.u.every(u=>u.threads.length<=1)",True),('its head starts fall on the matching sides of the cutoff',"E.u[0].head_sub<=E.cut[1]&&E.u[1].head_sub>=E.cut[0]",True)],
  bad="E.u[0].threads=[[240,280]]",limits='One circulation ratio, two gaps, one board. "Reynolds number 200" is by the front ring; the rear ring\'s is 260.'),
 dict(n=38,slug='flux-every-25',d=E38,title='The Flip, to 25 Steps',eq='ring-scale flux backward until step 975, forward from 1,000 · one ring left at 1,025',tier='[box · id] · the cascade meter, sampled finely',
  tag='The energy turned round one sample before the ring was gone.',
  eli5='Last time we only checked the energy flow every 100 steps, so we knew it turned round somewhere between 900 and 1,000. This time we checked every 25 steps. It was flowing the backward way at step 975 and the forward way at step 1,000. One ring was gone at step 1,025. So the energy turned round right as the swallowing happened, just before the last trace of the eaten ring disappeared.',
  body=['H028 rerun from the start to step 1,150 with Π(k) stored every 25 steps (before: every 100). It repeats H028 exactly: same separations, same step for one ring (1,025).','Ring-scale flux (shells 2–4): −0.0016 at step 975, +0.0003 at 1,000, +0.0013 at 1,025. Prediction written first (P4): it changes sign within 25 steps of the swallow. LIT: it changes between 975 and 1,000; the ring is gone at 1,025.','So the forward turn comes as the two rings merge, at the sample before the swallowed ring\'s peak disappears: it does not come after.'],
  draw=None,
  ids=[('the rerun repeats H028 exactly',"E.same_as_h028===true",True),('Π stored every 25 steps',"E.Pi_every===25",True),('the ring-scale flux is backward at 975 and forward at 1,000',"E.low['975']<0&&E.low['1000']>0",True),('P4: the flip is within 25 steps of the swallow',"E.flip.length>0&&Math.abs(E.flip[0]-E.first_single)<=25",True),('the flip comes after the ring is gone',"E.flip[0]>E.first_single",False)],
  bad="E.low['1000']=-0.001",limits='One run. 25 steps is still a sampling interval: the flip is placed between 975 and 1,000, the swallow between 1,000 and 1,025.'),
]
BARS={38:"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=E.Pi,nt=S.length,nk=S[0].length;let mx=0;S.forEach(r=>r.forEach(v=>mx=Math.max(mx,Math.abs(v))));
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Z*Math.sin(.55);Z=y*Math.sin(.55)+Z*Math.cos(.55);const s=H*1.6/(Z+2.6);return[W/2+X*s*1.25,H*0.62-Y*s*1.25,Z];};
 for(let i=0;i<nt;i++){g.beginPath();for(let k=1;k<nk;k++){const v=S[i][k]/mx,q=P(k/nk,v*0.6,i/(nt-1));k>1?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.strokeStyle="rgba(192,57,43,"+(0.3+0.6*(1-i/nt))+")";g.stroke();}
 g.strokeStyle="rgba(74,80,96,.6)";g.beginPath();let a=P(0,0,0),b=P(1,0,0);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(0,0,1);b=P(1,0,1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("Π(k) every 25 steps from 925 (front) to 1100 (back): shell left to right; above zero = toward smaller scales",10,H-8);}"""}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=142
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
    prev=slug(P[idx-1]) if idx else 'h035-swallow-in-the-flux.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19 (v0+27)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/rings_run.py · brace/fluid/analyze.py · brace/fluid/cutoff_sub.py  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H036-H038; identities I142-I%03d'%(start-1))
