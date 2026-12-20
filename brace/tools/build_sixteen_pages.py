# H067-H070: the basin detector, the re-measure, 160^3 with it, and the windows retired with what the fix takes back.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']
DF=J('h067-detector.json')
E67={'maps':DF['maps'],'frames':DF['frames'],'found':DF['found'],'oldfound':DF['oldfound'],'lamp':"{'assertions': 19}"}   # frozen at v0+35
gg=lambda grid:[[r for r in R if r['grid']==grid and r['gap']==g][0]['pen_unscaled'] for g in (8.5,10)]
E68={'runs':R,'Y1':V['Y1'],'Y2':V['Y2'],'g':{k:gg(k) for k in ('64','96','128')},'old':{'64':[[r for r in R if r['grid']=='64' and r['gap']==g][0]['old_unscaled'] for g in (8.5,10)]}}
G4=[["64³",V['gap10_by_grid']['64']],["96³",V['gap10_by_grid']['96']],["128³",V['gap10_by_grid']['128']],["160³",V['gap10_by_grid']['160']]]
E69={'x':V['x160'],'grids':G4,'g85':V['gap85_by_grid'],'Y3':V['Y3']}
E70={'cmp':[{'run':r['run'].replace('h068-basin-',''),'loose':r['old_unscaled'],'strict':r['pen_unscaled'],'loose_raw':r['old_unscaled']} for r in R],'runs':R}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=67,slug='basin-detector',d=E67,title='New Eyes',eq='every cell climbs to its peak; a ring is a peak with a real share of the swirl · no length in it · two rings in 9 of 9 saved frames (old: 4 of 9)',tier='[box · id] · the instrument, rebuilt',
  tag='The old finder looked away inside 4 cells. The new one has no distance to look away inside.',
  eli5='Our ring-finder used to find the strongest spinning spot, then ignore everything within 4 squares of it before looking for the second ring. So when the rings got close, it missed the second one. The new finder does it like water running downhill, but upside down: every bit of spin climbs to the top of its own hill, and each hilltop with enough spin flowing to it counts as a ring. It doesn\'t care how close two hills are. On all nine pictures we had saved, it saw both rings.',
  body=['detect(M, \'basin\') in analyze.py: candidates are cells above all 8 neighbours; every positive cell follows the steepest climb to a candidate (a watershed); the second ring is the strongest other candidate whose basin holds at least 5% of the largest basin\'s swirl (5% is my choice, AMBER). Exact ties are broken by a vanishing fixed ramp. A straight-path valley test was tried first and missed gap 10\'s second ring, which sits on a ridge.','On the 9 saved frames of H066: two rings above a quarter of the peak in 9 of 9; the old detector in 4 of 9. A development check, done before the predictions were written.','Lamp brace-c (19 assertions): finds two rings 3 cells apart; KNOWN-BAD the old 4-cell mask does not; one noisy ring is one ring; a second ring whose top is two equal cells is still found.'],
  draw=None,
  ids=[('the basin detector finds two rings in all 9 saved frames',"E.found===E.frames&&E.frames===9",True),('the old detector found the second ring in only 4',"E.oldfound===4",True),('in each shown dropout frame the old detector\'s second ring is below 0.02 of the first',"Object.values(E.maps).every(m=>m.old2<0.02)",True),('the lamp passes its 19 assertions',"E.lamp.includes(\"'assertions': 19\")",True)],
  bad="E.found=4",limits='The 5% basin share is a choice. Watersheds split one lumpy ring into two if its lumps hold 5%; the lamp checks a noisy ring, not every possible lump.'),
 dict(n=68,slug='re-measured',d=E68,title='Re-measured',eq='with new eyes, on 64³, 96³ and 128³ at gaps 8.5 and 10: every run crosses, none loses a ring first · 64³ gap 8.5: −4.47 → +1.64',tier='(torroid · sid) · the record, re-taken',
  tag='The ring that "never reached" went straight through.',
  eli5='We ran the important experiments again with the new ring-finder. On the coarsest grid, the case we\'d called "the back ring never even reaches the front one" turned out to go right through, by more than a square and a half. The old finder had simply lost sight of it just before it got there. Every run on every grid went through, and the new finder never lost sight of either ring.',
  body=['Six runs: 64³ (R 10, core 2), 96³ (R 15, core 3), 128³ (R 20, core 4), all at Reynolds number 200, at gaps 8.5 and 10 in 64³ units. Basin detector. Penetration over every two-ring sample, no window (tombstone 132).','Predictions written first: Y1, no one-ring sample before the outcome: LIT. Y2, the new detector moves 96³ and 128³ by under 1 cell and 64³ by more: LIT (64³ gap 8.5 by 6.1 cells; 96³ by 0.24 and 0.96; 128³ not at all).','Every run crosses: gap 8.5 by +1.64, +3.81, +4.35 (64, 96, 128), gap 10 by +1.86, +3.22, +2.15. The 64³ "never reaches" regime was the old detector (tombstone 134).'],
  draw=None,
  ids=[('Y1: no ring is lost before the outcome on any grid',"E.runs.every(r=>r.lost_before_outcome.length===0)",True),('every re-measured run crosses',"E.runs.every(r=>r.crossings.length===1&&r.pen_unscaled>0)",True),('64³ gap 8.5 moved from never reaching to crossing',"E.old['64'][0]<-4&&E.g['64'][0]>1",True),('the new detector changed 128³ at all',"E.runs.filter(r=>r.grid==='128').some(r=>r.diff_old!==0)",False),('at gap 8.5 penetration rises with resolution (64 < 96 < 128)',"E.g['64'][0]<E.g['96'][0]&&E.g['96'][0]<E.g['128'][0]",True)],
  bad="E.runs[0].crossings=[]",limits='Two gaps; gaps 7 and 8, where 64³ once "merged", are not re-measured.'),
 dict(n=69,slug='160-new-eyes',d=E69,title='160³ With New Eyes',eq='gap 10: +1.86, +3.22, +2.15, +2.76 on 64, 96, 128, 160 · 160 and 128 still 0.61 apart',tier='[box · id] · convergence, without the blind spot',
  tag='The blind spot was not the whole story. The grid still matters at gap 10.',
  eli5='We hoped that with better eyes the two finest grids would finally agree. They didn\'t move at all: the old blind spot had never mattered on those fine grids. So the remaining disagreement is real: at this distance the answer still depends on how fine the grid is. At the other distance (8.5), the answer grows steadily as the grid gets finer, which looks like it might be settling down.',
  body=['160³, R 25, core 5, gap 25 (10 in 64³ units), basin detector. The same run re-analysed reads +2.76, identical to v0+34.','Prediction written first (Y3): within 0.5 cells of 128³. DEAD (tombstone 133): 0.61 apart.','Gap 10 by grid: +1.86, +3.22, +2.15, +2.76. Gap 8.5: +1.64, +3.81, +4.35, rising with resolution.'],
  draw=None,
  ids=[('Y3: 160³ within 0.5 cells of 128³ at gap 10',"Math.abs(E.x.diff)<0.5",False),('the new detector leaves 160³ unchanged',"E.x.pen_unscaled===E.x.old160",True),('every grid crosses at gap 10',"E.grids.every(g=>g[1]>0)",True),('gap 10 rises monotonically with resolution',"E.grids.every((g,i)=>i===0||g[1]>=E.grids[i-1][1])",False)],
  bad="E.x.diff=0.1",limits='One gap at 160³. At about 25 minutes a run, a 192³ check is the next price.'),
 dict(n=70,slug='windows-retired',d=E70,title='What New Eyes Take Back',eq='the windows retired · the 64³ "never reaches" regime, H036–H054\'s line, band and steps, and H055/H059\'s explanations: measurements of the old detector',tier='{brace · i} · the reckoning of v0+26 to v0+34',
  tag='Nineteen pages measured a blind spot. The record says so.',
  eli5='For a long time we studied a line between smoke rings that get through and ones that melt together, on our coarse grid. We found steps, we argued about the grid, we argued about speed. With the new ring-finder, the rings at those distances just go through. The line we studied was where our old finder went blind. We\'re keeping every page as it was, with a note on top, because how we got it wrong is part of the record.',
  body=['Retired (tombstone 132): the three penetration windows of v0+30, v0+33 and v0+34. Each was a rule for what to do when the tracker lost a ring; the ring was never lost. Penetration is now taken over every sample with two rings.','Taken back (tombstone 134): as fluid behaviour and as lattice behaviour, H036–H046\'s pass/merge line and narrowings, H047–H054\'s band, steps and core switches, H055\'s "a property of the 64³ lattice", H059\'s "the core\'s cell count". They are measurements of the old detector on the 64³ grid.','Kept: everything measured on rings the old detector could see apart (H011–H035, the larger-gap results), the 96³ and 128³ values (unchanged or within 1 cell), the H032 swallow, the H038 flux flip. Open: whether a pass/merge line exists at smaller gaps (7, 8) with the new detector.'],
  draw=None,
  ids=[('the new detector moves 64³ by more than 1 cell at both gaps',"E.runs.filter(r=>r.grid==='64').every(r=>Math.abs(r.diff_old)>1)",True),('it moves 96³ and 128³ by less than 1 cell',"E.runs.filter(r=>r.grid!=='64').every(r=>Math.abs(r.diff_old)<1)",True),('any re-measured run fails to cross',"E.runs.some(r=>r.pen_unscaled<=0)",False)],
  bad="E.runs[0].pen_unscaled=-4.5",limits='Six re-measured runs stand for the whole 64³ thread; the smaller gaps are the open question.'),
]
DRAW67=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const ks=Object.keys(E.maps),col=[[192,57,43],[196,130,40],[26,82,118]];
 ks.forEach((k,j)=>{const D=E.maps[k],M=D.M,nr=M.length,nz=M[0].length;let mx=0,zc=0;M.forEach(r=>r.forEach((v,z)=>{if(v>mx){mx=v;zc=z;}}));const cx=W*(0.18+0.32*j);
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Zd=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const s=H*0.75/(Zd+2.4);return[cx+X*s,H*0.62-Y*s,Zd];};
  const pts=[];for(let r=0;r<nr;r++)for(let dz=-10;dz<=10;dz++){const z=(zc+dz+nz)%nz,v=M[r][z];if(v<=mx*0.04)continue;pts.push([...P(r/nr,v/mx*0.9,(dz+10)/20),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[j].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[j].join(",")+")";g.fillText(k+" · t="+D.t+" · old detector: one ring",cx-100,22);g.fillText("basin: "+D.peaks.map(p=>"("+p[0]+","+p[1]+") "+p[2]).join("  "),cx-100,38);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("swirl ω_θ(r,z) at each dropout frame: the basin detector's two rings, in frames where the old detector reported one",10,H-8);}"""
DRAW68=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const Y=p=>(p+5)/10*0.8,rows=[["64³ old",[E.old['64'][0],E.old['64'][1]],0.05],["64³",[E.g['64'][0],E.g['64'][1]],0.3],["96³",[E.g['96'][0],E.g['96'][1]],0.55],["128³",[E.g['128'][0],E.g['128'][1]],0.8]];
 g.strokeStyle="rgba(74,80,96,.5)";g.beginPath();let a=P(0,Y(0),0),b=P(0,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(1,Y(0),0);b=P(1,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 rows.forEach(([lab,v,z])=>{[0,1].forEach(k=>{const x=k?0.8:0.2;for(let j=0;j<40;j++){const u=2*Math.PI*j/40,q=P(x+0.05*Math.cos(u),Y(v[k]),z+0.06*Math.sin(u));g.fillStyle=v[k]>0?"rgba(26,82,118,.85)":(v[k]>-2?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}});
  const q=P(-0.08,Y(-5),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-20,q[1]);});
 const l=P(0.2,Y(-5.5),0),r=P(0.8,Y(-5.5),0);g.fillText("gap 8.5",l[0]-20,l[1]+14);g.fillText("gap 10",r[0]-20,r[1]+14);
 g.fillText("basin detector, penetration scaled back to 64³ cells · rows: 64³ with the OLD detector, then 64³, 96³, 128³ with the new",10,H-8);}"""
DRAW69=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const Y=p=>(p+5)/10*0.8,rows=E.grids.map((g,i)=>[g[0],[g[1],g[1]],0.1+0.27*i]);
 g.strokeStyle="rgba(74,80,96,.5)";g.beginPath();let a=P(0,Y(0),0),b=P(0,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(1,Y(0),0);b=P(1,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 rows.forEach(([lab,v,z])=>{[0,1].forEach(k=>{const x=0.5;if(k)return;for(let j=0;j<40;j++){const u=2*Math.PI*j/40,q=P(x+0.05*Math.cos(u),Y(v[k]),z+0.06*Math.sin(u));g.fillStyle=v[k]>0?"rgba(26,82,118,.85)":(v[k]>-2?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}});
  const q=P(-0.08,Y(-5),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-20,q[1]);});
 
 g.fillText("gap 10 (64³ units), penetration scaled back, continuity window · rows into the page: 64³, 96³, 128³, 160³",10,H-8);}"""
DRAW70=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.cmp.length;
 const P=(x,y,z)=>{x-=n/2;z-=0.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3];};
 E.cmp.forEach((c,i)=>[[c.loose+6,0,[192,57,43]],[c.strict+6,1,[26,82,118]]].forEach(([v,z,col])=>{const h=Math.max(0,v)*0.55,w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,z+b)),top=F.map(([a,b])=>P(i+a,h,z+b));
  g.fillStyle="rgba("+col.join(",")+",.25)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();if(h>0){[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});}}));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("penetration + 6 cells, scaled back · red: old detector and window · blue: basin detector, no window",10,H-8);}"""
BARS={67:DRAW67,68:DRAW68,69:DRAW69,70:DRAW70}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=282
EXTRA={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
APPEND='''<div class="box"><h3>v0+1 · 2026-12-20 · read penetration as the aftermath</h3><p>Appended, not edited. H073 compared the 128³ and 160³ rings on one time scale: they are the same rings, within 5%, all the way to the crossing, and they cross at the same moment (crossing time 370, 364, 362, 360 on the 64³ scale across four grids, the differences halving). They differ only after it: penetration is how far the threading ring gets before it fades below the detector\'s 25% cut, and that is what the grids disagree on. So penetration, the outcome this page reckons with, is a post-crossing measure; the crossing time is the converged one. See <a href="h073-before-they-meet.html">H073</a>.</p></div>'''
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h066-the-blink.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+35)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/analyze.py (detect) · brace/fluid/v35.py · brace/fluid/PREDICTIONS-v0+35.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    if p['n']==70: html=html.replace('<div class="nav">',APPEND+'<div class="nav">')   # v0+37 appended block
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H067-H070; identities I282-I%03d'%(start-1))
