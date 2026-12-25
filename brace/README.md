# {brace · `i` · self}

`{brace[box(torroid)]}` — this repo read as three nested tiers. The brace is the self, the box inside it is time, the
torroid inside that is the others. Applied to the competing cellular automata: **a rule is a self, a run is its time,
the torus is where it meets the others.** This is an overlay: it points at work already in the repo and moves nothing.

Inside: [box/](box/README.md) · inside that: [box/torroid/](box/torroid/README.md)

## sec 1 · define self
A rule is its digits: B (when an empty cell is born) and S (when a live cell stays). Life B3/S23, HighLife B36/S23,
Day&Night B3678/S34678, Morley B368/S245 ([automata/engine.py](../automata/engine.py)).
**New, measured** ([self.py](self.py) → [self.json](self.json)): every pattern in a 3x3 box, under one rule alone:

| rule | still selves | smallest | oscillating selves | periods |
|---|---|---|---|---|
| Life | 8 | 4 cells (block, tub) | 2 (the blinker, two ways) | 2 |
| HighLife | 6 | 4 | 2 | 2 |
| Day&Night | 1 | 4 | 35 | 2, 4, 16 |
| Morley | 5 | 4 | 38 | 2, 4 |

Life has the most ways to stand still. That is the shape-mix result of v0+16 seen from inside: Life keeps its ground
because it has the most still selves to keep it with. **LIT**

## sec 2 · refine self
One digit at a time: the mutant lineages ([automata/mutants.py](../automata/mutants.py), v0+13) and the persistence
lineages ([automata/persist3.py](../automata/persist3.py), v0+16). Refinement under area or persistence always
floods: the self grows by adding digits.

## sec 3 · fine self
The gates that keep a self honest: every lamp has a known-bad that must fail
([AUTOMATA.md](../AUTOMATA.md), "How the instruments were kept honest"), and the tombstones in [graveyard/](../graveyard).

**Open (AMBER):** Day&Night has a period-16 small self, and 38 of the 120 long 2D games loop with period 16. Whether
those loops are Day&Night's oscillator is not checked.

## v0+20 · the series, built out (cern form)
Ten instruments, one per section of the brace brief, each a single page with its evidence embedded, every identity
re-checked in the browser, a planted bad value that must break a claim, a 3D view, and the ELI5.

