# H031-H033: the next four (gap 12 at 128^3, how the second ring went, the boundary at Re 300, the fixed pass counter).
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))


import sys; sys.path.insert(0,os.path.join(BR,'fluid')); from passes import threads
G12=J('h031-leapfrog-128-gap12.json'); G10=J('h028-leapfrog-128.json'); SN=J('h032-snapshots.json')
E31={k:G12[k][:64] for k in ('t','dZ','dR','two')}|{'strengths':G12['strengths'][:64],'R':16,'threads':G12['threads'],'first_single':G12['first_single'],'balance_mean':G12['balance_ratio_mean'],
     'closure_max':G12['transfer_closure_max'],'g10':{'threads':threads(G10['t'],G10['dZ'],G10['two']),'first_single':G10['first_single'],'dR':G10['dR'][:44],'t':G10['t'][:44]}}
E32={'rows':SN['rows'],'maps':SN['maps'],'h028_at_1000':[r for r in J('h028-leapfrog-128.json')['strengths']][40],'h028_t':J('h028-leapfrog-128.json')['t'][40]}
RUNS={'200·9':'h029-gap-9','200·10':'h025-gap-10','300·9':'h033-re300-gap-9','300·10':'h033-re300-gap-10'}
import sys; sys.path.insert(0,os.path.join(BR,'fluid')); from passes import threads
E33={'R':10,'runs':{k:{'Re':round(J(n+'.json')['Re']),'threads':threads(J(n+'.json')['t'],J(n+'.json')['dZ'],J(n+'.json')['two']),'first_single':J(n+'.json')['first_single'],'balance':J(n+'.json')['balance_ratio_mean']}|{q:J(n+'.json')[q][:12] for q in ('t','dZ','dR','two')} for k,n in RUNS.items()},
     'stored':{n:threads(J(n+'.json')['t'],J(n+'.json')['dZ'],J(n+'.json')['two']) for n in ('h025-gap-7','h029-gap-8','h029-gap-9','h025-gap-10','h025-gap-14','h024-leapfrog-96','h028-leapfrog-128')},
     'probe':{'t':list(range(0,200,25)),'dZ':[8,5,2,0,-2,-5,-7,-7]}}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=31,slug='gap-twelve',d=E31,title='Twelve Apart',eq='128³ · Re 480 · start 12 apart: the same story, 200 to 400 steps later',tier='(torroid · sid) · the second pass, tried again',
  tag='More room bought more time. It did not buy the second pass.',
  eli5='Same two smoke rings on the big board, but started further apart so they would have more room the second time. The first squeeze happened, later than before. Both rings came out strong again and started to swap again. And again, before the second squeeze, they melted into one ring. Starting further apart only made everything happen later.',
  body=['128³, rings radius 16, core 1.2, Γ = 0.8, τ = 0.505 (Reynolds number 480), started 12 apart instead of 10; 3,000 steps sampled every 25. Pass counting is now done by the runner itself (tombstone 108).','First pass at steps 675–700 (gap 10: 475–525). Roles swap by step 1,300, and the gap closes from 9 to 5. One ring remains from step 1,425 (gap 10: 1,025).','Why the second pass fails, in both runs: going into the first pass the rear ring was 8 to 9 cells smaller in radius; going into the second it is only 1 to 2 smaller. A ring threads only when it is small enough to fit through. The second time it never shrinks enough, so the two meet rim to rim and merge.'],
  draw="SERIES=()=>{const o=[];[0,20,27,28,40,52,56,60].forEach((i,n)=>{if(i<E.t.length)o.push([E.t[i],E.dZ[i],E.dR[i],E.two[i],n*15-52]);});o.R=E.R;return o;};",
  ids=[('one pass, later than at gap 10',"E.threads.length===1&&E.threads[0][0]>E.g10.threads[0][0]",True),('one ring remains, later than at gap 10',"E.first_single>E.g10.first_single",True),('the second pass completes',"E.threads.length>=2",False),('going in, the rear ring is ≥ 8 cells smaller the first time and ≤ 2 the second',"Math.max(...E.dR.slice(0,28))>=8&&Math.min(...E.dR.slice(44,57))>=-2&&Math.min(...E.dR.slice(44,57))<0",True),('energy balance within 2% and transfer closure under 1e-13',"Math.abs(E.balance_mean-1)<0.02&&E.closure_max<1e-13",True)],
  bad="E.first_single=900",limits='Two starting gaps at one Reynolds number and one core. A thinner core or higher Reynolds number may still give the second pass; this board cannot hold a thinner core.'),
 dict(n=32,slug='where-it-went',d=E32,title='Where the Ring Went',eq='circulation: 0.92 + 0.70 → 1.50 + 0.12, total 1.612 → 1.615 · absorbed',tier='(torroid · sid) · the merge, measured by what rings carry',
  tag='The peak vanished. What the ring carried did not.',
  eli5='When one smoke ring disappeared, we wanted to know: did it fade away, or did the other ring swallow it? We measured how much spin each ring was carrying. In one short moment, one ring lost most of its spin and the other ring gained the same amount. The total stayed the same. So the ring was swallowed, not faded.',
  body=['H028 rerun exactly (same start, same solver) to step 1,150, measuring from step 900. Its ring peaks at step 1,000 match H028\'s to the rounding of the stored files (4 and 5 decimals).','Circulation of a ring: the angle-averaged swirl vorticity ω_θ(r, z) summed over the positive cells nearer that ring\'s peak. For the whole half-plane this sum changes only by what crosses the axis and the box, so a merge keeps it and a decay through cancellation does not.','Between steps 1,000 and 1,025 the survivor goes from 0.92 to 1.50 and the other from 0.70 to 0.12; the total holds at 1.615 (0.2% over 250 steps). Prediction written first: absorbed. LIT. The survivor\'s peak barely moves (0.023 to 0.022): the swallowed swirl fattens its core rather than sharpening it.'],
  draw=None,
  ids=[('the rerun matches H028 at step 1,000',"E.rows.find(r=>r.t===1000).peaks.every((p,i)=>Math.abs(p[2]-E.h028_at_1000[i])<6e-5)",True),('the total circulation holds within 0.5% from step 900 to 1,150',"(()=>{const v=E.rows.filter(r=>r.t>=900).map(r=>r.total);return (Math.max(...v)-Math.min(...v))/Math.max(...v)<0.005})()",True),('the survivor gains at least 0.5 between 1,000 and 1,025',"E.rows.find(r=>r.t===1025).circ[0]-E.rows.find(r=>r.t===1000).circ[0]>=0.5",True),('the gain matches the loss within 0.01',"(()=>{const a=E.rows.find(r=>r.t===1000).circ,b=E.rows.find(r=>r.t===1025).circ;return Math.abs((b[0]-a[0])+(b[1]-a[1]))<0.01})()",True),('died out: the total falls by more than 10% when the ring goes',"E.rows.find(r=>r.t===1025).total<0.9*E.rows.find(r=>r.t===1000).total",False)],
  bad="E.rows.find(r=>r.t===1025).total=0.9",limits='The split between rings is by nearest peak; at the moment of merging the boundary between two touching rings is a choice. The total, which needs no split, carries the verdict.'),
 dict(n=33,slug='boundary-and-counter',d=E33,title='The Boundary Holds, the Counter Fixed',eq='Re 300: gap 9 merges, gap 10 passes, as at Re 200 · the runner now counts passes through 0',tier='(torroid · sid) + [box · id] · the line, and the instrument that draws it',
  tag='Less sticky water, the same line. And a counter that finally counts.',
  eli5='We made the water a bit less sticky and tried the two starting distances on either side of the line. Same answer: 9 apart melt, 10 apart pass. And we fixed the counting machine: it used to miss every squeeze because it looked at the exact moment the rings were side by side and got confused. Now it counts them, and we test it with a squeeze it must catch.',
  body=['64³, rings radius 10, core 2, Γ = 1, τ = 0.51 (Reynolds number 300) at gaps 9 and 10, beside H029\'s Reynolds number 200 runs.','The counter: rings_run.py compared neighbouring samples, so a pass sampled at exactly 0 counted as nothing (tombstone 108). passes.py compares the nearest nonzero samples. Lamp brace-c checks it on a pass through 0 (must count 1), on the old counter (must count 0), on a lost ring and on an approach that turns back (0 each). Over all seven stored runs it gives exactly the post-processors\' counts.'],
  draw="SERIES=()=>{const o=[];['200·9','200·10','300·9','300·10'].forEach((g,n)=>{const s=E.runs[g];o.push([s.t[3],s.dZ[3],s.dR[3],s.two[3],n*24-36]);});o.R=E.R;return o;};",
  ids=[('at Re 300, gap 9 never passes and gap 10 passes once',"E.runs['300·9'].threads.length===0&&E.runs['300·10'].threads.length===1",True),('the boundary moves between Re 200 and 300',"E.runs['200·9'].threads.length!==E.runs['300·9'].threads.length||E.runs['200·10'].threads.length!==E.runs['300·10'].threads.length",False),('the fixed counter finds the three known passes (gap 10, 96³, 128³)',"E.stored['h025-gap-10'].length===1&&E.stored['h024-leapfrog-96'].length===1&&E.stored['h028-leapfrog-128'].length===1",True),('the probe (a pass sampled through 0) has an exact zero',"E.probe.dZ.includes(0)",True),('all four runs balance energy within 1%',"Object.values(E.runs).every(r=>Math.abs(r.balance-1)<0.01)",True)],
  bad="E.runs['300·10'].threads=[]",limits='Two Reynolds numbers, 200 and 300; whole-cell gaps only.'),
]
DRAW32=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.6)-Z*Math.sin(.6);Z=y*Math.sin(.6)+Z*Math.cos(.6);const s=H*1.5/(Z+2.6);return[W/2+X*s*1.2,H*0.6-Y*s*1.2,Z];};
 let mx=0;ts.forEach(t=>E.maps[t].forEach(r=>r.forEach(v=>mx=Math.max(mx,v))));const pts=[];
 ts.forEach((t,k)=>{const M=E.maps[t];for(let r=0;r<M.length;r++)for(let z=40;z<104;z++){const v=M[r][z];if(v<=mx*0.04)continue;pts.push([...P(r/M.length,v/mx*0.5+k*0.0,(z-40)/64+ (k-1)*0.0),k,v/mx]);}});
 const col=[[196,163,90],[192,57,43],[26,82,118]];
 ts.forEach((t,k)=>{const off=(k-1)*0.42;pts.filter(p=>p[3]===k).forEach(p=>{p[1]+= -off*H*0.0;});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,k,v])=>{const dx=(k-1)*W*0.27;g.fillStyle="rgba("+col[k].join(",")+","+(0.25+0.75*v)+")";g.fillRect(x+dx-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";ts.forEach((t,k)=>{g.fillStyle="rgb("+col[k].join(",")+")";const r=E.rows.find(q=>q.t===+t);g.fillText("t="+t+"  Γ="+r.circ.join(" + ")+" = "+r.total,W/2+(k-1)*W*0.27-90,24);});
 g.fillStyle="#4a5060";g.fillText("height = angle-averaged swirl ω_θ(r,z); r across, z into the page; three moments side by side (spacing is ornament)",10,H-8);}"""
BARS={32:DRAW32}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=116
EXTRA={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div><div class="box"><h3>v0+2 · 2026-12-19 · flat cut at r = 16</h3><p>Appended: the zoom above still reads as one lumpy hump at step 950, because the two rings sit 7 cells apart in z and 1 cell apart in r. Here one line through the ring cores (r = 16) runs along z, so the two rings show as two bumps at step 950 (z 64 and 73, with a dip at 69). After the swallow there is one main bump and a small remnant beside it that fades (half the main height at step 1,025, a third by 1,100): the swallowed swirl does not vanish in one step.</p><input type="range" min="0" max="628" value="50" style="width:100%" oninput="ang3=this.value/100;draw3()"><canvas id="cv3" width="900" height="420"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);
let ang3=0.5;function draw3(){const cv=document.getElementById("cv3"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=50,Z1=90,RR=16,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>{for(let z=Z0;z<=Z1;z++)mx=Math.max(mx,E.maps[t][RR][z]);});
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang3)-z*Math.sin(ang3),Zd=x*Math.sin(ang3)+z*Math.cos(ang3);let Y=y*Math.cos(.45)-Zd*Math.sin(.45);Zd=y*Math.sin(.45)+Zd*Math.cos(.45);const sc=H*1.3/(Zd+2.2);return[W/2+X*sc*1.3,H*0.7-Y*sc*1.3];};
 ts.forEach((t,k)=>{const dep=k/2;g.beginPath();for(let z=Z0;z<=Z1;z++){const q=P((z-Z0)/(Z1-Z0),Math.max(0,E.maps[t][RR][z])/mx*0.55,dep);z>Z0?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.strokeStyle="rgb("+col[k].join(",")+")";g.lineWidth=2.2;g.stroke();
  g.beginPath();let a=P(0,0,dep),b=P(1,0,dep);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.strokeStyle="rgba(74,80,96,.35)";g.lineWidth=1;g.stroke();
  const q=P(1.02,0,dep);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t,q[0],q[1]);});
 const zl=[60,64,71,80];g.fillStyle="#4a5060";g.font="10px JetBrains Mono, monospace";zl.forEach(z=>{const q=P((z-Z0)/(Z1-Z0),0,0);g.fillText("z"+z,q[0]-8,q[1]+14);});
 g.font="11px JetBrains Mono, monospace";g.fillText("flat cut at r = 16: swirl ω_θ along z, one line per moment (time into the page)",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw3);""")}
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h030-two-waves.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19 (v0+25)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/rings_run.py · brace/fluid/passes.py · brace/fluid/snapshots.py  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H031-H033; identities I116-I%03d'%(start-1))
