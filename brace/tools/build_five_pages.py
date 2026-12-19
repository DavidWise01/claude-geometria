# H028-H030: the next four recommendations (a 128^3 leapfrog, gaps 8 and 9, a second stirring shape).
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))

R=J('h028-leapfrog-128.json'); B=J('h029-boundary.json'); W=J('h030-two-waves.json')
L=B['h028-leapfrog-128']
E28={k:R[k][:44] for k in ('t','dZ','dR','two')}|{'strengths':R['strengths'][:44],'R':R['R'],'Re':L['Re'],'threads':L['threads'],'ratio_after':L['ratio_after_first_pass'],
     'first_single':L['first_single'],'balance_mean':R['balance_ratio_mean'],'closure_max':R['transfer_closure_max'],'umax':R['umax']}
GN={'7':'h025-gap-7','8':'h029-gap-8','9':'h029-gap-9','10':'h025-gap-10','14':'h025-gap-14'}
E29={'R':10,'Re':200,'gaps':{g:{k:B[n][k] for k in ('threads','first_single','balance_ratio_mean')}|{k:J(n+'.json')[k][:12] for k in ('t','dZ','dR','two')} for g,n in GN.items()}}
lab=lambda r,w:dict(r,U=w+'×'+str(r['U']))
E29b=None
E30={'one':W['one_wave'],'two':W['two_waves'],'gaps':W['equal_shear_gaps'],'rows':[lab(r,'1w') for r in W['one_wave']]+[lab(r,'2w') for r in sorted(W['two_waves'],key=lambda r:r['U'])]}
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=28,slug='second-pass',d=E28,title='The Second Approach',eq='128³ · Re 480 · core 1.2: one full pass, the roles swap, the second pass begins and ends in one ring',tier='(torroid · sid) · the leapfrog, three-quarters done',
  tag='This time both rings came through. Then they began again.',
  eli5='Two smoke rings again, on the biggest board yet with the thinnest rings. The back ring squeezed through the front one, and this time neither ring got worn out: they came out about equally strong. Then they started to swap again: the new back ring began to shrink, ready to squeeze through. But they got too close, and the two rings became one before the second squeeze was finished.',
  body=['128³ torus, rings radius 16, core 1.2, Γ = 0.8, 10 apart, τ = 0.505 (Reynolds number 480), 3,000 steps sampled every 25, C solver.','First pass between steps 475 and 525: the rear ring, 8 cells smaller in radius, goes through. After it the weaker ring holds 75% of the stronger ring\'s strength, rising to 90% (at 96³ it had fallen below 25%).','Then the roles swap: by step 950 the ring now behind is the smaller one (ΔR changes sign) and the gap closes from 8 to 5. At step 1,025 one ring\'s peak falls forty-fold and a single ring remains. Whether it was absorbed or dissipated, the peak tracker cannot say: AMBER.'],
  draw="SERIES=()=>{const o=[];[0,10,18,20,22,30,38,40].forEach((i,n)=>{if(i<E.t.length)o.push([E.t[i],E.dZ[i],E.dR[i],E.two[i],n*15-52]);});o.R=E.R;return o;};",
  ids=[('the rear ring threads the front ring (ΔZ flips sign with both rings present)',"E.threads.length===1&&E.threads[0][0]===475",True),('after the pass both rings stay strong: weaker ≥ 70% of stronger for 8 samples',"E.ratio_after.every(v=>v>=0.7)",True),('the roles swap: the ring now behind becomes the smaller (ΔR < 0 by step 1000)',"E.dR[E.t.indexOf(1000)]<0&&Math.max(...E.dR)>=8",True),('the second pass completes',"E.threads.length>=2",False),('the second approach ends with one ring by step 1050',"E.first_single<=1050",True),('energy balance within 2% and transfer closure under 1e-13',"Math.abs(E.balance_mean-1)<0.02&&E.closure_max<1e-13",True)],
  bad="E.ratio_after[0]=0.1",limits='One run at one Reynolds number. The ring tracker follows peaks of the swirl, so it can say a ring is gone but not how it went.'),
 dict(n=29,slug='boundary-located',d=E29,title='The Boundary, Located',eq='gaps 7, 8, 9 merge · gaps 10, 14 pass · the switch is between 9 and 10',tier='(torroid · sid) · where merging turns into passing',
  tag='Nine cells apart, they become one. Ten apart, one goes through.',
  eli5='We started the two smoke rings at five different distances. At 7, 8 and 9 apart they melt into one ring, and the further apart they start, the longer the melting takes. At 10 and 14 apart, the back ring has room to squeeze through. So the line between "melt" and "pass" is between 9 and 10.',
  body=['64³, rings radius 10, core 2, Γ = 1, τ = 0.515 (Reynolds number 200), 2,400 steps each. Gaps 8 and 9 are new; 7, 10 and 14 are H025\'s runs.','The merges come later as the gap widens: one ring left at step 120 (gap 7), 200 (gap 8), 320 (gap 9). The passes come at steps 320–360 (gap 10) and 640–680 (gap 14).','Located to one cell at this Reynolds number and core size; H028 shows the boundary moves with them.'],
  draw="SERIES=()=>{const o=[];['7','8','9','10','14'].forEach((g,n)=>{const s=E.gaps[g];o.push([s.t[3],s.dZ[3],s.dR[3],s.two[3],n*22-44]);});o.R=E.R;return o;};",
  ids=[('gaps 7, 8 and 9 never thread',"['7','8','9'].every(g=>E.gaps[g].threads.length===0)",True),('gaps 10 and 14 thread exactly once',"E.gaps['10'].threads.length===1&&E.gaps['14'].threads.length===1",True),('the merge comes later as the gap widens (7 < 8 < 9)',"E.gaps['7'].first_single<E.gaps['8'].first_single&&E.gaps['8'].first_single<E.gaps['9'].first_single",True),('gap 9 threads',"E.gaps['9'].threads.length>0",False),('energy balance within 1% in all five',"Object.values(E.gaps).every(s=>Math.abs(s.balance_ratio_mean-1)<0.01)",True)],
  bad="E.gaps['9'].threads=[[300,340]]",limits='One Reynolds number and one core size; gaps in whole cells only, so the boundary is known to one cell.'),
 dict(n=30,slug='two-waves',d=E30,title='Two Waves',eq='two shear waves at half speed: Life 14, 5, 4 against one wave\'s 10, 3, 6',tier='{brace · i} meets (torroid · sid) · does the shape of the stir matter',
  tag='Tear the board equally hard two ways. At a gentle stir, the shape still matters.',
  eli5='We stirred the game board a second way: two rivers side by side instead of one. Two rivers at half speed tear the board as hard as one river at full speed. I guessed Life would do the same either way. For hard stirring it nearly did. For gentle stirring Life won 4 more games with two rivers, which was one more than my guess allowed, so the guess failed.',
  body=['The H027 tournament (144², 48 games per setting, 300 steps) stirred by u_x(y) = U sin(4πy/N): two waves. At half speed this has the same steepest shear as one wave at full speed; at equal speed it shears twice as hard.','Written before running: (a) at equal shear, Life lands within 3 wins of one wave at each strength; (b) at the same speed (U = 0.2), two waves cut Life at least as far. (a) failed by one win at the weakest stir (gaps 4, 2, 2): tombstone 107. (b) held, as a tie (3 and 3).','New: at weak two-wave stirring Day&Night wins fewer games than on the still board (19 against 23); HighLife takes them.'],
  draw=None,
  ids=[('prediction (a): Life within 3 wins at all three equal-shear pairs',"E.gaps.every(g=>g<=3)",False),('Life within 2 wins at the two stronger equal-shear pairs',"E.gaps.slice(1).every(g=>g<=2)",True),('prediction (b): at U = 0.2 two waves cut Life at least as far',"E.two.find(r=>r.U===0.2).wins.Life<=E.one.find(r=>r.U===0.2).wins.Life",True),('Life loses wins in every two-wave run (from 18)',"E.two.every(r=>r.wins.Life<18)",True),('Day&Night wins more than on the still board in every two-wave run',"E.two.every(r=>r.wins.DayNight>E.one[0].wins.DayNight)",False),('lone survivors appear in every two-wave run at U ≥ 0.1',"E.two.filter(r=>r.U>=0.1).every(r=>r.alive_hist[1]>0)",True)],
  bad="E.gaps=[0,0,0]",limits='Two flow shapes on one board size; whole-cell shifts only; 48 games per setting, so a gap of one or two wins is within the scatter of one arrangement set.'),
]
BARS={30:"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const R=["Life","HighLife","DayNight","Morley"],nr=E.rows.length;
 const P=(x,y,z)=>{x-=2;z-=nr/2;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+9);return[W/2+X*s*1.6,H*0.66+Y*s*1.6,Z];};
 const pal=[[196,163,90],[26,82,118],[125,60,152],[192,57,43]];const B=[];E.rows.forEach((r,j)=>R.forEach((n,i)=>B.push([i,j,r.wins[n]/48*3,i])));B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
 B.forEach(([i,j,h,c])=>{const w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,j+b));if(h<=0){g.fillStyle="rgba("+pal[c].join(",")+",.3)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();return;}
  const top=F.map(([a,b])=>P(i+a,h,j+b));[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+pal[c].map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
  g.fillStyle="rgb("+pal[c].join(",")+")";g.beginPath();top.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
 g.font="11px JetBrains Mono, monospace";E.rows.forEach((r,j)=>{const q=P(-1,0,j);g.fillStyle="#4a5060";g.fillText("U="+r.U,q[0]-40,q[1]);});R.forEach((n,i)=>{const q=P(i,0,nr);g.fillStyle="rgb("+pal[i].join(",")+")";g.fillText(n,q[0]-20,q[1]+12);});g.fillStyle="#4a5060";g.fillText("games won of 48, by rule and stirring speed",10,H-8);}"""}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=99
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h027-stirred-tournament.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19 (v0+24)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/rings_run.py · brace/fluid/boundary2.py · brace/fluid/kolmogorov2.py  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H028-H030; identities I099-I%03d'%(start-1))