## H001 — Define Self
- [Instrument](../docs/h001-define-self.html) · [evidence](evidence/h001-selves4.json) · [tool](tools/selves4.js)
- every pattern in a 4×4 box (65,535), each rule alone: still shapes up to symmetry Life 13, HighLife 12, Morley 9, Day&Night 2
## H002 — Refine Self
- [Instrument](../docs/h002-refine-self.html) · [evidence](evidence/h002-refine.json) · [tool](tools/measure.py)
- one-digit flips: B1 or B2 erase every rule's still selves; without S2 Life keeps 1 of 13
## H003 — Fine Self
- [Instrument](../docs/h003-fine-self.html) · [evidence](evidence/h003-fine.json)
- 26 CI lamps, all with a planted bad input (q-ring-split had none; one appended: correction N1); 38 tombstones
## H004 — Period Sixteen
- [Instrument](../docs/h004-period-sixteen.html) · [evidence](evidence/h004-period16.json)
- in all 38 period-16 long games, Day&Night alone carries the 16 (joins H001's period-16 selves to the long games)
## H005 — A Cell Is an Angle
- [Instrument](../docs/h005-cell-is-an-angle.html) · [evidence](box/time.json) · [tool](box/time.py)
- 96 → 3°45′00″; the 28-torus alone misses a whole arcsecond; 384 steps = one turn
## H006 — Append Only
- [Instrument](../docs/h006-append-only.html) · [evidence](evidence/h006-append-only.json)
- pages and tombstones written once; AUTOMATA.md lost 6 lines in v0+17 (correction N2, tombstone 102)
## H007 — Owed to Others
- [Instrument](../docs/h007-owed-to-others.html) · [evidence](evidence/h007-owed.json)
- others decide 0.5–1.9% of survivals and 0.9–1.6% of deaths per step; Morley owes most, Day&Night least
## H008 — Mirror
- [Instrument](../docs/h008-mirror.html) · [evidence](evidence/h008-mirror.json)
- mirror, transpose, half-turn, shift: 40 of 40 each, bit for bit; the same-rule null is fair
## H009 — Others ≠ Not Self
- [Instrument](../docs/h009-others-not-self.html) · [evidence](evidence/h009-others3d.json)
- 3-torus: Day&Night 48 → 9 wins when each rule counts only its own cells; HighLife takes 39
## H010 — The Reckoning
- [Instrument](../docs/h010-the-reckoning.html) · [series index](evidence/pages.json) · [tool](tools/build_reckoning.py)
- 10 instruments · 39 identities · 38 LIT · 1 DEAD (a recorded break) · 2 corrections

## v0+21 · the fluid arc, H011–H020: the brace in 3D, Navier–Stokes
A cellular automaton whose averages obey the Navier–Stokes equations: D3Q19 lattice Boltzmann on a 3-torus
([fluid/lbm.py](fluid/lbm.py), measurements [fluid/measure_fluid.py](fluid/measure_fluid.py)).
## H011 — Nineteen Velocities
- [Instrument](../docs/h011-nineteen-velocities.html) · [evidence](evidence/h011-lattice.json) · exact isotropic weights; mass and momentum conserved to 1e-13
## H012 — Viscosity
- [Instrument](../docs/h012-viscosity.html) · [evidence](evidence/h012-viscosity.json) · ν = (τ−½)/3 within 0.1% up to τ = 1, 0.65% at τ = 2
## H013 — Negative Viscosity
- [Instrument](../docs/h013-negative-viscosity.html) · [evidence](evidence/h013-negative.json) · τ = ½ holds still; τ = 0.45 grows 13× and blows up at step 70
## H014 — Taylor–Green
- [Instrument](../docs/h014-taylor-green.html) · [evidence](evidence/h014-taylor-green.json) · 3D energy decay at 6νk² within 1.4%
## H015 — Isotropy
- [Instrument](../docs/h015-isotropy.html) · [evidence](evidence/h015-isotropy.json) · axis and diagonal waves agree to 0.02%
## H016 — Arrow of Time
- [Instrument](../docs/h016-arrow-of-time.html) · [evidence](evidence/h016-arrow.json) · energy only falls; negative viscosity runs it backwards
## H017 — Vortex Ring
- [Instrument](../docs/h017-vortex-ring.html) · [evidence](evidence/h017-ring.json) · Kelvin bare: 27% off (tombstone 103); with core growth and backflow: within 1.1%
## H018 — Ring and Mirror
- [Instrument](../docs/h018-ring-and-mirror.html) · [evidence](evidence/h018-mirror.json) · head-on twins stay mirror-exact to 2.5e-14; the ring spreads 9.4 → 11.9
## H019 — Others ≠ Not Self (Fluid)
- [Instrument](../docs/h019-others-not-self-fluid.html) · [evidence](evidence/h019-others.json) · a twin behind widens the ring, its negation narrows it (tombstone 104)
## H020 — The Fluid Reckoning
- [Instrument](../docs/h020-the-fluid-reckoning.html) · [arc index](evidence/pages_fluid.json) · 31 identities, 29 LIT, 2 DEAD, 3 corrections

## v0+22 · Navier–Stokes in Hilbert and Jacobi space (H021–H023)
- [H021 — Leapfrog, in Jacobi Coordinates](../docs/h021-leapfrog-jacobi.html) · two rings read as (mean, separation) and (mean radius, radius difference); at Re 200 with thick cores they close in and MERGE, no leapfrog (tombstone 105: the first run's leapfrog was a detector artifact)
- [H022 — Energy Balance in Hilbert Space](../docs/h022-hilbert-balance.html) · dE/dt = −ν‖ω‖², measured/predicted 1.006 on average; Parseval to 1e-15
- [H023 — Fourier Shells](../docs/h023-fourier-shells.html) · energy per |k| shell, the principal axes of the viscous form; the small-scale share falls 8.9% → 1%, no cascade at Re 200
- [evidence](evidence/h021-leapfrog.json) · [tool](fluid/leapfrog.py)

## v0+23 · the four after H023 (H024–H027)
- [H024 — Pass-Through](../docs/h024-pass-through.html) · 96³, Re 480, thin cores: the rear ring threads the front one once, then fades; no repeating leapfrog yet
- [H025 — The Merge Boundary](../docs/h025-merge-boundary.html) · gap 7 merges; gaps 10 and 14 pass once (the wider later): the boundary lies between 7 and 10 at Re 200
- [H026 — Energy Flux Between Scales](../docs/h026-energy-flux.html) · Π(k) > 0 at 82–95% of samples, peaking before the threading; transfer closes to 1e-15 (tombstone 106: H023's "no cascade")
- [H027 — The Stirred Tournament](../docs/h027-stirred-tournament.html) · a Kolmogorov shear cuts Life 18 → 3–10 wins and lifts Day&Night 23 → 25–31; lone survivors appear
- C solver: [fluid/lbm.c](fluid/lbm.c) (matches Python to 2e-10) · [fluid/analyze.py](fluid/analyze.py) · [fluid/rings_run.py](fluid/rings_run.py) · [fluid/boundary.py](fluid/boundary.py) · [fluid/kolmogorov_ca.py](fluid/kolmogorov_ca.py)

## v0+24 · the next four (H028–H030)
- [H028 — The Second Approach](../docs/h028-second-pass.html) · 128³, core 1.2: a full pass with both rings surviving (75–90% strength), the roles swap, the second pass begins and ends in one ring
- [H029 — The Boundary, Located](../docs/h029-boundary-located.html) · gaps 7, 8, 9 merge; 10 and 14 pass: the switch lies between 9 and 10
- [H030 — Two Waves](../docs/h030-two-waves.html) · a second stirring shape; Life follows the shear at strong stirring, not at weak (tombstone 107)
- `brace-c` is now a required check (38)

## v0+25 · twelve apart, where the ring went, the boundary holds (H031–H033)
- [H031 — Twelve Apart](../docs/h031-gap-twelve.html) · 128³ started 12 apart: same story 200–400 steps later; the second pass fails because the new rear ring is only 1–2 cells smaller (8–9 the first time)
- [H032 — Where the Ring Went](../docs/h032-where-it-went.html) · circulation 0.92 + 0.70 → 1.50 + 0.12, total held: absorbed, not died out
- [H033 — The Boundary Holds, the Counter Fixed](../docs/h033-boundary-and-counter.html) · Re 300 gives the same 9/10 line; rings_run counts passes through 0 (passes.py, tombstone 108)

## v0+26 · what decides a pass, the swallow in the flux (H034–H035)
- [H034 — What Decides a Pass](../docs/h034-what-decides-a-pass.html) · 13 approaches: no 4-cell rule (tombstone 109); first crossings always 0.5–0.6 R ahead, failed second approaches 0.125 R; the 160³ run gated out
- [H035 — The Swallow in the Flux](../docs/h035-swallow-in-the-flux.html) · the ring-scale flux turns from backward to forward at the swallow; my "largest jump" prediction died on its wording (tombstone 110)
- [H032](../docs/h032-where-it-went.html) gains an appended v0+1 zoomed drawing (z 55–85)

## v0+27 · the cutoff below one cell, a stronger ring behind, the flip to 25 steps (H036–H038)
- [H036 — The Cutoff, Below One Cell](../docs/h036-sub-cell-cutoff.html) · swirl-weighted radii: every merge ≤ 4.60 cells ahead, every pass ≥ 4.98; cutoff ≈ 0.48 R
- [H037 — A Stronger Ring Behind](../docs/h037-unequal-rings.html) · 1.3× rear circulation merges sooner at gap 9 (tombstone 111), passes sooner at gap 12
- [H038 — The Flip, to 25 Steps](../docs/h038-flux-every-25.html) · ring-scale flux turns forward between 975 and 1,000; one ring left at 1,025
- [H032](../docs/h032-where-it-went.html) gains a v0+2 flat cut at r = 16: two bumps at step 950
- `analyze.py` now reports sub-cell ring positions; `rings_run.py` takes a rear-ring circulation ratio and `PI_EVERY`

## v0+28 · a thinner core, the cut, the forecast, a stronger ring at eleven (H039–H042)
- [H039 — A Thinner Core](../docs/h039-core-one-and-a-half.html) · core 1.5 passes at every gap 9–12, gap 9 with 0.458 R: the line moves with the core (tombstone 112)
- [H040 — The Cut Matters](../docs/h040-the-cut.html) · the line exists at cuts 0.3 and 0.5 (≈5.1, ≈4.8 cells) and not at 0.7 (tombstone 113)
- [H041 — The Forecast](../docs/h041-forecast.html) · called at a gap of 5: 10 of 15; right far from the line, wrong near it (tombstone 114)
- [H042 — A Stronger Ring at Eleven](../docs/h042-stronger-at-eleven.html) · passes at 4.82: inside the gap, which narrows to 4.60–4.82

## v0+29 · the thinner core's line, a ruler with no setting, the late call, the line pinned (H043–H046)
- [H043 — The Thinner Core's Line](../docs/h043-core-15-line.html) · core 1.5 merges at 6–8, passes from 9; half-peak inverts there, cut-free separates (tombstone 115)
- [H044 — A Ruler With No Setting](../docs/h044-cut-free.html) · swirl² weighting separates the ten, broken by the eleventh; half-peak survives all twelve core-2 events
- [H045 — The Late Call](../docs/h045-late-forecast.html) · called at a gap of 2: never wrong, 10 of 15 called, 4 at the outcome itself (tombstone 116)
- [H046 — The Line, Pinned Tighter](../docs/h046-line-pinned.html) · two more merges inside the gap: line now 4.675–4.822 cells

## v0+30 · not a line but a band (H047–H050)
- [H047 — Looking Four Times as Often](../docs/h047-every-ten-steps.html) · at 10-step sampling 5 of 12 labels change; penetration replaces pass/merge (tombstone 117; H046's line retracted to AMBER)
- [H048 — What a Ring Carries](../docs/h048-circulation-share.html) · circulation share does not decide (tombstone 118)
- [H049 — A Fatter Core](../docs/h049-core-two-and-a-half.html) · core 2.5 switches between gaps 10 and 11: one gap per 0.5 of core
- [H050 — Not a Line: a Band](../docs/h050-the-band.html) · the reckoning of H036–H049

## v0+31 · steps, not a slope (H051–H054)
- [H051 — Steps, Not a Slope](../docs/h051-quarter-gaps.html) · gaps 8.5–11 by quarters: never reaches (≤ 8.75), reaches and stops (9–9.75), barely through (≥ 10) (tombstone 119)
- [H052 — Every Step](../docs/h052-every-step.html) · near-line values move up to 0.47 cells; one label flips back (tombstone 120)
- [H053 — The Cores, by Crossing](../docs/h053-core-switches.html) · order kept (1.5 at 9, 2 at 10, 2.5 above 11); H049/H050 step size retracted (tombstone 121)
- [H054 — The Tracker Refuses](../docs/h054-tracker-refuses.html) · no position after three lost samples; known-bad in lamp brace-c

## v0+32 · fluid or ruler: ruler (H055–H058)
- [H055 — The Same Rings, Bigger](../docs/h055-scaled-up.html) · 1.5× scale, same Reynolds number: every gap crosses deeply; H036–H054's band is a 64³ lattice result (tombstone 122)
- [H056 — Not Pressed Flat](../docs/h056-flat-stretch-shape.html) · rear core stretched along the axis, as at gap 10 (tombstone 123)
- [H057 — Fatter Rings, Further Out](../docs/h057-core-25-further.html) · core 2.5 no crossing through 12.5 (tombstone 124)
- [H058 — The Centres Decide](../docs/h058-centres-decide.html) · pass counter now needs centres to cross; known-bad in lamp brace-c

## v0+33 · Mach or cells; resolved rings; the strict window; the rule (H059–H062)
- [H059 — Mach or Cells](../docs/h059-mach-or-cells.html) · two-thirds speed changes nothing: the 64³ band comes from a two-cell core (tombstone 125)
- [H060 — Resolved Rings](../docs/h060-resolved-switch.html) · 96³: always reaches; switch between unscaled 6.67 and 7.33, AMBER until scaled
- [H061 — Is 96³ Enough?](../docs/h061-128-check.html) · 128³ matches at gap 8.5, not at 10 (tombstone 126)
- [H062 — The Strict Window, and the Rule](../docs/h062-strict-window.html) · penetration stops at the first lost sample; 14 of 39 values change (tombstone 127); the scale-run rule enforced by the headless gate

## v0+34 · the blink (H063–H066)
- [H063 — A Fourth Grid](../docs/h063-grid-160.html) · gap 10 on four grids: +0.68, +4.18, +2.15, +2.76 (tombstone 128)
- [H064 — H052, Rechecked](../docs/h064-every-step-strict.html) · the half-cell scatter is real (tombstone 129)
- [H065 — The First Threshold Under the Rule](../docs/h065-switch-through-rule.html) · 96³'s switch fails at 128³; stays AMBER (tombstone 130)
- [H066 — The Blink](../docs/h066-the-blink.html) · every dropout frame shows two rings: the detector's 4-cell mask hides the second; continuity window replaces the strict one (tombstone 131)

## v0+35 · new eyes (H067–H070)
- [H067 — New Eyes](../docs/h067-basin-detector.html) · watershed detector, no length: two rings in 9 of 9 saved frames (old 4 of 9); lamp brace-c 19 assertions
- [H068 — Re-measured](../docs/h068-re-measured.html) · every run crosses on 64³, 96³, 128³ at gaps 8.5 and 10; 64³ gap 8.5: −4.47 → +1.64
- [H069 — 160³ With New Eyes](../docs/h069-160-new-eyes.html) · gap 10 still not converged (tombstone 133)
- [H070 — What New Eyes Take Back](../docs/h070-windows-retired.html) · windows retired (132); the 64³ line/band/steps were the old detector (134)

## v0+36 · where the grids agree (H071–H074)
- [H071 — A Line, and It Moves](../docs/h071-smaller-gaps.html) · 64³ merges at 6, 7 and crosses at 8; 96³ crosses at all three (tombstone 135)
- [H072 — The 5% Does Not Matter](../docs/h072-basin-share.html) · shares 2/5/10% agree in 166 of 166 samples
- [H073 — Before They Meet](../docs/h073-before-they-meet.html) · 128³ and 160³ agree until the crossing; crossing time converges 370, 364, 362, 360 (tombstone 136)
- [H074 — Which Eyes Saw It](../docs/h074-evidence-manifest.html) · DETECTOR.json and evidence.load refuse old-detector data where new eyes are needed

## v0+68 · parity is the switch; the fork holds still (H148–H149)
- [H148 — Swap the Parity, Swap the Level](../docs/h148-parity-is-the-switch.html) · P1a, P1b LIT; P2 DEAD
- [H149 — The Fork, Nudged](../docs/h149-the-fork-holds-still.html) · P3 LIT

## v0+67 · even and odd; the fork moves (H146–H147)
- [H146 — The Two Levels Follow the Box](../docs/h146-even-and-odd.html) · K1, K2 LIT; N1 DEAD
- [H147 — At the Fork, the Box Moves the Step](../docs/h147-the-fork-moves.html) · F1 DEAD

## v0+66 · two levels; the step at twenty-one (H144–H145)
- [H144 — The Jitter Has Two Levels](../docs/h144-two-levels.html) · J1, J2 DEAD; A1 AMBER
- [H145 — Gap 21 in a Wider Box](../docs/h145-the-step-at-twenty-one.html) · G1 LIT

## v0+65 · the last suspect; the step at nineteen (H142–H143)
- [H142 — The Last Suspect: Resolution Jitter](../docs/h142-the-last-suspect.html) · S1, S2 LIT
- [H143 — Gap 19 in a Wider Box](../docs/h143-the-step-at-nineteen.html) · S3 LIT

## v0+64 · the benchmark held; the step at nine radii (H140–H141)
- [H140 — The Wide Reference, Moved a Quarter Cell](../docs/h140-the-benchmark-held.html) · T1 LIT
- [H141 — The Step at Nine Radii](../docs/h141-the-step-at-nine.html) · T2 LIT

## v0+63 · the tie moved; nine radii (H138–H139)
- [H138 — The Tight Box at 4.8 Cells, Moved a Quarter Cell](../docs/h138-the-tie-moved.html) · U1 LIT
- [H139 — Gap 18 in a Nine-Radius Box](../docs/h139-nine-radii.html) · U2 DEAD

## v0+62 · both feet down; the push at five cells (H136–H137)
- [H136 — The Gap Curve in a Wider Box](../docs/h136-both-feet-down.html) · V1, V1b DEAD; the step holds
- [H137 — The Tight Box at Five Cells](../docs/h137-push-at-five-cells.html) · V2 DEAD

## v0+61 · the box after all (H135)
- [H135 — The Box After All](../docs/h135-the-box-after-all.html) · W1 LIT; retracts H132's reading (tombstone 162)

## v0+60 · not resolution either (H134)
- [H134 — Not Resolution Either](../docs/h134-not-resolution-either.html) · Z1, Z2, Z3 DEAD

## v0+59 · not the box; core 8's dip holds (H132–H133)
- [H132 — Not the Box](../docs/h132-not-the-box.html) · Y1 DEAD
- [H133 — Core 8's Dip Survives a Nudge](../docs/h133-core8-dip-holds.html) · Y2, Y2b LIT

## v0+58 · the fitted ruler holds; the second reading (H130–H131)
- [H130 — The Fitted Ruler Holds on New Runs, and Becomes the Default](../docs/h130-fitted-ruler-holds.html) · X1, X2 LIT
- [H131 — The Second Reading](../docs/h131-second-reading.html) · X3, X5, X6 LIT; X4 DEAD

## v0+57 · the fork was in the ruler (H128–H129)
- [H128 — The Fork Was in the Ruler](../docs/h128-the-ruler-forked.html) · V2, W1, W2 LIT; V1, V3 DEAD
- [H129 — The Step Curve, Re-measured: No Cliff](../docs/h129-step-curve-refitted.html) · unsealed re-measure (AMBER); retracts the H122/H124/H126 readings

## v0+56 · gap 18.5 has two answers (H126–H127)
- [H126 — Gap 18.5 Has Two Answers](../docs/h126-two-branches.html) · U1, U1b DEAD; U2 LIT
- [H127 — The Scaled Ring on a Finer Grid](../docs/h127-scaled-ring-fine.html) · U3 LIT at the edge

## v0+55 · the cliff is between 18 and 18.5; the scaled ring scales (H124–H125)
- [H124 — The Cliff Is Between Gap 18 and 18.5](../docs/h124-cliff-located.html) · T1 DEAD
- [H125 — Scale the Whole Ring, and the Onset Scales With It](../docs/h125-scaled-ring.html) · T3 LIT

## v0+54 · the core step holds to 18, then falls (H122–H123)
- [H122 — The Core Step Holds to 18, Then Falls](../docs/h122-step-cliff.html) · S1, S1b DEAD
- [H123 — Core 8 Turns on a Finer Grid; a Bigger Ring Shrinks More](../docs/h123-core8-fine-and-r24.html) · S2, S2b, S3 LIT

## v0+53 · the core line turns over (H120–H121)
- [H120 — The Core Line Turns Over; the Gap-21 Miss Is Real](../docs/h120-core-line-turns.html) · R2 DEAD, R3 LIT
- [H121 — The Core Step Shrinks Fast, Then Levels](../docs/h121-core-step-by-gap.html) · R1 LIT at the edge

## v0+52 · core and gap do not simply add (H118–H119)
- [H118 — Core 3 Holds on a Finer Grid; the Core Line Bends](../docs/h118-core-line-ends.html) · Q1, Q2 LIT
- [H119 — Core Size and Gap Do Not Simply Add](../docs/h119-core-and-gap-interact.html) · Q3 DEAD, Q4 LIT

## v0+51 · fatter cores stretch sooner (H116–H117)
- [H116 — Fatter Cores Stretch Sooner](../docs/h116-core-size.html) · cores 3 and 6 landed inside bands sealed on the line through 4 and 5
- [H117 — The Onset Clock at Gap 25](../docs/h117-gap-25-clock.html) · sealed 1224.6 ± 4%, measured 1233.4

## v0+50 · the radius rule, tested three ways (H114–H115)
- [H114 — The Radius Rule, Tested Three Ways](../docs/h114-radius-rule-tested.html) · holds across viscosity (LIT), not core size or gap 23 (DEAD ×2)
- [H115 — The Onset Clock at Gap 23](../docs/h115-clock-from-the-curve.html) · sealed 1078 ± 7%, measured 1035.8 (LIT)

## v0+49 · the onset follows the ring, not the clock (H112–H113)
- [H112 — The Onset Follows the Ring, Not the Clock](../docs/h112-onset-follows-the-ring.html) · "half way" DEAD at gap 14 and Re 300; radius at onset LIT in all six runs
- [H113 — Gap 21, Called to 0.06%](../docs/h113-gap-21-called.html) · sealed 1745, measured 1746.0

## v0+48 · one ruler, and the stretch per radius (H110–H111)
- [H110 — One Ruler, and the Stretch per Radius](../docs/h110-one-ruler.html) · ~2 cells of length per cell of radius at gaps 16–19 (LIT); rulers agree (LIT); onset at ~0.52 of the pass
- [H111 — Three Grids, One Pass](../docs/h111-three-grids.html) · 96³ 1131.0 vs sealed 1135.6 ±2% (LIT); steps shrink 4.6 → 1.8

## v0+47 · the stretch begins late (H108–H109)
- [H108 — The Stretch Begins Late](../docs/h108-the-stretch-begins.html) · rear core twice as long as wide at t 575, sealed before 400 (DEAD); grows 1.9 cells per 100
- [H109 — The Locked Measure on a Finer Grid](../docs/h109-blind-finer-grid.html) · 160³ gap 17.5: 1137.4 vs sealed 1135.6 ±1% (LIT)

## v0+46 · the ridge measure, blind (H105–H107)
- [H105 — The Ridge Measure, Blind](../docs/h105-blind-ridge.html) · gap 17.5: 1135.6 vs sealed 1140.7 (LIT)
- [H106 — Gap 18, Re-anchored](../docs/h106-gap-18-anchor.html) · ridge 1217.2 vs detector 1209.4 (LIT)
- [H107 — The Pull Does Not Make the Ridge](../docs/h107-what-makes-the-ridge.html) · integrated pull ≈ 0, ridge shortens (AMBER)

## v0+45 · the rear ring is a ridge (H102–H104)
- [H102 — The Rear Ring Is a Ridge](../docs/h102-the-ridge.html) · middle passes at 1378 (19) and 1555 (20); tombstones 157, 158
- [H103 — 160³ at Gap 19](../docs/h103-160-gap-19.html) · basin detector folds it again (159); ridge middle 1384, 0.4% from 128³
- [H104 — The Front Core Is Not a Tail](../docs/h104-front-core-not-a-tail.html) · peak curvature agrees with the spread

## v0+44 · the edge of the instrument (H099–H101)
- [H099 — Gap 19: The Detector Runs Out](../docs/h099-gap-19-meets.html) · met on the curve's time; crossing unseen (tombstone 155)
- [H100 — Gap 20, Twice as Long](../docs/h100-gap-20-long.html) · detector folds the weak ring; retracts H097's reading (tombstone 156)
- [H101 — The Front Core Is Not Explained](../docs/h101-front-core.html) · three pulls, none along the path

## v0+43 · past the edge of the curve (H096–H098)
- [H096 — The Pull and the Stretch](../docs/h096-pull-and-stretch.html) · pull scaling −2.18 vs measured −2.21; explains 61–92% (AMBER)
- [H097 — Blind, Past the Last Gap](../docs/h097-blind-far-gaps.html) · gap 18 curve −1.0%; gap 20 never crosses (tombstones 153, 154)
- [H098 — Every-Step Baselines](../docs/h098-every-step-baselines.html) · Re 300 shift 7.45 and 7.75 (tombstone 152)

## v0+42 · blind, and right (H093–H095)
- [H093 — How the Rear Core Lengthens](../docs/h093-rear-core-lengthens.html) · from t ≈ 25; ∝ gap^−2.2 at fixed time (AMBER)
- [H094 — Blind: Gaps 13 and 15](../docs/h094-blind-gaps.html) · curve +0.40%, +0.45%; thin model +3.1%, +3.3% (LIT)
- [H095 — The Baseline Was Two Steps Off](../docs/h095-re200-every-step.html) · 274.44 every step; Re 300 shift 7.45 (tombstone 151)

## v0+41 · three sealed tests, three misses (H090–H092)
- [H090 — A Forecast From the First Third](../docs/h090-early-third-forecast.html) · +4.0% (tombstone 150)
- [H091 — Oval, But the Wrong Way Round](../docs/h091-oval-model.html) · strain-shaped cores: wrong orientation (tombstone 148)
- [H092 — Every Step, Same Miss](../docs/h092-re300-every-step.html) · −5.76% (tombstone 149)

## v0+40 · the cores are oval (H086–H089)
- [H086 — Fat Round Cores Are Slower](../docs/h086-thick-cores.html) · thick-core model 23–33% late (tombstone 144)
- [H087 — The Cores Are Oval](../docs/h087-oval-cores.html) · measured radial core size closes the gap to 0.2% (AMBER); stretching DEAD (tombstone 145)
- [H088 — Reynolds Number 300 at Gap 8.5](../docs/h088-reynolds-300-gap-85.html) · −5.65%, just outside 5% (tombstone 146)
- [H089 — No Line Holds; The Front Ring First](../docs/h089-160-line-ring-order.html) · 160³ crosses at 5 (tombstone 147); ring-order gate

## v0+39 · three grids, a line found, Re 300, the lateness hunted (H082–H085)
- [H082 — The Far End on a Third Grid](../docs/h082-160-far-curve.html) · 160³ within 5 steps of 128³ at gaps 14, 16
- [H083 — Where 128³ Merges](../docs/h083-128-merges.html) · merges at 4 and 5; line 5|5.5
- [H084 — Reynolds Number 300, Forecast First](../docs/h084-reynolds-300.html) · −3.5% from the sealed forecast; 6.4 steps sooner (forecast 7.1)
- [H085 — Hunting the Lateness](../docs/h085-lateness.html) · not the radii, not the box copies, not one constant (tombstones 141–143)

## v0+38 · the curve from first principles (H078–H081)
- [H078 — The Line Keeps Moving](../docs/h078-128-line.html) · 128³ crosses at 5.5 and 6; lines 7|8, 5.5|6, below 5.5 (tombstone 139)
- [H079 — The Curve, Extended](../docs/h079-curve-extended.html) · gaps 14, 16: 96³ and 128³ within 2.5 steps; exponent 2.03
- [H080 — From First Principles](../docs/h080-first-principles.html) · filament model predicts 14 and 16 within 4%, before the runs (tombstone 140 for the smoothed version)
- [H081 — Frozen Means Frozen](../docs/h081-frozen-pages.html) · tools/frozen_pages.py in the required gate; docs/APPENDED.txt declares appended blocks

## v0+37 · the crossing curve (H075–H077)
- [H075 — The Crossing Curve](../docs/h075-crossing-curve.html) · 96³–160³ agree on the crossing time at gaps 8.5, 10, 12 within the ruler (272, 367, 526); 64³ late by ~6 (tombstone 137)
- [H076 — The 96³ Line](../docs/h076-96-line.html) · 96³ merges through 5.5, crosses from 6 (tombstone 138)
- [H077 — Crossings to the Step](../docs/h077-every-step-crossing.html) · every-step brackets inside the old ones; interpolation good to 2.5 steps
- H050 and H070 carry an appended v0+1 block: penetration is the aftermath; crossing time converges

## v0+69 · half a pane; where the fork starts (H150–H151)
- [H150 — Half a Pane](../docs/h150-half-a-pane.html) · Q1 LIT; Q2 DEAD
- [H151 — Gap 18.25 in the Wide Box](../docs/h151-where-the-fork-starts.html) · Q3 DEAD

## v0+70 · four corners; four places (H152–H153)
- [H152 — Four Corners](../docs/h152-four-corners.html) · R1, R2, R2' DEAD
- [H153 — Four Places](../docs/h153-four-places.html) · re-reading, no runs

## v0+71 · four rulers; the band (H154–H155)
- [H154 — Four Rulers on One Run](../docs/h154-four-rulers.html) · S1 LIT; S2 DEAD
- [H155 — The Band](../docs/h155-the-band.html) · re-reading, no runs; S3 LIT

## v0+72 · centring; the steps move too (H156–H157)
- [H156 — Centring the Ruler](../docs/h156-centring.html) · T1, T2 DEAD; centred + fractional within 0.013 (not sealed)
- [H157 — The Steps Move Too](../docs/h157-the-steps-too.html) · T3 DEAD

## v0+73 · a ring it had not seen; the step band (H158–H159)
- [H158 — A Ring It Had Not Seen](../docs/h158-a-ring-it-had-not-seen.html) · U1, U2 LIT
- [H159 — The Step Band](../docs/h159-the-step-band.html) · re-reading, no runs

## v0+74 · held still; the default ruler (H160–H161)
- [H160 — Held Still](../docs/h160-held-still.html) · V1 LIT; V2 DEAD
- [H161 — The Default Ruler](../docs/h161-the-default-ruler.html) · a rule, no runs; V3 LIT

## v0+75 · the short hour; parity on the trusted ruler (H162–H163)
- [H162 — The Short Hour](../docs/h162-the-short-hour.html) · W1 LIT; W2 DEAD
- [H163 — Parity on the Trusted Ruler](../docs/h163-parity-on-the-trusted-ruler.html) · W3 LIT

## v0+76 · long enough; the short-run guard (H164–H165)
- [H164 — Long Enough](../docs/h164-long-enough.html) · X1 DEAD; X2 LIT
- [H165 — The Short-Run Guard](../docs/h165-the-short-run-guard.html) · a guard, no runs; X3 LIT
