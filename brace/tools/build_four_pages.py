# H024-H027: the four recommendations after H023, same form as the series.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))
B=J('h025-boundary.json'); R96=J('h024-leapfrog-96.json'); K=J('h027-kolmogorov.json')
G={d:J(f'h025-gap-{d}.json') for d in (7,10,14)}
cut=lambda d,n:{k:d[k][:n] for k in ('t','dZ','dR','two')}|{'strengths':d['strengths'][:n]}
E24=cut(R96,40)|{'R':R96['R'],'Re':B['h024-leapfrog-96']['Re'],'a':R96['a'],'threads':B['h024-leapfrog-96']['threads'],'weak_after':B['h024-leapfrog-96']['weak_after_thread'],'later_weak':[round(min(s)/max(s),4) for s in R96['strengths'][40:]],'balance_mean':R96['balance_ratio_mean'],'umax':R96['umax']}
E25={'gaps':{str(d):{'threads':B[f'h025-gap-{d}']['threads'],'first_single':B[f'h025-gap-{d}']['first_single'],'balance':B[f'h025-gap-{d}']['balance_ratio_mean']}|cut(G[d],30) for d in (7,10,14)},'R':10,'Re':200,'a':2}
E26={'runs':{n:{k:B[n][k] for k in ('threads','closure_max','Pi_peak','Pi_peak_t','forward_flux_fraction')} for n in B},'Pi_t':R96['shell_t'],'Pi':[[round(v,9) for v in r[:24]] for r in R96['Pi']]}
E27=K
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=24,slug='pass-through',d=E24,title='Pass-Through',eq='at Re 480 with thin cores the rear ring threads the front one, once',tier='(torroid · sid) · the half leapfrog',
  tag='The rear ring shrinks, slips through, and comes out ahead. Then it fades.',
  eli5='Two smoke rings, one behind the other, on a bigger board with thinner, faster rings than last time. This time the trick happened: the back ring shrank, sped up, and slipped right through the middle of the front ring, coming out ahead. But it was worn out by the squeeze and faded away soon after, so the dance happened once, not over and over.',
  body=['96³ torus, two rings radius 12, core 1.5, Γ = 0.8, 8 apart, τ = 0.505 (Reynolds number 480), 2,000 steps sampled every 20, solved in C (matches the Python solver to 2×10⁻¹⁰).','A pass-through: the axial separation ΔZ changes sign between the nearest non-zero samples, with both rings present on both sides. Before it, the rear ring is the smaller (ΔR = +6).','After it, the threading ring\'s swirl peak falls below a quarter of the other\'s; no second pass. A full repeating leapfrog was not reached: AMBER/open.'],
  draw="SERIES=()=>{const o=[];[0,10,14,15,16,17,19,22].forEach((i,n)=>{if(i<E.t.length)o.push([E.t[i],E.dZ[i],E.dR[i],E.two[i],n*14-50]);});o.R=E.R;return o;};",
  ids=[('exactly one pass-through (ΔZ flips sign with both rings present)',"E.threads.length===1",True),('the rear ring is the smaller one going through (ΔR ≥ 4)',"E.dR.slice(10,16).every(v=>v>=4)",True),('afterwards the threading ring falls below 25% of the other',"E.later_weak.slice(5).every(v=>v<0.25)",True),('a full repeating leapfrog (a second pass)',"E.threads.length>=2",False),('energy balance within 2%',"Math.abs(E.balance_mean-1)<0.02",True)],
  bad="E.threads=[]",limits='One Reynolds number above 200; the repeating dance needs thinner cores still (a 128³ board or finer).'),
 dict(n=25,slug='merge-boundary',d=E25,title='The Merge Boundary',eq='gap 7: merge · gap 10: one pass at step ~340 · gap 14: one pass at step ~660',tier='(torroid · sid) · where merging turns into passing',
  tag='Close enough and two become one; a little further and one goes through.',
  eli5='Same two smoke rings, started at three distances apart. Close together (7), they melt into one ring before anything else can happen. Further apart (10 and 14), the back ring has room to shrink and slip through the front one, and the further apart they start, the longer that takes. Somewhere between 7 and 10 is the line between "melt together" and "pass through".',
  body=['64³, rings radius 10, core 2, Γ = 1, τ = 0.515 (Reynolds number 200), 2,400 steps each, at gaps 7, 10 and 14.','Gap 7 merges by step 120 with no pass. Gaps 10 and 14 thread once (steps 320–360 and 640–680), then the threading ring fades. The boundary lies between 7 and 10 at this Reynolds number.'],
  draw="SERIES=()=>{const o=[];[['7',3],['10',8],['14',16]].forEach(([d,i],n)=>{const s=E.gaps[d];o.push([s.t[i],s.dZ[i],s.dR[i],s.two[i],n*26-26]);});o.R=E.R;return o;};",
  ids=[('gap 7 never threads and merges by step 200',"E.gaps['7'].threads.length===0&&E.gaps['7'].first_single<=200",True),('gaps 10 and 14 each thread exactly once',"E.gaps['10'].threads.length===1&&E.gaps['14'].threads.length===1",True),('the wider gap threads later',"E.gaps['14'].threads[0][0]>E.gaps['10'].threads[0][0]",True),('all three keep the energy balance within 1%',"['7','10','14'].every(d=>Math.abs(E.gaps[d].balance-1)<0.01)",True)],
  bad="E.gaps['7'].threads=[[100,140]]",limits='Three gaps at one Reynolds number; the boundary is bracketed (7–10), not located.'),
 dict(n=26,slug='energy-flux',d=E26,title='Energy Flux Between Scales',eq='Π(k) > 0 at 82–95% of samples · peaks just before the rings thread',tier='[box · id] · the cascade, measured',
  tag='The share of small scales never grew. The flow into them never stopped.',
  eli5='Last time we said energy wasn\'t moving from big swirls to small ones, because the small swirls never got any bigger. That was wrong. We built a meter that measures the flow itself, scale by scale, and it balances to fifteen decimal places. Energy is flowing down to the small swirls almost all the time, and most strongly just before the rings pass through each other. The small swirls never grow because stickiness eats them as fast as they\'re fed.',
  body=['T(k): energy the nonlinear term moves into Fourier shell k, in skew-symmetric form ½[(u·∇)u + ∇·(uu)], whose discrete Fourier sum against u is exactly zero. Π(k) = −Σ_{k′≤k} T(k′): energy crossing scale k toward smaller scales.','Two meter faults caught by the meter\'s own closure check before this page: the advective form (closure 54%, correction N6) and dropping the corner shells above N/2 (9%). Now 10⁻¹⁵ on every sample of every run.','Tombstone 106: H023 read "no forward cascade" from a falling small-scale share; the flux shows the cascade present, dissipated as fast as it arrives.'],
  draw=None,
  ids=[('the transfer closes (Σ T = 0) to 1e-13 on every sample of every run',"Object.values(E.runs).every(r=>r.closure_max<1e-13)",True),('the flux points to small scales at most samples and scales (> 80%) in every run',"Object.values(E.runs).every(r=>r.forward_flux_fraction>0.8)",True),('it peaks before the threading (96³ and gap 10)',"E.runs['h024-leapfrog-96'].Pi_peak_t<E.runs['h024-leapfrog-96'].threads[0][0]&&E.runs['h025-gap-10'].Pi_peak_t<E.runs['h025-gap-10'].threads[0][0]",True),('H023\'s reading: no forward cascade (flux toward small scales under half the time)',"Object.values(E.runs).every(r=>r.forward_flux_fraction<0.5)",False)],
  bad="E.runs['h025-gap-7'].closure_max=0.5",limits='The lattice fluid is weakly compressible; the skew-symmetric form closes the transfer exactly but the pressure-work term of a compressible fluid is not measured.'),
 dict(n=27,slug='stirred-tournament',d=E27,title='The Stirred Tournament',eq='a Kolmogorov shear stirs the board: Life 18 → 10 → 3 → 6, Day&Night 23 → 31',tier='{brace · i} meets (torroid · sid) · the automata inside a flow',
  tag='Stir the board and the rule that wins by standing still loses.',
  eli5='Back to our four teams on a flat board, but now the board is being stirred, like a river where each lane flows at a different speed. Life wins by building little houses that stay put. Stirring tears those houses apart, so Life loses lots of games. Day&Night, which doesn\'t rely on standing still, wins more. And stirring does something we had never seen on a still board: sometimes only one team is left.',
  body=['The 2D tournament (144², 24 arrangements × 2 seeds, 300 steps) with the board advected each step by a Kolmogorov flow u_x(y) = U sin(2πy/N), a steady shear that solves the forced 2D Navier–Stokes equations. Advection shifts whole rows by whole cells, a permutation: no cell is created or destroyed by the flow.','Prediction written before running: stirring hurts Life most (its edge is still selves, H001). It did.'],
  draw=None,
  ids=[('no stirring reproduces the still-board tournament exactly',"E.control_U0_equals_dims===true",True),('every stirred run cuts Life\'s wins to 10 or fewer (from 18)',"E.rows.slice(1).every(r=>r.wins.Life<=10)",True),('Day&Night wins more in every stirred run',"E.rows.slice(1).every(r=>r.wins.DayNight>E.rows[0].wins.DayNight)",True),('stirring makes lone survivors (none in the still 2D board)',"E.rows[0].alive_hist[1]===0&&E.rows.slice(2).every(r=>r.alive_hist[1]>0)",True)],
  bad="E.rows[1].wins.Life=18",limits='One flow shape (a single sine shear) at four speeds; whole-cell shifts only.'),
]
BARS={26:"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=E.Pi,nt=S.length,nk=S[0].length;let mx=0;S.forEach(r=>r.forEach(v=>mx=Math.max(mx,Math.abs(v))));
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Z*Math.sin(.55);Z=y*Math.sin(.55)+Z*Math.cos(.55);const s=H*1.6/(Z+2.6);return[W/2+X*s*1.25,H*0.62-Y*s*1.25,Z];};
 for(let i=0;i<nt;i++){g.beginPath();for(let k=1;k<nk;k++){const v=S[i][k]/mx,q=P(k/nk,v*0.6,i/(nt-1));k>1?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.strokeStyle="rgba(192,57,43,"+(0.3+0.6*(1-i/nt))+")";g.stroke();}
 g.strokeStyle="rgba(74,80,96,.6)";g.beginPath();let a=P(0,0,0),b=P(1,0,0);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);a=P(0,0,1);b=P(1,0,1);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("Π(k) for the 96³ run: shell left to right, time into the page; above the zero lines = energy flowing to smaller scales",10,H-8);}""",
 27:"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const R=["Life","HighLife","DayNight","Morley"],nr=E.rows.length;
 const P=(x,y,z)=>{x-=2;z-=nr/2;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=H*0.9/(Z+9);return[W/2+X*s*1.6,H*0.66+Y*s*1.6,Z];};
 const pal=[[196,163,90],[26,82,118],[125,60,152],[192,57,43]];const B=[];E.rows.forEach((r,j)=>R.forEach((n,i)=>B.push([i,j,r.wins[n]/48*3,i])));B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
 B.forEach(([i,j,h,c])=>{const w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,j+b));if(h<=0){g.fillStyle="rgba("+pal[c].join(",")+",.3)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();return;}
  const top=F.map(([a,b])=>P(i+a,h,j+b));[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+pal[c].map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
  g.fillStyle="rgb("+pal[c].join(",")+")";g.beginPath();top.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
 g.font="11px JetBrains Mono, monospace";E.rows.forEach((r,j)=>{const q=P(-1,0,j);g.fillStyle="#4a5060";g.fillText("U="+r.U,q[0]-40,q[1]);});R.forEach((n,i)=>{const q=P(i,0,nr);g.fillStyle="rgb("+pal[i].join(",")+")";g.fillText(n,q[0]-20,q[1]+12);});g.fillStyle="#4a5060";g.fillText("games won of 48, by rule and stirring speed",10,H-8);}"""}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=82
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h023-fourier-shells.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-19</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/rings_run.py · brace/fluid/boundary.py · brace/fluid/kolmogorov_ca.py  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H024-H027; identities I082-I%03d'%(start-1))
