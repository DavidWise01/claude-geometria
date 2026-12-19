# Builds the ten {brace[box(torroid)]} instruments, docs/h001-...html to docs/h010-...html, cern house style:
# one page per instrument, evidence embedded and fingerprinted, every identity re-checked in the browser, a planted
# bad value that must break at least one identity, a 3D canvas, the ELI5, the BASIC block, ornament declared.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
J=lambda p:json.load(open(p))
E={'h001':J(os.path.join(EV,'h001-selves4.json')),'h002':J(os.path.join(EV,'h002-refine.json')),'h003':J(os.path.join(EV,'h003-fine.json')),
   'h004':J(os.path.join(EV,'h004-period16.json')),'h005':J(os.path.join(BR,'box','time.json')),'h006':J(os.path.join(EV,'h006-append-only.json')),
   'h007':J(os.path.join(EV,'h007-owed.json')),'h008':J(os.path.join(EV,'h008-mirror.json')),'h009':J(os.path.join(EV,'h009-others3d.json'))}
for k in ('h001',):
    for n in ('Life','HighLife','DayNight','Morley'):
        E[k][n]={a:b for a,b in E[k][n].items() if not a.endswith('keys')}
E['h004']={a:b for a,b in E['h004'].items() if a!='rows'}|{'rows_species_period':[r['species_period'] for r in E['h004']['rows']]}
R4=['Life','HighLife','DayNight','Morley']
P=[
 dict(n=1,slug='define-self',tier='{brace · i} · sec 1 define self',title='Define Self',eq='Life 13 · HighLife 12 · Morley 9 · Day&Night 2 still selves',
  tag='A rule is what it can hold still.',
  eli5='Give each rule a little 4×4 window and try every possible drawing inside it: 65,535 drawings. Some drawings never move. Those are the rule\'s "selves". Life has 13 different ones (blocks, boats, ponds…). Day&Night has only 2. A rule with lots of still shapes has lots of ways to hold its ground.',
  body=['Every pattern inside a 4×4 box, on a 14² torus, run under one rule alone for up to 30 steps. A pattern unchanged after one step is a still self; one that returns to its exact start is an oscillating self. Shapes are counted up to the eight symmetries of the square.','Cross-check: the 3×3 corner of this Node search reproduces the earlier Python count exactly (Life 8, HighLife 6, Day&Night 1, Morley 5).'],
  data='h001',bars=dict(rows=R4,cols=['still shapes','oscillating shapes'],vals="R.map(n=>[E[n].still_shapes_D4,E[n].osc_shapes_D4])"),
  ids=[('Life has 13 still shapes (up to symmetry)',"E.Life.still_shapes_D4===13",True),('HighLife has 12; it loses one of Life\'s to its sixth birth',"E.HighLife.still_shapes_D4===12",True),
       ('Day&Night has 2 still shapes',"E.DayNight.still_shapes_D4===2",True),('Morley has 9',"E.Morley.still_shapes_D4===9",True),
       ('every rule\'s smallest still self is 4 cells',"R.every(n=>E[n].smallest_still===4)",True),('Day&Night oscillates with periods 2, 4 and 16',"JSON.stringify(E.DayNight.periods)==='[2,4,16]'",True),
       ('Life and HighLife oscillate only with period 2 (inside 4×4)',"E.Life.periods.join()==='2'&&E.HighLife.periods.join()==='2'",True),('the 3×3 subset reproduces the Python count',"E.check_3x3_matches_python===true",True)],
  bad="E.Life.still_shapes_D4=14",limits='Only selves that fit in a 4×4 box; larger still lifes (e.g. the 5×5 ones) are not counted.',tool='brace/tools/selves4.js'),
 dict(n=2,slug='refine-self',tier='{brace · i} · sec 2 refine self',title='Refine Self',eq='B1 or B2 erases every still self; S2 leaves one',
  tag='Change one digit and see which selves survive.',
  eli5='Take each rule and change just one of its numbers. Then check its still shapes again. Some changes don\'t matter at all; every shape still sits still. Some changes wreck everything: if a rule is allowed to be born next to just 1 or 2 neighbours, no still shape survives, because new cells keep popping up around it.',
  body=['Each rule\'s still shapes from H001, under each of the rule\'s 18 one-digit flips (adding or removing one birth or survival count). Counted: how many of its still shapes stay still.'],
  data='h002',bars=dict(rows=R4,cols=['B0','B1','B2','B3','B4','B5','B6','B7','B8','S0','S1','S2','S3','S4','S5','S6','S7','S8'],vals="R.map(n=>['B0','B1','B2','B3','B4','B5','B6','B7','B8','S0','S1','S2','S3','S4','S5','S6','S7','S8'].map(f=>E[n].kept_by_flip[f]/Math.max(1,E[n].still_shapes)))"),
  ids=[('B1 and B2 erase all 13 of Life\'s still shapes',"E.Life.kept_by_flip.B1===0&&E.Life.kept_by_flip.B2===0",True),('removing S2 leaves Life exactly 1 still shape',"E.Life.kept_by_flip.S2===1",True),
       ('11 of Life\'s 18 flips keep every still shape',"E.Life.flips_keeping_all.length===11",True),('every rule loses all its still selves under B1',"R.every(n=>E[n].kept_by_flip.B1===0)",True)],
  bad="E.Life.kept_by_flip.B1=3",limits='Stillness only; a flipped rule may turn a still shape into an oscillator, counted here as lost.',tool='brace/tools/measure.py h002'),
 dict(n=3,slug='fine-self',tier='{brace · i} · sec 3 fine self',title='Fine Self',eq='26 lamps · 26 planted bad inputs (25 before this build) · 38 tombstones',
  tag='The gates that keep a self honest, counted from the repo itself.',
  eli5='Every test in this repo is supposed to have a "trap": a wrong answer planted on purpose that the test must catch. If a test never catches anything, you can\'t tell whether it works or is asleep. So we counted the traps. Twenty-five tests had one; one test had none, so we gave it one. Now all 26 do. We also counted the headstones we keep for ideas that turned out to be wrong: 38 of them.',
  body=['Counted from the repository: the lamps listed in CI, whether each lamp\'s source carries a planted bad input, the planted bad inputs in the in-browser tests, and the tombstones.','Correction N1: the count was 25 of 26 when first measured; q-ring-split had no known-bad. One was appended to it in this build and the count re-measured.'],
  data='h003',bars=dict(rows=['lamps','headless pages','tombstones'],cols=['count'],vals="[[E.lamps],[E.headless_pages],[E.tombstones]]"),
  ids=[('every CI lamp carries a planted bad input',"E.lamps_with_known_bad===E.lamps",True),('26 lamps',"E.lamps===26",True),('every headless page test plants at least 3 bad inputs',"Object.values(E.headless_by_file).every(v=>v>=3)",True),('38 tombstones',"E.tombstones===38",True)],
  bad="E.lamps_with_known_bad=E.lamps-1",limits='Counts the presence of a planted bad input, not its strength.',tool='brace/tools/measure.py h003'),
 dict(n=4,slug='period-sixteen',tier='[box · id] · sec 1 define time related to self',title='Period Sixteen',eq='38 of 38 period-16 games: Day&Night alone carries the 16',
  tag='The long games keep time with Day&Night\'s own clock.',
  eli5='Earlier we found 38 long games that repeat every 16 steps, like a song on loop. Separately, we found that Day&Night can make a little shape that repeats every 16 steps. Are they the same thing? Yes. In all 38 games, when we look at each team separately, only Day&Night\'s cells take 16 steps to repeat; the other teams repeat every 1, 2 or 4.',
  body=['Each of the 38 period-16 long games was replayed to the step it entered its loop, then 16 more. For each species, the period of its own cells alone.','This joins two tiers: H001 found Day&Night\'s period-16 small selves; here they set the period of whole games.'],
  data='h004',bars=dict(rows=['Life','HighLife','DayNight','Morley'],cols=['period 1','period 2','period 4','period 16'],vals="R.map(n=>[1,2,4,16].map(p=>E.rows_species_period.filter(r=>r[n]===p).length/38))"),
  ids=[('38 period-16 games',"E.games===38",True),('in all 38, Day&Night is the only species with period 16',"E.carriers_of_period_16[\"('DayNight',)\"]===38",True),('no other species ever has period 16 in them',"E.rows_species_period.every(r=>['Life','HighLife','Morley'].every(n=>r[n]!==16))",True),('every other species\' period divides 4',"E.rows_species_period.every(r=>['Life','HighLife','Morley'].every(n=>4%r[n]===0))",True)],
  bad="E.rows_species_period[0].Life=16",limits='Shows Day&Night carries the period; does not show it is the same 16-cycle shape as H001\'s small selves.',tool='brace/tools/measure.py h004'),
 dict(n=5,slug='cell-is-an-angle',tier='[box · id] · sec 2 {{year,month,day[[hour,minute,second((degree,arcminute,arcsecond))]]}}',title='A Cell Is an Angle',eq='96 → 3°45′00″ · 28 → 12°51′25 5/7″ · 384 steps = 360°',
  tag='On a torus the innermost clock is the angle.',
  eli5='The board is a doughnut, so walking across it is walking round a circle. Each square is a slice of that circle, just like minutes on a clock face. On the 96-square board each slice is 3 degrees 45 minutes, a clean number. Only one board, 28 squares round, gives slices that don\'t come out to a whole arcsecond.',
  body=['Exact fractions. A full turn is 360 × 60 × 60 = 1,296,000 arcseconds; a board of side N lands on whole arcseconds iff N divides that number.'],
  data='h005',bars=dict(rows="Object.keys(E.boards)",cols=['degrees per cell'],vals="Object.values(E.boards).map(b=>[360/b.N])"),
  ids=[('one cell of the 96-torus is exactly 13,500″ (3°45′00″)',"1296000/96===13500",True),('the 28-torus does not land on a whole arcsecond',"1296000%28!==0&&E.boards['3D dims 28'].whole_arcsecond===false",True),('every other board used does',"Object.values(E.boards).filter(b=>b.N!==28).every(b=>1296000%b.N===0)",True),('a ship (1 cell per 4 steps) needs 384 steps for one turn of the 96-torus',"4*96===384",True)],
  bad="E.boards['3D dims 28'].whole_arcsecond=true",limits='Angle is a reading of position, not a physical rotation; nothing here measures a field.',tool='brace/box/time.py'),
 dict(n=6,slug='append-only',tier='[box · id] · sec 3 past lives, present reads, future writes',title='Append Only',eq='11/11 pages, 38/38 tombstones written once · AUTOMATA.md lost 6 lines',
  tag='The future may only write; git says whether it did.',
  eli5='Our rule: never rub anything out, only add new pages. We asked git, the repo\'s diary, whether we kept the rule. All 11 earlier pages and all 38 headstones were written once and never touched again. But the summary record lost 6 lines when we fixed some rows in place. That broke the rule, and we say so.',
  body=['From git history: commits touching each frozen page and tombstone, and lines added and deleted over the life of the three running records.','Correction N2: AUTOMATA.md was edited in place in v0+17 (rows restated). The rule was broken there; the edits are recorded, not undone.'],
  data='h006',bars=dict(rows=['AUTOMATA.md','WORKFLOW.ascii','lean/Torus.lean'],cols=['lines added','lines deleted'],vals="['AUTOMATA.md','WORKFLOW.ascii','lean/Torus.lean'].map(f=>[E[f].lines_added,E[f].lines_deleted])"),
  ids=[('every frozen page written exactly once',"E.pages_touched_once===E.ocho_pages",True),('every tombstone written exactly once',"E.tombstones_touched_once===E.tombstones",True),('WORKFLOW.ascii and the Lean file never lost a line',"E['WORKFLOW.ascii'].lines_deleted===0&&E['lean/Torus.lean'].lines_deleted===0",True),('AUTOMATA.md is append-only',"E['AUTOMATA.md'].lines_deleted===0",False)],
  bad="E.pages_touched_once=E.ocho_pages-1",limits='Squash merges hide edits made inside a single pull request.',tool='brace/tools/measure.py h006'),
 dict(n=7,slug='owed-to-others',tier='(torroid · sid) · sec 1 self to others',title='Owed to Others',eq='others decide 0.5–1.9% of survivals and 0.9–1.6% of deaths',
  tag='How much of each self\'s fate is decided by the others.',
  eli5='Under our rules a cell counts all its neighbours, its own team and the other teams. So we asked: how often does a cell live only because other teams are next to it, or die only because of them? Not often: one or two times in a hundred. Morley leans on the others most; Day&Night least.',
  body=['12 tournament games (144², 300 steps). For every live cell at every step: did it survive, and would the answer change if the other species\' cells were not counted?'],
  data='h007',bars=dict(rows=R4,cols=['survived only with others %','died only because of others %'],vals="R.map(n=>{const r=E.by_rule[n];return[100*r.survived_only_with_others/r.survived,100*r.died_only_because_of_others/r.died]})"),
  ids=[('for every rule, under 2% of survivals depend on others',"R.every(n=>E.by_rule[n].survived_only_with_others/E.by_rule[n].survived<0.02)",True),('Morley owes the most survivals to others',"R.every(n=>E.by_rule.Morley.survived_only_with_others/E.by_rule.Morley.survived>=E.by_rule[n].survived_only_with_others/E.by_rule[n].survived)",True),('Day&Night owes the fewest',"R.every(n=>E.by_rule.DayNight.survived_only_with_others/E.by_rule.DayNight.survived<=E.by_rule[n].survived_only_with_others/E.by_rule[n].survived)",True)],
  bad="E.by_rule.Life.survived_only_with_others=E.by_rule.Life.survived",limits='Per step, in 2D only. Small per-step shares compound over hundreds of steps (H009 shows how much).',tool='brace/tools/measure.py h007'),
 dict(n=8,slug='mirror',tier='(torroid · sid) · sec 2 receive, deceive (mirror), reflect',title='Mirror',eq='mirror · transpose · turn · shift: 40 of 40 each, bit for bit',
  tag='The law cannot tell a board from its reflection.',
  eli5='If you flip the board like a mirror, or turn it around, or slide it, the game should play out the same way, just flipped. We checked 40 random games four ways. Every one matched exactly. And when all four teams play by the same rules, nobody wins much more than anyone else.',
  body=['40 random four-species boards (64²), 20 steps, against their left-right mirror, transpose, half-turn and a shift. Plus the same-rule tournament (v0+12): four copies of Life.'],
  data='h008',bars=dict(rows=['mirror','transpose','turn','shift'],cols=['matched of 40'],vals="[[E.mirror_lr],[E.transpose],[E.rotate180],[E.shift]]"),
  ids=[('all four symmetries hold on all 40 boards',"['mirror_lr','transpose','rotate180','shift'].every(k=>E[k]===40)",True),('the same-rule null is fair (χ² < 7.81)',"(()=>{const w=['L1','L2','L3','L4'].map(k=>E.null_wins[k]);const m=w.reduce((a,b)=>a+b)/4;return w.reduce((a,v)=>a+(v-m)**2/m,0)<7.81})()",True),('the real tournament is not fair (Life 291 vs Morley 0)',"E.real_wins.Life===291&&E.real_wins.Morley===0",True)],
  bad="E.shift=39",limits='Symmetries of the square only; the law has no other symmetry tested here.',tool='brace/tools/measure.py h008'),
 dict(n=9,slug='others-not-self',tier='(torroid · sid) · sec 3 others != not self',title='Others ≠ Not Self',eq='3D: Day&Night 48 → 9 when others become not-self',
  tag='Day&Night\'s 3D crown is made of other people\'s cells.',
  eli5='Day&Night wins every game in the 3D world. We told every team to treat the other teams as empty space and count only their own kind. Day&Night\'s wins fell from 48 to 9, and HighLife took 39. Day&Night was only staying alive because the other teams\' cells pushed its neighbour count high enough.',
  body=['The tournament on the 3-torus (28³, fraction-matched rules, 48 games, 300 steps) and on the 2-torus, under the law and with each species counting only its own cells. Day&Night is also the only rule that is complement-symmetric (H-series v0+19).','This explains v0+16 (Day&Night owns 3D by survival): its survival band sits at high total counts, which it reaches only with the others\' cells.'],
  data='h009',bars=dict(rows=['2D law','2D own-count','3D law','3D own-count'],cols=R4,vals="[E['2D'].law,E['2D'].others_as_not_self,E['3D'].law,E['3D'].others_as_not_self].map(w=>R.map(n=>w[n]))"),
  ids=[('3D under the law: Day&Night wins 48 of 48',"E['3D'].law.DayNight===48",True),('3D with others as not-self: Day&Night wins 9',"E['3D'].others_as_not_self.DayNight===9",True),('…and HighLife takes 39',"E['3D'].others_as_not_self.HighLife===39",True),('2D: Day&Night 23 → 16',"E['2D'].law.DayNight===23&&E['2D'].others_as_not_self.DayNight===16",True),('only Day&Night is complement-symmetric',"Object.entries(E.complement_symmetric).every(([n,v])=>v===(n==='DayNight'))",True)],
  bad="E['3D'].others_as_not_self.DayNight=48",limits='One board size per dimension, 48 games each.',tool='brace/tools/measure.py h009'),
]
CSS='''@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=Inter:wght@300;500;700;900&family=JetBrains+Mono:wght@400;600&display=swap');
:root{--cream:#faf6ed;--cream-dark:#ede5d4;--gold:#c4a35a;--gold-dark:#9e7e3a;--slate:#2b3038;--soft:#4a5060;--faint:#7a8090;--lit-c:#155724;--lit-bg:#d4edda;--amber-c:#856404;--amber-bg:#fff3cd;--dead-c:#8b0000;--dead-bg:#f8d7da}
*{margin:0;padding:0;box-sizing:border-box}body{font-family:'EB Garamond',Georgia,serif;background:var(--cream);color:var(--slate)}
body::before{content:attr(data-n);position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);font-size:30vw;font-weight:900;color:rgba(196,163,90,.04);pointer-events:none;font-family:Inter,sans-serif}
.c{max-width:1000px;margin:0 auto;padding:2.5rem 1.5rem;position:relative}.hd{text-align:center;padding:2rem 1rem 1.5rem;border-bottom:3px solid var(--gold)}
.hd .num{font-family:Inter,sans-serif;font-size:3rem;font-weight:900;line-height:1.1}.hd .eq{font-family:Inter,sans-serif;font-weight:300;letter-spacing:.06em;color:var(--gold-dark);margin-top:.5rem}
.hd .tag{font-size:1.3rem;font-style:italic;color:var(--soft);margin-top:1rem}.iid{font-family:Inter,sans-serif;font-size:.7rem;letter-spacing:.25em;text-transform:uppercase;color:var(--faint);margin-top:1rem;text-align:center}
.eli5{background:#fff;border:2px solid var(--gold);padding:2rem 2.5rem;margin:2rem auto;max-width:720px;position:relative}.eli5::before{content:"EXPLAIN LIKE I'M 5";position:absolute;top:-.75rem;left:2rem;background:var(--cream);padding:0 .8rem;font-family:Inter,sans-serif;font-size:.7rem;font-weight:700;letter-spacing:.25em;color:var(--gold-dark)}
.eli5 p{font-size:1.25rem;line-height:1.8}.body{max-width:720px;margin:1.5rem auto;font-size:1.08rem;line-height:1.8;color:var(--soft)}.body p{margin-bottom:.8rem}
.box{max-width:720px;margin:1.5rem auto;padding:1.3rem 1.5rem;background:#fff;border-left:4px solid var(--gold)}.box h3{font-family:Inter,sans-serif;font-size:.75rem;letter-spacing:.2em;text-transform:uppercase;color:var(--gold-dark);margin-bottom:.7rem}
table{width:100%;border-collapse:collapse;font-family:'JetBrains Mono',monospace;font-size:.78rem}td,th{padding:.35rem .4rem;border-bottom:1px solid var(--cream-dark);text-align:left}
.st{font-family:Inter,sans-serif;font-size:.65rem;font-weight:700;padding:.15rem .45rem;border-radius:3px;letter-spacing:.1em}.LIT{color:var(--lit-c);background:var(--lit-bg)}.AMBER{color:var(--amber-c);background:var(--amber-bg)}.DEAD{color:var(--dead-c);background:var(--dead-bg)}
button{font-family:Inter,sans-serif;font-size:.75rem;font-weight:700;letter-spacing:.1em;background:var(--slate);color:var(--cream);border:0;padding:.55rem 1rem;margin:.2rem .3rem .2rem 0;cursor:pointer}button.bad{background:var(--dead-c)}
pre{font-family:'JetBrains Mono',monospace;font-size:.75rem;line-height:1.5;white-space:pre-wrap;background:var(--cream-dark);padding:.8rem;margin-top:.6rem}
canvas{width:100%;background:radial-gradient(ellipse at 50% 40%,#fffdf6,#efe6d2);border:1px solid var(--cream-dark);margin-top:.5rem}
.nav{display:flex;justify-content:space-between;max-width:720px;margin:2rem auto;font-family:Inter,sans-serif;font-size:.75rem;letter-spacing:.15em}.nav a{color:var(--gold-dark);text-decoration:none}
.orn{max-width:720px;margin:1rem auto;font-size:.85rem;color:var(--faint);font-style:italic}'''
JS=r'''
const E0=__E__,STAMP="__STAMP__",R=["Life","HighLife","DayNight","Morley"],IDS=__IDS__,BARS=__BARS__,START=__START__;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const $=id=>document.getElementById(id);
function evalIds(E){return IDS.map(([t,x,exp],i)=>{let v;try{v=Function("E","R","return ("+x+")")(E,R);}catch(e){v=null;}const ok=v===exp;return{i:START+i,t,exp,v,stamp:ok?(exp?"LIT":"DEAD"):"BROKEN"};});}
function show(rows,el){el.innerHTML="<table><tr><th>id</th><th>claim</th><th>expected</th><th>stamp</th></tr>"+rows.map(r=>"<tr><td>I"+String(r.i).padStart(3,"0")+"</td><td>"+r.t+"</td><td>"+(r.exp?"holds":"fails (a recorded break)")+"</td><td><span class='st "+(r.stamp==="BROKEN"?"DEAD":r.stamp)+"'>"+(r.stamp==="BROKEN"?"BROKEN":r.stamp)+"</span></td></tr>").join("")+"</table>";}
function runAll(){const fp=fnv(JSON.stringify(E0));const rows=evalIds(JSON.parse(JSON.stringify(E0)));show(rows,$("ids"));
  const broken=rows.filter(r=>r.stamp==="BROKEN").length;$("out").textContent="fingerprint stamped "+STAMP+" · recomputed "+fp+" → "+(fp===STAMP?"MATCH  LIT":"MISMATCH  DEAD")+"\nidentities re-checked here: "+rows.length+" · as expected: "+(rows.length-broken)+" · broken: "+broken+"\n→ "+(broken===0&&fp===STAMP?"INSTRUMENT HOLDS":"INSTRUMENT BROKEN");return{fp:fp===STAMP,broken};}
function plantBad(){const E=JSON.parse(JSON.stringify(E0));(Function("E","R",BADCODE))(E,R);const rows=evalIds(E);const broken=rows.filter(r=>r.stamp==="BROKEN").length;
  $("out").textContent="KNOWN-BAD planted: "+BADCODE+"\nidentities broken by it: "+broken+" → "+(broken>0?"CAUGHT  LIT":"MISSED  DEAD (the instrument is blind)");return broken;}
let ang=0.7;function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
  const rows=BARS.rows,cols=BARS.cols,vals=BARS.vals;let mx=0;vals.forEach(r=>r.forEach(v=>mx=Math.max(mx,Math.abs(v))));mx=mx||1;
  const nr=rows.length,nc=cols.length,P=(x,y,z)=>{x-=nc/2;z-=nr/2;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=Math.min(W,H)*0.9/(Z+Math.max(nr,nc)+4);return[W/2+X*s*1.6,H*0.62+Y*s*1.6,Z];};
  g.strokeStyle="rgba(158,126,58,.35)";for(let i=0;i<=nc;i++){const a=P(i-.5,0,-.5),b=P(i-.5,0,nr-.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}for(let j=0;j<=nr;j++){const a=P(-.5,0,j-.5),b=P(nc-.5,0,j-.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}
  const B=[];for(let j=0;j<nr;j++)for(let i=0;i<nc;i++)B.push([i,j,vals[j][i]/mx*3]);B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
  const pal=[[196,163,90],[26,82,118],[125,60,152],[192,57,43],[26,107,58]];
  B.forEach(([i,j,h])=>{const c=pal[j%pal.length],w=.32,F=[[-w,-w],[w,-w],[w,w],[-w,w]],bot=F.map(([a,b])=>P(i+a,0,j+b));if(h<=0.001){g.fillStyle="rgba("+c.join(",")+",.25)";g.beginPath();bot.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();return;}
    const top=F.map(([a,b])=>P(i+a,h,j+b));[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.6,.8,.65,.85][k];g.fillStyle="rgb("+c.map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
    g.fillStyle="rgb("+c.join(",")+")";g.beginPath();top.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
  g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";rows.forEach((r,j)=>{const q=P(-1.2,0,j);g.fillText(String(r).slice(0,16),q[0]-70,q[1]);});
  if(nc<=6)cols.forEach((c,i)=>{const q=P(i,0,nr+.4);g.fillText(c.slice(0,14),q[0]-30,q[1]+12);});g.fillText("height = value (scaled to the largest) · drag the slider to turn",10,H-8);}
window.addEventListener("load",()=>{runAll();draw();});
'''
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
def jsval(expr,E):  # evaluate the bar expressions in node, so the page embeds plain numbers
    code="const E="+json.dumps(E)+",R="+json.dumps(R4)+";console.log(JSON.stringify("+expr+"))"
    return json.loads(subprocess.run(['node','-e',code],capture_output=True,text=True,check=True).stdout)
