# H059-H062: Mach or cells, resolved rings, 128^3, and the strict window with the standing scale rule.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))










V=J('h059-v33.json')
E59={'slow':V['slow'],'same':V['slow_same_regimes_as_fast'],'V1':V['V1']}
R=V['resolved']; ser={}
for r in R:
    d=J('h060-resolved-gap-%g.json'%r['gap']); i=d['t'].index(r['t_closest']); ser[r['gap']]=(d['t'][i],round(d['dZc'][i],2),round(d['dRc'][i],2),d['two'][i])
E60={'r':R,'switch':V['resolved_switch'],'V2':V['V2'],'R':15,'t':[ser[g][0] for g in (9,10,11,12)],'dZ':[ser[g][1] for g in (9,10,11,12)],'dR':[ser[g][2] for g in (9,10,11,12)],'two':[ser[g][3] for g in (9,10,11,12)]}
X=V['x2']; E61={'x':X,'V3':V['V3'],'v64':{'8.5':V['h051_strict']['8.5'],'10':V['h051_strict']['10']}}
B=V['backcheck']; E62={'cmp':[{'run':k,'loose':v['loose'] if abs(v['loose'])<50 else 50,'strict':v['strict'],'loose_raw':v['loose']} for k,v in B.items() if v['changed']],'n':len(B),'changed':len(V['backcheck_changed']),
     'h051':V['h051_strict'],'reach':V['h051_reach_step'],'cross':V['h051_cross_step'],'breaks':V['h051_regime_breaks'],'sp':[V['h047_spearman_loose'],V['h047_spearman_strict']]}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=59,slug='mach-or-cells',d=E59,title='Mach or Cells',eq='64³ at two-thirds speed, same Reynolds number · the same regime at every gap, penetrations within 0.01 cells · it is the cells',tier='(torroid · sid) · which lattice effect',
  tag='Slow the rings down and nothing changes. The grid is the cause.',
  eli5='The steps we found only showed up on our coarse grid. That could be because each ring was only two squares thick, or because the rings moved fast compared with how fast sound travels in our pretend water. So we slowed the rings down and kept everything else the same. Nothing changed, to a hundredth of a square. So it\'s the two-squares-thick part.',
  body=['64³, core 2, Γ = 2/3 and τ = 0.51 (Reynolds number 200, the 96³ runs\' velocities, time stretched 1.5×), gaps 8.5, 9, 9.5, 10, against H051\'s normal-speed runs. Both measured with the strict window (H062).','Prediction written first (V1): gap 8.5 never reaches and gap 10 crosses. DEAD as written (tombstone 125): gap 10 reaches and stops, at both speeds. The comparison V1 was built for came out cleanly: the same regime at all four gaps, penetrations within 0.01 cells.','So the 64³ band is set by the core being two cells across, not by the Mach number. LIT as a lattice result.'],
  draw=None,
  ids=[('V1: gap 10 crosses at two-thirds speed',"E.slow.find(r=>r.gap===10).regime==='cross'",False),('the same regime at every gap, slow and fast',"E.slow.every(r=>r.regime===r.fast_regime)",True),('slow and fast penetrations agree within 0.02 cells',"E.slow.every(r=>Math.abs(r.penetration-r.fast_penetration)<0.02)",True),('gap 8.5 never reaches at either speed',"E.slow[0].regime==='never'&&E.slow[0].fast_regime==='never'",True)],
  bad="E.slow[2].penetration=1.5",limits='Two-thirds speed only; one core, four gaps.'),
 dict(n=60,slug='resolved-switch',d=E60,title='Resolved Rings',eq='96³ (core 3) at unscaled gaps 6, 6.67, 7.33, 8 · reach, reach, cross, cross · AMBER until scaled',tier='(torroid · sid) · the first candidate for fluid behaviour',
  tag='On the finer grid there is no "never". The rings always reach.',
  eli5='With the finer grid, we brought the smoke rings closer together than before. Even the closest ones reached the front ring every time, which never happened on the coarse grid. Between about 6.7 and 7.3 (in the old units) they start getting through. We are not calling that a fact yet: the rule now is that a line like this has to survive making everything bigger again first.',
  body=['96³, R 15, core 3, Γ = 1, Reynolds number 200, gaps 9, 10, 11, 12 (6, 6.67, 7.33, 8 in 64³ units).','Prediction written first (V2): at least one merges, at least one crosses. LIT: 6 and 6.67 reach the plane and stop (−0.45, −0.03 unscaled); 7.33 and 8 cross (+0.59, +2.01).','No "never" regime at these gaps: on the 64³ grid gaps up to 9 never reached. The switch between 6.67 and 7.33 is a threshold, and under the standing rule (H062) it stays AMBER until it survives a scale-up.'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],E.two[i],i*24-36]));o.R=E.R;return o;};",
  ids=[('V2: at least one merges and at least one crosses',"E.r.some(r=>r.regime!=='cross')&&E.r.some(r=>r.regime==='cross')",True),('the resolved switch lies between unscaled 6.67 and 7.33 (AMBER: no scale run yet)',"E.switch[0]===6.667&&E.switch[1]===7.333",True),('every resolved ring reaches the plane, even at unscaled gap 6',"E.r.every(r=>r.pen_unscaled>-1)",True),('penetration rises with the gap',"E.r.every((r,i)=>i===0||r.penetration>E.r[i-1].penetration)",True)],
  bad="E.r[0].pen_unscaled=-4.5",limits='Four gaps at one resolution; H061 shows 96³ is not converged at larger gaps.'),
 dict(n=61,slug='128-check',d=E61,title='Is 96³ Enough?',eq='128³ at 2× (core 4) · gap 8.5: 4.35 against 4.05 · gap 10: 2.15 against 4.18 · not yet',tier='[box · id] · the next grid',
  tag='At one gap the answer settled. At the other it moved by two cells.',
  eli5='We made the grid even finer to see if the answer had stopped changing. At one distance, the finer grid agreed with the medium grid. At the other distance, the back ring got only half as far through on the finer grid. So the medium grid isn\'t fine enough yet, at least for rings that start further apart.',
  body=['128³, R 20, core 4, Γ = 1, Reynolds number 200, gaps 17 and 20 (8.5 and 10 in 64³ units), sampled every 25 steps. About 7 minutes per run.','Prediction written first (V3): penetration ÷ 2 matches 96³\'s ÷ 1.5 within 0.5 cells at both gaps. DEAD (tombstone 126): 4.35 against 4.05 at 8.5 (match); 2.15 against 4.18 at 10.','For comparison, 64³ (strict window): −4.47 at 8.5, −0.16 at 10. Three grids, three answers at gap 10.'],
  draw=None,
  ids=[('V3: 128³ matches 96³ within 0.5 cells at both gaps',"E.x.every(r=>Math.abs(r.diff)<0.5)",False),('at gap 8.5 they match',"Math.abs(E.x[0].diff)<0.5",True),('at gap 10 they differ by about 2 cells',"Math.abs(E.x[1].diff+2.03)<0.05",True),('both 128³ runs cross',"E.x.every(r=>r.crossings.length===1)",True)],
  bad="E.x[1].diff=0.1",limits='Two gaps; one more grid (160³ or 192³) would say whether 128³ is converged.'),
 dict(n=62,slug='strict-window',d=E62,title='The Strict Window, and the Rule',eq='penetration now stops at the first lost sample · 14 of 39 stored values change · every threshold must survive a scale-up or say AMBER',tier='{brace · i} · the instrument and the discipline',
  tag='One lost sample was enough to splice two rings into one number.',
  eli5='When a smoke ring vanished for just one look and then "came back", it was sometimes a different blob, and our measure stitched the two together into a wrong number. Now we stop measuring the moment a ring goes missing. We checked every old result: 14 of 39 changed, some a lot. And we made a new house rule: no line or threshold gets a green light unless it survived making the whole experiment bigger. A robot checks every page for that.',
  body=['The strict window: both rings present, ending at the FIRST one-ring sample (was: at three in a row). Slow gap 9 in H059 read +4.27 under the old window: +4.95 at step 315, one ring at 330, a different peak at −4.27 at 345 (tombstone 127).','Applied back to 39 stored runs: 14 change. H051 gap 10 +0.68 → −0.16; H047 gap 9 at Reynolds number 300 +4.51 → −5.09; the v0+30 133.7 → +1.56. RETRACTED: H047\'s rank correlation 0.88 (strict 0.71); H051\'s step positions (AMBER as fluid behaviour: strict reach between gaps 9 and 9.25, cross between 10 and 10.25, no reversals); H053 core 2.5 gap 10 (−1.24, still no crossing); three H055 values (all still cross deeply, its verdict stands).','The standing rule (written into WORKFLOW.ascii): from H059 on, an identity asserting a threshold, cutoff, switch, boundary or step that expects to hold must cite a scale run (data-scale-run, an evidence file that exists) or say AMBER in its own words. The headless gate checks every page; its known-bads (no citation; a citation to a run that does not exist) must fail.'],
  draw=None,
  ids=[('14 of 39 stored values change under the strict window',"E.changed===14&&E.n===39",True),('H047\'s rank correlation drops below 0.75',"E.sp[1]<0.75&&E.sp[0]>0.85",True),('the strict H051 steps sit a quarter later (AMBER as fluid behaviour)',"E.reach[0]===9&&E.reach[1]===9.25&&E.cross[0]===10&&E.cross[1]===10.25",True),('the strict H051 regimes never go backwards',"E.breaks===0",True),('the old window read a value above 100 somewhere',"E.cmp.some(c=>c.loose_raw>100)",True)],
  bad="E.changed=0",limits='The strict window is my choice too: a ring lost for one sample in a real merge and one lost to the tracker look the same.'),
]
DRAW59=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const X=g0=>(g0-8.3)/2.0,Y=p=>(p+5)/10*0.8;
 g.strokeStyle="rgba(74,80,96,.55)";[0.25,0.75].forEach(z=>{g.beginPath();let a=P(0,Y(0),z),b=P(1,Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();});
 const dot=(x,y,z,c)=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,q=P(x+0.022*Math.cos(u),y,z+0.08*Math.sin(u));g.fillStyle=c;g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}};
 const C=p=>p>0?"rgba(26,82,118,.85)":(p>-2?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");E.slow.forEach(q=>dot(X(q.gap),Y(q.fast_penetration),0.25,C(q.fast_penetration)));
 E.slow.forEach(q=>dot(X(q.gap),Y(q.penetration),0.75,C(q.penetration)));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";const a=P(0,Y(-5),0.25),b=P(0,Y(-5),0.75);g.fillText("normal speed",a[0]-90,a[1]);g.fillText("2/3 speed",b[0]-70,b[1]);
 g.fillText("small tori at (gap, penetration), 64³, strict window · front row: normal speed · back row: 2/3 speed, same Reynolds number · red never, amber reach",10,H-8);}"""
DRAW62=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.cmp.length;
 const P=(x,y,z)=>{x-=n/2;z-=0.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3];};
 E.cmp.forEach((c,i)=>[[c.loose+6,0,[192,57,43]],[c.strict+6,1,[26,82,118]]].forEach(([v,z,col])=>{const h=Math.max(0,v)*0.55,w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,z+b)),top=F.map(([a,b])=>P(i+a,h,z+b));
  g.fillStyle="rgba("+col.join(",")+",.25)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();if(h>0){[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});}}));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("penetration + 6 cells for each run whose value changed: red = old window (ends at a 3-sample loss), blue = strict window (ends at the first loss)",10,H-8);}"""
