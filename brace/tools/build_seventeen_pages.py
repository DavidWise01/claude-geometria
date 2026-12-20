# H071-H074: smaller gaps, the basin share, the grids before they meet, and the evidence manifest.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']

V=J('h071-v36.json'); C=J('h073-grid-compare.json'); MAN=J('DETECTOR.json')
from collections import Counter
E71={'g':V['gaps'],'Z1':V['Z1'],'Z2':V['Z2']}
E72={'s':V['shares'],'Z3':V['Z3']}
rows=C['rows']
E73={'rows':[{k:r[k] for k in ('ts','dZ','sr_rear','circ_rear','sr_rear_rel')} for r in rows],'at':C['at_meet'],'Z4':C['Z4'],'ct':V['cross_time_gap10'],'steps':V['cross_time_steps'],'conv':V['cross_time_converging'],'ct8':V['cross_time_gap8']}
SER71=r'''SER=()=>{const C=k=>k==='cross'?'rgba(26,82,118,.85)':'rgba(192,57,43,.85)';return {X:x=>(x-5.5)/5,Y:y=>(y+3)/8*0.7,y0:-3,caption:'penetration (64³ cells) by gap · front row 64³, back row 96³ · blue cross, red merge',rows:[['64³',E.g.map(r=>[r.gap,r['64'].penetration,C(r.out64)]),0.25],['96³',E.g.filter(r=>r['96']).map(r=>[r.gap,r['96'].pen_unscaled,C(r.out96)]),0.75]]}};'''
E74={'counts':{'none': 24, 'mask4-derived': 15, 'mask4': 123, 'basin-derived': 4, 'basin': 13},'n':179,   # frozen: the manifest as it stood at v0+36 (it grows; this page must not)
     'lamp':"{'assertions': 22}"}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=71,slug='smaller-gaps',d=E71,title='A Line, and It Moves',eq='new eyes at gaps 6, 7, 8 · 64³: merge, merge, cross · 96³: cross, cross, cross · the 64³ line (7 | 8) does not survive the scale-up',tier='(torroid · sid) · the first fair line',
  tag='A real line at last on the coarse grid. On the finer grid, it is not there.',
  eli5='With the new ring-finder, we finally tried starting the smoke rings closer together. On the coarse grid, rings that start 6 or 7 apart melt together without either getting through, and rings 8 apart go through. That is a real line, seen properly. But on the finer grid, all three get through, even 6 apart. So the line on the coarse grid comes from the grid being coarse, and the real line, if there is one, is closer still.',
  body=['64³ (core 2) and 96³ (core 3), Reynolds number 200, gaps 6, 7, 8 in 64³ units, basin detector; no ring is lost before any outcome. With H068\'s gaps 8.5 and 10.','Predictions written first: Z1, 64³ merges at 6 and crosses at 8: LIT (closest approach 2.2 and 1.9 cells at 6 and 7, never crossing; 8 crosses). Z2, 96³ agrees at each gap: DEAD (tombstone 135): 96³ crosses at 6, 7 and 8 (+0.56, +1.46, +4.32 scaled back).','The 64³ line between 7 and 8 is AMBER under the standing rule, and moves below 6 at 96³. Unlike H036–H054\'s line, this one is not a detector artifact: both grids see two rings at every sample.'],
  draw=None,
  scale='',
  ids=[('Z1: 64³ merges at 6 and 7 and crosses at 8 (AMBER: line not yet scaled)',"E.g[0].out64==='merge'&&E.g[1].out64==='merge'&&E.g[2].out64==='cross'",True),('Z2: 96³ gives the same outcome at 6, 7, 8',"E.g.filter(r=>r.out96).every(r=>r.out64===r.out96)",False),('96³ crosses at 6, 7 and 8',"E.g.filter(r=>r.out96).every(r=>r.out96==='cross')",True),('every 64³ run from gap 8 up crosses',"E.g.filter(r=>r.gap>=8).every(r=>r.out64==='cross')",True)],
  bad="E.g[2].out64='merge'",limits='Two grids; the 96³ line is below 6, not located.'),
 dict(n=72,slug='basin-share',d=E72,title='The 5% Does Not Matter',eq='second ring at basin shares 2%, 5%, 10%: the same cell in 166 of 166 samples',tier='[box · id] · a choice tested',
  tag='The knob I set turned out to be connected to nothing.',
  eli5='The new ring-finder has one setting: how much spin a hill needs to count as a ring (we picked 5%). We tried 2% and 10% too, on every moment of six new runs. All three settings picked exactly the same second ring every single time. So that setting doesn\'t change our answers.',
  body=['In H071\'s six runs, at every sample, the second ring found at basin shares 2%, 5% and 10%. Counted where any share finds a second ring above a quarter of the first.','Prediction written first (Z3): the same cell in at least 99% of such samples. LIT: 166 of 166.','The 5% stays a choice, now a measured-harmless one.'],
  draw=None,
  ids=[('Z3: the same second ring at all three shares in ≥ 99% of samples',"E.s.frac>=0.99",True),('166 samples compared',"E.s.samples===166",True),('any sample disagrees',"E.s.n_differ>0",False)],
  bad="E.s.frac=0.9",limits='Six runs at 64³ and 96³; the frames where rings nearly touch are the ones that matter most, and they are in the count.'),
 dict(n=73,slug='before-they-meet',d=E73,title='Before They Meet',eq='128³ and 160³ at gap 10: the same rings until the crossing (within 5%) · crossing time 370, 364, 362, 360 across four grids, converging',tier='(torroid · sid) · where the grids agree',
  tag='The grids agree until the crossing. They disagree about the aftermath.',
  eli5='Our two finest grids gave different "how far did it get through" numbers. So we compared the two runs moment by moment, all the way in. Until the rings meet they are the same rings: same spacing, same thickness, same spin. They even pass through each other at the same moment. They only differ afterwards, in how long the ring that went through lasts. And the moment of passing settles down as the grid gets finer: 370, 364, 362, 360.',
  body=['128³ (L = 2) and 160³ (L = 2.5) at gap 10, basin detector, put on the 64³ scale (lengths ÷ L, times ÷ L²). evidence.load refused any old-detector file.','Prediction written first (Z4): the rear core\'s scaled size differs by more than 5% when the 128³ rings are 2 apart. DEAD at 4.94% (tombstone 136, a near miss). Separation, core sizes and circulations agree within 5% throughout the approach.','Crossing time at gap 10, on the 64³ scale: 370 (64³), 364 (96³), 362 (128³), 360 (160³). The differences halve each time (−6.1, −3.3, −1.6): the first quantity in this thread that settles with the grid, through three scale-ups.'],
  draw=None,
  ids=[('Z4: the rings differ by more than 5% before they meet',"Math.abs(E.at.sr_rear_rel)>0.05",False),('at the meeting the rear cores agree within 5%',"Math.abs(E.at.sr_rear_rel)<0.05",True),('the crossing time steps shrink across four grids',"E.conv===true&&Math.abs(E.steps[2])<Math.abs(E.steps[0])/2",True),('crossing times on 128³ and 160³ agree within 3 steps',"Math.abs((E.ct['128'][0]+E.ct['128'][1])/2-(E.ct['160'][0]+E.ct['160'][1])/2)<3",True)],
  bad="E.ct['160']=[340,350]",scale='h068-basin-96-gap-15,h068-basin-128-gap-20,h069-basin-160-gap-25',limits='One gap; crossing time is bracketed by the sampling (10–50 steps on each grid, 4–10 on the 64³ scale).'),
 dict(n=74,slug='evidence-manifest',d=E74,title='Which Eyes Saw It',eq='DETECTOR.json labels every evidence file: old detector, new detector, derived, or none · a loader refuses old-detector files where new eyes are needed',tier='[box · id] · the record, labelled',
  tag='Every number now carries the eyes that saw it.',
  eli5='We have a big pile of saved results, and some were measured with the old, half-blind ring-finder. Now every file has a label saying which finder made it, and the program refuses to use an old-finder file for anything that needs the new eyes. A test checks that refusal every time the code changes.',
  body=['brace/evidence/DETECTOR.json: mask4 (run files with ring positions from the old detector), mask4-derived (analyses built on them), basin, basin-derived, none (no ring detector involved: automata, moments, flux, tournaments). The runner now writes the detector into every new file.','brace/fluid/evidence.py: load(name, need=\'basin\') raises on an old-detector file; need=None reads anything. Lamp brace-c (22 assertions): KNOWN-BAD an old-detector run is refused where the basin detector is needed; a basin run loads; an old run loads when no detector is required.'],
  draw=None,
  ids=[('the lamp passes its 22 assertions',"E.lamp.includes(\"'assertions': 22\")",True),('every evidence file carries a label',"Object.values(E.counts).reduce((a,b)=>a+b,0)===E.n",True),('more files were seen by the old eyes than the new',"E.counts.mask4>E.counts.basin",True),('no file is labelled unknown',"!('unknown' in E.counts)",True)],
  bad="E.counts.unknown=3",limits='Labels for files before v0+36 come from their names and fields, not from a record written at the time.'),
]
DRAW73=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const R=E.rows,n=R.length;
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.45)-Z*Math.sin(.45);Z=y*Math.sin(.45)+Z*Math.cos(.45);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const T=R[n-1].ts,Y=v=>(v+11)/14*0.7;[[0,[192,57,43]],[1,[26,82,118]]].forEach(([k,c])=>{g.beginPath();R.forEach((r,i)=>{const q=P(r.ts/T,Y(r.dZ[k]),k?0.7:0.3);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.strokeStyle="rgb("+c.join(",")+")";g.lineWidth=2;g.stroke();
  R.forEach((r,i)=>{if(i%4)return;for(let j=0;j<24;j++){const u=2*Math.PI*j/24,q=P(r.ts/T+0.012*Math.cos(u),Y(r.dZ[k]),(k?0.7:0.3)+0.05*Math.sin(u)*r.sr_rear[k]);g.fillStyle="rgba("+c.join(",")+",.5)";g.fillRect(q[0]-1,q[1]-1,2,2);}});});
 g.strokeStyle="rgba(74,80,96,.5)";g.lineWidth=1;[0.3,0.7].forEach(z=>{g.beginPath();let a=P(0,Y(0),z),b=P(1,Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("separation over scaled time (64³ scale) · red 128³, blue 160³ · small tori sized by the rear core · line: the crossing",10,H-8);
 Object.entries(E.ct).forEach(([k,v],i)=>g.fillText(k+"³ crosses at "+v[0]+"–"+v[1],10,18+i*14));}"""
DRAW74=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=Object.keys(E.counts).length;
 const P=(x,y,z)=>{x-=n/2;z-=0.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3];};
 Object.entries(E.counts).forEach(([k,v],i)=>[[v/12,0,k.startsWith('mask4')?[192,57,43]:(k.startsWith('basin')?[26,82,118]:[150,150,150])]].forEach(([v,z,col])=>{const h=Math.max(0,v),w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,z+b)),top=F.map(([a,b])=>P(i+a,h,z+b));
  g.fillStyle="rgba("+col.join(",")+",.25)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();if(h>0){[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});}}));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("evidence files by detector label: red old detector (and derived), blue new detector (and derived), grey none",10,H-8);}"""
DRAW71=SER71+'\n'+GEN
DRAW72=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.s.samples,a=E.s.agree;
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.5)-Z*Math.sin(.5);Z=y*Math.sin(.5)+Z*Math.cos(.5);const s=H*1.2/(Z+2.4);return[W/2+X*s*1.3,H*0.66-Y*s*1.3];};
 ['2%','5%','10%'].forEach((lab,k)=>{for(let i=0;i<n;i++){const x=(i%28)/27,z=k/2,y=0.05+Math.floor(i/28)*0.07;for(let j=0;j<10;j++){const u=2*Math.PI*j/10,q=P(x+0.006*Math.cos(u),y,z+0.02*Math.sin(u));g.fillStyle=i<a?"rgba(26,82,118,.75)":"rgba(192,57,43,.9)";g.fillRect(q[0]-1,q[1]-1,2,2);}}
  const q=P(-0.08,0.05,k/2);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-20,q[1]);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("one small torus per sample, one row of samples per basin share · blue: the same second ring as at 5% · "+a+" of "+n,10,H-8);}"""
BARS={71:DRAW71,72:DRAW72,73:DRAW73,74:DRAW74}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=298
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
    prev=slug(P[idx-1]) if idx else 'h070-windows-retired.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+36)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v36.py · brace/fluid/grid_compare.py · brace/fluid/evidence.py · PREDICTIONS-v0+36.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H071-H074; identities I298-I%03d'%(start-1))