def slugname(p): return f"h{p['n']:03d}-{p['slug']}.html"
start=1; pages=P+[None]
for idx,p in enumerate(P):
    Ed=E[p['data']]; b=p['bars']; rows=jsval(b['rows'],Ed) if isinstance(b['rows'],str) else b['rows']; bars={'rows':rows,'cols':b['cols'],'vals':jsval(b['vals'],Ed)}
    prev=slugname(P[idx-1]) if idx>0 else 'index.html'; nxt=slugname(P[idx+1]) if idx+1<len(P) else 'h010-the-reckoning.html'
    basic='\n'.join([f"{(idx+1)*10} REM {p['title'].upper()} · {p['tier']}",f"{(idx+1)*10+1} PRINT \"{p['eq']}\"",f"{(idx+1)*10+2} FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",
        f"{(idx+1)*10+2}.1 IF A CLAIM BREAKS, THE PAGE SAYS BROKEN, NOT LIT",f"{(idx+1)*10+3} PLANT {p['bad']}",f"{(idx+1)*10+3}.1 THE PLANT MUST BREAK AT LEAST ONE CLAIM, OR THE PAGE IS BLIND",f"{(idx+1)*10+4} LIMIT \"{p['limits']}\""])
    js=JS.replace('__E__',json.dumps(Ed,separators=(',',':'))).replace('__STAMP__',stamp(Ed)).replace('__IDS__',json.dumps([[t,x,e] for t,x,e in p['ids']])).replace('__BARS__',json.dumps(bars)).replace('__START__',str(start))
    js=js.replace('BADCODE',json.dumps(p['bad']))
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · claude-geometria · 2026-12-18</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="460"></canvas></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>{p['tool']}  →  evidence embedded above (fingerprint {stamp(Ed)})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: the faint background numeral, the gold rules, the bar perspective and shading. Everything else is load-bearing.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slugname(p)),'w').write(html); p['start']=start; p['file']=slugname(p); start+=len(p['ids'])
json.dump([{k:p[k] for k in ('n','slug','title','tier','eq','start','file')}|{'ids':[[t,e] for t,_,e in p['ids']]} for p in P],open(os.path.join(EV,'pages.json'),'w'),indent=1)
print('built',len(P),'pages; identities',start-1)
