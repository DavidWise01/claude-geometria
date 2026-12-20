# H063-H066: 160^3, H052 rechecked, the switch through the rule, and the dropouts.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))











V=J('h063-v34.json')
G4=[["64³",V['x25']['r64']],["96³",V['x25']['r96']],["128³",V['x25']['r128']],["160³",V['x25']['cont_unscaled']]]
E63={'x':V['x25'],'W1':V['W1'],'grids':G4}
E64={'cmp':[{'run':w['event'],'loose':w['ten_step'],'strict':w['every_step'],'loose_raw':w['ten_step']} for w in V['step']],'s':V['step'],'W2':V['W2']}
E65={'x':V['x2switch'],'W3':V['W3']}
MP=V['dropout_maps']; drop={n:[r for r in rows if not r['two']][0] for n,rows in MP.items()}
E66={'splices':V['splices'],'n_splice':V['n_splice'],'n_changed':V['n_changed'],'two_peaks':V['dropouts_with_two_peaks'],'drops':V['dropouts_total'],
     'maps':{n.replace('h066-maps-',''):{'t':r['t'],'peaks':r['peaks'],'M':r['map']} for n,r in drop.items()},'h051':V['h051_cont'],'slow':V['slow_cont']}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=63,slug='grid-160',d=E63,title='A Fourth Grid',eq='gap 10 (64³ units) on four grids: +0.68, +4.18, +2.15, +2.76 · not settled',tier='[box · id] · convergence, again',
  tag='Four grids, four answers. And the ruler is part of why.',
  eli5='We made the grid even finer, the fourth size so far, to see if the answer finally stops changing. It didn\'t quite: the third and fourth grids are closer to each other than before, but still not as close as we promised. And while waiting, we found that our ring-finder goes blind when the two rings get close, by an amount that doesn\'t grow with the grid. So part of the changing answer is our ring-finder, not the water.',
  body=['160³, R 25, core 5, Γ = 1, Reynolds number 200, gap 25 (10 in 64³ units), sampled every 50 steps. About 25 minutes.','Prediction written first (W1): within 0.5 cells of 128³ (+2.15). DEAD (tombstone 128): +2.76 after scaling back. The sequence across grids is +0.68, +4.18, +2.15, +2.76.','H066 finds one cause for certain: the detector masks 4 cells round each ring\'s peak on every grid, so it hides a different share of the ring on each, at exactly the crossing distance. Every penetration compared across grids is AMBER until the detector scales with the ring.'],
  draw=None,
  ids=[('W1: 160³ within 0.5 cells of 128³ (AMBER: detector not scaled)',"Math.abs(E.x.cont_unscaled-E.x.r128)<0.5",False),('the rings cross on the 160³ grid',"E.x.crossings.length===1",True),('160³ and 128³ are closer than 128³ and 96³',"Math.abs(E.x.cont_unscaled-E.x.r128)<Math.abs(E.x.r128-E.x.r96)",True),('all four grids agree on the sign at gap 10 (all cross)',"E.grids.every(g=>g[1]>0)",True)],
  bad="E.x.cont_unscaled=2.2",limits='One gap. The detector\'s fixed 4-cell mask (H066) affects every grid differently.'),
 dict(n=64,slug='every-step-strict',d=E64,title='H052, Rechecked',eq='strict window on the five every-step windows · three agree to 0.05, two differ by 0.42 and 0.47 · the half-cell is real',tier='[box · id] · the size of the measurement',
  tag='The window was not the noise.',
  eli5='We re-measured the five close cases we had watched at every single step, using last time\'s stricter rule. Three came out the same as before, almost exactly. Two still moved by about half a square, and one of those still changed from "got through" to "stopped". So the half-square wobble wasn\'t caused by how we cut the measurement; it\'s really there.',
  body=['No new runs: H052\'s stored every-step windows, measured with the strict window (H062), against the same events\' strict 10-step values.','Prediction written first (W2): within 0.3 cells. DEAD (tombstone 129): gap 9.5 differs by 0.42, the stronger ring at gap 9 by 0.47 and changes regime. Three of five agree to 0.05.','H066 explains it: the detector loses one ring inside 4 cells, so which samples see two rings depends on the sampling.'],
  draw=None,
  ids=[('W2: all five within 0.3 cells',"E.s.every(w=>Math.abs(w.diff)<0.3)",False),('three of five agree within 0.05',"E.s.filter(w=>Math.abs(w.diff)<0.05).length===3",True),('the largest difference is under half a cell',"Math.max(...E.s.map(w=>Math.abs(w.diff)))<0.5",True),('the stronger ring at gap 9 changes regime between samplings',"(()=>{const w=E.s.find(w=>w.event==='unequal-gap-9');return w.regime_step!==w.regime_ten})()",True)],
  bad="E.s.forEach(w=>w.diff=0)",limits='Five events; the strict window itself is replaced in H066.'),
 dict(n=65,slug='switch-through-rule',d=E65,title='The First Threshold Under the Rule',eq='128³ at 2×: gaps 6.67 and 7.33 (64³ units) both cross · the 96³ switch does not survive · AMBER stays',tier='{brace · i} · the rule\'s first real case',
  tag='The first threshold to face the rule did not survive it.',
  eli5='Last time, on the medium grid, we found a line: closer than about 6.7, the rings stop; further, they get through. The new rule says a line only counts if it holds on a bigger grid too. On the bigger grid, both distances got through. So the line moved, and it doesn\'t count yet. The rule worked the first time it was tested.',
  body=['128³, R 20, core 4, Γ = 1, Reynolds number 200, gaps 13.33 and 14.67 (6.67 and 7.33 in 64³ units).','Prediction written first (W3): 6.67 reaches without crossing and 7.33 crosses, as at 96³, so the switch passes the rule. DEAD (tombstone 130): both cross, +2.94 and +1.88 after scaling back. The switch has moved below 6.67.','H060\'s switch stays AMBER. AMBER too as a comparison across grids (the detector\'s mask, H066).'],
  draw=None,
  ids=[('W3: the 96³ switch survives at 128³ (AMBER: it did not)',"E.x[0].regime!=='cross'&&E.x[1].regime==='cross'",False),('both 128³ runs cross',"E.x.every(x=>x.crossings.length===1&&x.cont_unscaled>0)",True),('at 6.67 the two grids disagree on the outcome',"E.x[0].r96<=0&&E.x[0].cont_unscaled>0",True)],
  bad="E.x[0].cont_unscaled=-0.5",limits='Two gaps at 128³; a third grid would be needed to stamp anything.'),
 dict(n=66,slug='the-blink',d=E66,title='The Blink',eq='at every saved dropout two rings are plainly there · the detector\'s 4-cell mask hides the second · 6 of 14 changes were splices, 8 were the instrument blinking',tier='[box · id] · the instrument, caught',
  tag='The ring never left. The ring-finder looked away.',
  eli5='Sometimes our program said one smoke ring had vanished for a moment. Last time I decided those moments were the program mixing two rings up, and threw away everything after them. This time we took pictures at those exact moments. Both rings were right there, clear as day. Our ring-finder can\'t tell two rings apart when they get closer than 4 squares, which is exactly when the interesting part happens. So I undid most of last time\'s changes and found a deeper problem to fix.',
  body=['Three short reruns with swirl maps saved at the dropout (64³: gap 10; gap 9 at Reynolds number 300; the stronger ring at gap 10). In all 4 dropout frames two clear rings stand where they were a step earlier, the second at 61–95% of the peak.','The detector keeps a peak only if no stronger cell lies within ±4 cells; two rings closer than that count as one. That is the crossing distance at 64³. The Reynolds-300 "splice" is a label swap: both rings stay put, the separation\'s sign flips.','Prediction written first (W4): at least 12 of the 14 changed runs are splices (separation jumps > 3× the usual step). DEAD (tombstone 131): 6 of 14. The continuity window (follow across a dropout when the separation returns within 3× the usual step; K = 3 my choice, AMBER) replaces the strict one. It restores 8 of v0+33\'s 14 retractions, H051\'s steps among them (reach 8.75 | 9, cross 9.75 | 10, AMBER as fluid behaviour). RETRACTED back to AMBER: H059\'s "it\'s the cells" (slow and fast now differ at gap 10, −0.15 against +0.68).'],
  draw=None,
  ids=[('at every saved dropout two rings above half the peak are present',"E.two_peaks===E.drops&&E.drops===4",True),('W4: at least 12 of 14 changed runs are splices',"E.n_splice>=12",False),('6 of 14 are splices by the jump test',"E.n_splice===6&&E.n_changed===14",True),('under the continuity window slow and fast differ in regime at gap 10',"(E.slow['10'][0]>0)!==(E.slow['10'][1]>0)",True)],
  bad="E.two_peaks=0",limits='Four frames; the detector is not yet fixed. Penetration across grids stays AMBER until it is.'),
]
DRAW63=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const Y=p=>(p+5)/10*0.8,rows=E.grids.map((g,i)=>[g[0],[g[1],g[1]],0.1+0.27*i]);
 g.strokeStyle="rgba(74,80,96,.5)";g.beginPath();let a=P(0,Y(0),0),b=P(0,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(1,Y(0),0);b=P(1,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 rows.forEach(([lab,v,z])=>{[0,1].forEach(k=>{const x=0.5;if(k)return;for(let j=0;j<40;j++){const u=2*Math.PI*j/40,q=P(x+0.05*Math.cos(u),Y(v[k]),z+0.06*Math.sin(u));g.fillStyle=v[k]>0?"rgba(26,82,118,.85)":(v[k]>-2?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}});
  const q=P(-0.08,Y(-5),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-20,q[1]);});
 
 g.fillText("gap 10 (64³ units), penetration scaled back, continuity window · rows into the page: 64³, 96³, 128³, 160³",10,H-8);}"""
DRAW64=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const n=E.cmp.length;
 const P=(x,y,z)=>{x-=n/2;z-=0.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+11);return[W/2+X*s*1.3,H*0.7+Y*s*1.3];};
 E.cmp.forEach((c,i)=>[[c.loose+6,0,[192,57,43]],[c.strict+6,1,[26,82,118]]].forEach(([v,z,col])=>{const h=Math.max(0,v)*0.55,w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,z+b)),top=F.map(([a,b])=>P(i+a,h,z+b));
  g.fillStyle="rgba("+col.join(",")+",.25)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();if(h>0){[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+col.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});}}));
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("penetration + 6 cells, strict window · red: 10-step sampling · blue: every step · five near-line events",10,H-8);}"""
DRAW65=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 const Y=p=>(p+5)/10*0.8,rows=[["96³",[E.x[0].r96,E.x[1].r96],0.3],["128³",[E.x[0].cont_unscaled,E.x[1].cont_unscaled],0.8]];
 g.strokeStyle="rgba(74,80,96,.5)";g.beginPath();let a=P(0,Y(0),0),b=P(0,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(1,Y(0),0);b=P(1,Y(0),1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 rows.forEach(([lab,v,z])=>{[0,1].forEach(k=>{const x=k?0.8:0.2;for(let j=0;j<40;j++){const u=2*Math.PI*j/40,q=P(x+0.05*Math.cos(u),Y(v[k]),z+0.06*Math.sin(u));g.fillStyle=v[k]>0?"rgba(26,82,118,.85)":(v[k]>-2?"rgba(196,130,40,.85)":"rgba(192,57,43,.85)");g.fillRect(q[0]-1.3,q[1]-1.3,2.6,2.6);}});
  const q=P(-0.08,Y(-5),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-20,q[1]);});
 const l=P(0.2,Y(-5.5),0),r=P(0.8,Y(-5.5),0);g.fillText("6.67",l[0]-12,l[1]+14);g.fillText("7.33",r[0]-12,r[1]+14);
 g.fillText("the resolved switch: gaps 6.67 and 7.33 (64³ units), penetration scaled back · rows: 96³, 128³",10,H-8);}"""
DRAW66=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const ks=Object.keys(E.maps),col=[[192,57,43],[196,130,40],[26,82,118]];
 ks.forEach((k,j)=>{const D=E.maps[k],M=D.M,nr=M.length,nz=M[0].length;let mx=0,zc=0;M.forEach(r=>r.forEach((v,z)=>{if(v>mx){mx=v;zc=z;}}));const cx=W*(0.18+0.32*j);
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Zd=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const s=H*0.75/(Zd+2.4);return[cx+X*s,H*0.62-Y*s,Zd];};
  const pts=[];for(let r=0;r<nr;r++)for(let dz=-10;dz<=10;dz++){const z=(zc+dz+nz)%nz,v=M[r][z];if(v<=mx*0.04)continue;pts.push([...P(r/nr,v/mx*0.9,(dz+10)/20),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[j].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[j].join(",")+")";g.fillText(k+" · t="+D.t+" · tracker: one ring",cx-100,22);g.fillText("peaks: "+D.peaks.map(p=>"("+p[0]+","+p[1]+") "+p[2]).join("  "),cx-100,38);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("swirl ω_θ(r,z) at each dropout frame: two peaks every time, within the detector's ±4-cell mask",10,H-8);}"""
BARS={63:DRAW63,64:DRAW64,65:DRAW65,66:DRAW66}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=267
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
    prev=slug(P[idx-1]) if idx else 'h062-strict-window.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+34)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v34.py · brace/fluid/PREDICTIONS-v0+34.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H063-H066; identities I267-I%03d'%(start-1))