DRAW61=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const Y=p=>(p+5)/10*0.8,rows=[["64³",[E.v64['8.5'],E.v64['10']],0.1],["96³",[E.x[0].pen96_unscaled,E.x[1].pen96_unscaled],0.5],["128³",[E.x[0].pen_unscaled,E.x[1].pen_unscaled],0.9]];
 g.strokeStyle="rgba(74,80,96,.5)";g.beginPath();let a=P(0,Y(0),0),b=P(0,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(1,Y(0),0);b=P(1,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 rows.forEach(([lab,v,z])=>{[0,1].forEach(k=>{const x=k?0.8:0.2;for(let j=0;j<40;j++){const u=2*Math.PI*j/40,q=P(x+0.05*Math.cos(u),Y(v[k]),z+0.06*Math.sin(u));g.fillStyle=v[k]>0?"rgba(26,82,118,.85)":(v[k]>-2?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}});
  const q=P(-0.08,Y(-5),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-20,q[1]);});
 const l=P(0.2,Y(-5.5),0),r=P(0.8,Y(-5.5),0);g.fillText("gap 8.5",l[0]-20,l[1]+14);g.fillText("gap 10",r[0]-20,r[1]+14);
 g.fillText("penetration in 64³ cells (each value scaled back) on three grids · rows into the page: 64³, 96³, 128³",10,H-8);}"""
BARS={59:DRAW59,61:DRAW61,62:DRAW62}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=250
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
    prev=slug(P[idx-1]) if idx else 'h058-centres-decide.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+33)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v33.py · brace/fluid/PREDICTIONS-v0+33.txt · tools/headless_brace.js (scale rule)  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H059-H062; identities I250-I%03d'%(start-1))
