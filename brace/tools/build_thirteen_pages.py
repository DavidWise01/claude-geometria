# H055-H058: the steps at 1.5x scale, the core shape in the flat, core 2.5 further out, and the centre counter.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))









V=J('h055-v32.json'); Q=J('h051-v31.json')['quarter']
E55={'scaled':V['scaled'],'small':[{'gap':q['gap'],'penetration':q['penetration']} for q in Q],'U1':V['U1'],'reach':V['reach_step'],'cross':V['cross_step']}
MP={}
for g in ('9','9.5','10'):
    d=J('h056-flat-gap-'+g+'.json'); t=[k for k in d['maps'] if k!='0'][0]; MP[g]={'t':t,'M':[row[:] for row in d['maps'][t][:22]]}
E56={'flat':V['flat'],'U2':V['U2'],'maps':MP}
C=V['core25']; ser={}
for g in (11.5,12,12.5):
    d=J('h057-core25-gap-%g.json'%g); i=[c for c in C if c['gap']==g][0]['i_closest']; ser[g]=(d['t'][i],round(d['dZc'][i],2),round(d['dRc'][i],2),d['two'][i])
E57={'c':C,'U4':V['U4'],'old':[{'gap':10,'penetration':-0.393},{'gap':11,'penetration':-0.981}],'R':10,'t':[ser[g][0] for g in (11.5,12,12.5)],'dZ':[ser[g][1] for g in (11.5,12,12.5)],'dR':[ser[g][2] for g in (11.5,12,12.5)],'two':[ser[g][3] for g in (11.5,12,12.5)]}
import sys; sys.path.insert(0,os.path.join(BR,'fluid')); from passes import threads, crossings
RUNS=['h051-quarter-gap-%g'%g for g in (8.5,8.75,9,9.25,9.5,9.75,10,10.25,10.5,10.75,11)]+['h053-core25-gap-10','h053-core25-gap-11']
cmp=[{'run':n,'wholecell':len(threads(J(n+'.json')['t'],J(n+'.json')['dZ'],J(n+'.json')['two'])),'centres':len(crossings(J(n+'.json')['t'],J(n+'.json')['dZc'],J(n+'.json')['two']))} for n in RUNS]
E58={'cmp':cmp,'lamp':open(os.path.join(BR,'fluid','c_lamp-results.txt')).read().strip()}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=55,slug='scaled-up',d=E55,title='The Same Rings, Bigger',eq='96³, every length ×1.5, same Reynolds number · all nine gaps cross, deeply · no steps',tier='(torroid · sid) · fluid or ruler: ruler',
  tag='Blow the picture up by half and the staircase disappears.',
  eli5='We made the whole experiment one and a half times bigger: bigger box, bigger rings, bigger gaps, everything in proportion, so the water should behave the same. If the stairs we found were real, they would come back at the bigger size. They didn\'t. At the bigger size, the back ring went right through every single time, even from distances where at the small size it never even reached the front ring. So the stairs came from our grid being too coarse, not from the water.',
  body=['96³, ring radius 15, core 3, Γ = 1, Reynolds number 200, gaps 12.75 to 15.75 (1.5 × 8.5 to 10.5), sampled every 20 steps (time stretches 2.25×). Same incompressible flow as H051: same Reynolds number, same ring proportions, same core-diffusion ratio. Different on the lattice: 3 cells across the core instead of 2, and velocities 1.5× smaller (lower Mach number).','Prediction written first (U1): the two steps come back at 1.5× the gaps. DEAD (tombstone 122): every gap crosses by 3.3 to 4.5 cells after scaling back, falling slowly with the gap.','So H036–H054\'s thresholds, steps and band are measurements of the 64³ lattice with a 2-cell core: LIT as those, AMBER as fluid behaviour. For resolved rings of these proportions, the switch is below the scaled gap 8.5.'],
  draw=None,
  ids=[('U1: the reach and cross steps come back at 1.5× the gaps',"E.U1===true",False),('every scaled gap crosses',"E.scaled.every(s=>s.crossings.length===1)",True),('every scaled penetration exceeds 3 cells after scaling back',"E.scaled.every(s=>s['pen_over_1.5']>3)",True),('at the gap matching 8.5, 64³ never reaches but 96³ goes through',"E.small.find(q=>q.gap===8.5).penetration<-4&&E.scaled.find(s=>s.gap===12.75)['pen_over_1.5']>3",True),('penetration falls as the scaled gap grows from 13.5',"E.scaled.filter(s=>s.gap>=13.875).every((s,i,a)=>i===0||s.penetration<=a[i-1].penetration+0.05)",True)],
  bad="E.scaled[0].crossings=[]",limits='One scale-up; it cannot tell the core resolution apart from the Mach number. A run at 64³ with the 96³ velocities, or 128³ at 2×, would.'),
 dict(n=56,slug='flat-stretch-shape',d=E56,title='Not Pressed Flat',eq='rear core at closest approach: σz/σr 1.39–1.49 in the flat stretch, 1.43 at gap 10 · stretched, not squashed',tier='(torroid · sid) · a mechanism tested',
  tag='I guessed squashed. It was stretched, and so was everyone else.',
  eli5='We guessed that in the "reaches and stops" zone, the back ring got squashed flat against the front ring, like a pancake. So we measured its shape at the closest moment. It was the opposite: stretched long along the direction of travel, like a sausage. And the rings that got through were just as stretched. So the shape doesn\'t explain why some stop.',
  body=['64³, core 2, gaps 8.75, 9, 9.25, 9.5, 9.75, 10. Core shape: the swirl-weighted spread in r and in z over the half-peak region of each ring; a round core has σz/σr near 1. Swirl maps saved at closest approach.','Prediction written first (U2): in the flat stretch the rear core is pressed flat, σz/σr ≤ 0.8. DEAD (tombstone 123): 1.39 to 1.49, stretched along the axis; 1.43 at gap 10, which crosses; 2.02 at 8.75, which never reaches.','No mechanism for the flat; and H055 makes the flat a 64³ lattice effect.'],
  draw=None,
  ids=[('U2: the rear core is pressed flat in the flat stretch',"E.U2===true",False),('in the flat stretch the rear core is stretched along the axis',"E.flat.filter(f=>f.gap>=9&&f.gap<=9.75).every(f=>f.ratio>1.3)",True),('the crossing case (gap 10) has the same shape within 0.1',"Math.abs(E.flat.find(f=>f.gap===10).ratio-1.44)<0.1",True),('every rear core starts near round or slightly long (0.99–1.18)',"E.flat.every(f=>f.ratio0>0.95&&f.ratio0<1.2)",True)],
  bad="E.flat.find(f=>f.gap===9.5).ratio=0.6",limits='Half-peak region again (H040: a choice). One board, the one H055 shows shapes the outcome.'),
 dict(n=57,slug='core-25-further',d=E57,title='Fatter Rings, Further Out',eq='core 2.5 at gaps 11.5, 12, 12.5: penetration −0.74, −0.31, −0.20 · no crossing yet',tier='(torroid · sid) · core 2.5',
  tag='Closer each time. Not through yet.',
  eli5='We kept moving the fat smoke rings further apart to find where they finally get through. At 11.5, 12 and 12.5 apart they got closer and closer to the front ring each time, but never through. So for fat rings the line is still further out, and on this grid that might not mean much anyway.',
  body=['64³, core 2.5, Reynolds number 200, gaps 11.5, 12, 12.5, sampled every 10 steps; verdict by crossing of centres.','Prediction written first (U4): the centres cross at one or more of these. DEAD (tombstone 124). Penetration rises toward the plane (−0.74 → −0.31 → −0.20) without crossing. With H053\'s 10 (−0.39) and 11 (−0.98) the rise is not monotone.','Core 2.5\'s switch is above 12.5 at 64³; AMBER as fluid behaviour (tombstone 122).'],
  draw="SERIES=()=>{const o=[];E.t.forEach((t,i)=>o.push([t,E.dZ[i],E.dR[i],E.two[i],i*26-26]));o.R=E.R;return o;};",
  ids=[('U4: the centres cross at 11.5, 12 or 12.5',"E.c.some(c=>c.crossings.length>0)",False),('penetration rises from 11.5 to 12.5',"E.c[0].penetration<E.c[1].penetration&&E.c[1].penetration<E.c[2].penetration",True),('all three stay within 1 cell of the plane',"E.c.every(c=>c.penetration>-1&&c.penetration<=0)",True),('with gaps 10 and 11 the rise is monotone',"(()=>{const v=[...E.old,...E.c].map(c=>c.penetration);return v.every((x,i)=>i===0||x>=v[i-1])})()",False)],
  bad="E.c[2].crossings=[[540,560]]",limits='Three gaps; the lattice caveat of H055 applies.'),
 dict(n=58,slug='centres-decide',d=E58,title='The Centres Decide',eq='the pass counter now needs the ring centres to cross · on 13 stored runs: 11 passes by peaks, 4 by centres',tier='[box · id] · the instrument fixed where it lives',
  tag='A swap of brightest cells is not a pass. Now the counter knows.',
  eli5='Our counter used to say "it got through!" whenever the brightest spots of the two rings swapped places. But sometimes the spots swap while the rings themselves stay put. Now the counter only says "through" when the middles of the rings actually pass each other. A test checks this every time the code changes, using a made-up case where the spots swap but the middles don\'t.',
  body=['passes.crossings: the sign test of passes.threads applied to the sub-cell centre separation (dZc) instead of the whole-cell peak separation. rings_run.py now reports passes by centres and keeps the whole-cell count alongside, labelled.','Lamp brace-c: the whole-cell counter calls a pass when only the peak cells swap (known-bad, must happen); the centre counter does not; a real crossing of centres is counted. 15 assertions.','On H051\'s eleven runs and H053\'s two core-2.5 runs the old counter calls 11 passes, the centres make 4. Gap 10 is a case of its own: its centres do cross (+0.68), but the rear ring is gone by the next sample, so the counter, which needs both rings on both sides of the crossing, does not count it.'],
  draw=None,
  ids=[('the lamp passes its 15 assertions',"E.lamp.includes(\"'assertions': 15\")",True),('the two counters disagree on 7 of the 13 stored runs',"E.cmp.filter(c=>c.wholecell!==c.centres).length===7",True),('the centre counter never counts more passes than the whole-cell one here',"E.cmp.every(c=>c.centres<=c.wholecell)",True),('the two counters agree everywhere',"E.cmp.every(c=>c.wholecell===c.centres)",False)],
  bad="E.cmp.forEach(c=>c.centres=c.wholecell)",limits='Centres carry about ±0.5 cells near the plane (H052).'),
]
DRAW55=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const X=g0=>(g0-8.3)/2.9,Y=p=>(p+5)/10*0.8;
 g.strokeStyle="rgba(74,80,96,.55)";[0.25,0.75].forEach(z=>{g.beginPath();let a=P(0,Y(0),z),b=P(1,Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();});
 const dot=(x,y,z,c)=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,q=P(x+0.022*Math.cos(u),y,z+0.08*Math.sin(u));g.fillStyle=c;g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}};
 E.small.forEach(q=>dot(X(q.gap),Y(q.penetration),0.25,q.penetration>0?"rgba(26,82,118,.85)":(q.penetration>-1?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)")));
 E.scaled.forEach(s=>dot(X(s['gap_over_1.5']),Y(s['pen_over_1.5']),0.75,"rgba(26,82,118,.85)"));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";const a=P(0,Y(-5),0.25),b=P(0,Y(-5),0.75);g.fillText("64³",a[0]-30,a[1]);g.fillText("96³ ×1.5",b[0]-60,b[1]);
 g.fillText("small tori at (gap, penetration), both in 64³ cells · front row: 64³ (red never, amber reach, blue cross) · back row: the same rings ×1.5",10,H-8);}"""
DRAW56=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const ks=["9","9.5","10"],col=[[196,130,40],[196,130,40],[26,82,118]];
 ks.forEach((k,j)=>{const M=E.maps[k].M,nr=M.length,nz=M[0].length;let mx=0,zc=0;M.forEach(r=>r.forEach((v,z)=>{if(v>mx){mx=v;zc=z;}}));const cx=W*(0.18+0.32*j);
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Zd=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const s=H*0.75/(Zd+2.4);return[cx+X*s,H*0.62-Y*s,Zd];};
  const pts=[];for(let r=0;r<nr;r++)for(let dz=-12;dz<=12;dz++){const z=(zc+dz+nz)%nz,v=M[r][z];if(v<=mx*0.04)continue;pts.push([...P(r/nr,v/mx*0.9,(dz+12)/24),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[j].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const f=E.flat.find(q=>q.gap===+k);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[j].join(",")+")";g.fillText("gap "+k+" · t="+E.maps[k].t+" · σz/σr "+f.ratio,cx-90,22);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("swirl ω_θ(r,z) at closest approach, r 0–21 across, z ±12 around the peak into the page · amber: reaches and stops · blue: crosses",10,H-8);}"""
DRAW58=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.cmp.length;
 const P=(x,y,z)=>{x-=n/2;z-=0.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3];};
 E.cmp.forEach((c,i)=>[[c.wholecell,0,[192,57,43]],[c.centres,1,[26,82,118]]].forEach(([v,z,col])=>{const h=v*2.4,w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,z+b)),top=F.map(([a,b])=>P(i+a,h,z+b));
  g.fillStyle="rgba("+col.join(",")+",.25)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();if(h>0){[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});}}));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("passes counted per stored run: red = whole-cell peaks swap (old), blue = centres cross (new) · H051's eleven gaps, then core 2.5 at 10 and 11",10,H-8);}"""
BARS={55:DRAW55,56:DRAW56,58:DRAW58}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=233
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
    prev=slug(P[idx-1]) if idx else 'h054-tracker-refuses.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+32)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v32.py · brace/fluid/passes.py · brace/fluid/PREDICTIONS-v0+32.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H055-H058; identities I233-I%03d'%(start-1))
