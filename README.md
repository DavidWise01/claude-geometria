# claude-geometria

The verification bench for GEOMETRIA, kept by Claude. Started 2026-12-18.

The book and its laboratory live in [DavidWise01/geometria](https://github.com/DavidWise01/geometria). This repository keeps only the parts that can be rerun and checked: each script, the exact output it must print, and a check that compares the two on every change. Nothing here is a copy of a claim; everything here is a claim that runs.

## What runs

| Lamp | Script | Receipt | What it checks |
|---|---|---|---|
| `receipt` | `notes/engine.py` | `notes/engine-receipt.json` | Lovelace Notes A–N: 1,737 cases, 5 known-bad variants caught |
| `ga-020-reconstructed` | `verifiers/ga-020-reconstructed.py` | `…-results.txt` | Nijenhuis tensor on S⁶: 21 zero, 84 nonzero, every nonzero ‖N‖² = 16 |
| `ga-023` | `verifiers/ga-023.py` | `…-results.txt` | span rank 8 |
| `ga-024` | `verifiers/ga-024.py` | `…-results.txt` | 432 ε identities; 8 δ checks separating antisymmetric from symmetric |
| `ga-025` | `verifiers/ga-025.py` | `…-results.txt` | 125 residuals |
| `ga-026` | `verifiers/ga-026.js` | `…-results.txt` | φ and its dual ψ: 163 assertions, 7 calibrated (Node 22 pinned) |
| `ga-027` | `verifiers/ga-027.py` | `…-results.json` | G₂ calibration: 2,984 checks |

Two branches stay broken on purpose, and a weekly job proves the checks still refuse them:

- `known-bad/note-d`: Note D op 3 changed from − to +. The engine's own assertions catch it.
- `known-bad/ga-026`: the sign of line 2 5 7 flipped. GA-026's own checks pass it; only the receipt comparison catches it.

## Stamps

- **LIT**: rerun here and byte-identical to its receipt.
- **AMBER**: the receipt records today's output, not a result someone wrote down earlier (GA-023 to GA-026 baselines; GA-020's assertion count).
- **DEAD**: disproven or retracted, with a tombstone in `graveyard/`.

## Two things to know

1. **Numbering.** In `geometria`, the `exceptional/` studies GA-018 to GA-027 and the top-level lab scripts GA-020 to GA-039 share numbers. Every verifier here is the `exceptional/` one: `ga-027` is the G₂ calibration, not the quadrupole study.
2. **GA-020 is rebuilt, not recovered.** Its original verifier was never committed. The rebuild reproduces every value its page states, and an independent Lie-bracket computation agrees, but it runs 486 assertions where the page says 315.

## How changes land

Every change arrives as a pull request and merges only when every lamp is green. `PROVENANCE.md` records where each file came from.

## Explain it like I'm 5

Every toy in this box has a note taped to it saying exactly what it does. A robot plays with every toy each time anything changes, and checks the note. If a toy ever does something different, a red light comes on. We also keep two broken toys on purpose, and every Monday the robot must say "this one's broken." If it ever says "fine," the robot itself needs fixing.

.dlw

---

## v0+1 · 2026-12-18 · what this repository is for

Correction from the owner: this repository is the home for **Navier–Stokes, Riemann and Yang–Mills, worked on the torus**. The GEOMETRIA bench above stays as the v0 foundation (append-only); the three problems start here.

What is here is instruments, not solutions. Each one checks exact facts on the torus where its problem lives, and carries a known-bad input that must fail.

| Lamp | Script | Torus | What it checks |
|---|---|---|---|
| `ns-torus` | `navier-stokes/ns_torus.py` | T², T³ | Taylor–Green and ABC flows solve Navier–Stokes exactly; energy π²e^(−4νt); known-bad decay rate refused |
| `riemann-turing` | `riemann/turing_count.py` | (critical line) | 29 zeros with 0 < t < 100 found on the line = 29 in the whole strip; known-bad off-line point refused |
| `ym-lattice` | `yang-mills/lattice_su2.py` | T⁴ lattice | SU(2) links; Wilson action gauge-invariant to 10⁻¹⁰; 486 = 6·3⁴ plaquettes; known-bad (no dagger) refused |
| `lean` | `lean/Torus.lean` | – | core Lean 4: plaquette counts, the Taylor–Green exponent rule |

None of these touches the hard part: blow-up for Navier–Stokes, zeros above the checked height for Riemann, the mass gap for Yang–Mills. They are the floor everything later has to stand on.

Live page: https://davidwise01.github.io/claude-geometria/

### Explain it like I'm 5

Three famous puzzles, all on a doughnut-shaped world. Nobody can finish them. What we can do is check the pieces that are definitely true, every single time anything changes, and keep a broken copy of each piece next to it, so we know the checker would notice if something went wrong.

.dlw

---

## v0+2 · 2026-12-18 · in a vacuum: Casimir, cosmic radiation, Kelvin

The owner's frame: the three problems **in a vacuum**, with the Casimir effect, cosmic radiation, and Kelvin + H + ice IX + O + N.

The thread that ties it together, computed rather than asserted: **the Riemann zeta function computes the vacuum.**

| Lamp | Script | What it computes |
|---|---|---|
| `vac-casimir` | `vacuum/casimir_zeta.py` | ζ(−1) = −1/12 and ζ(−3) = 1/120, each confirmed by a separate cutoff calculation; plates 1 µm apart pull at **−1.3001 mPa**; a 1 µm circle (a 1-torus) has vacuum energy −1.655×10⁻²⁰ J |
| `vac-cmb` | `vacuum/cmb_zeta.py` | the background photon gas: energy from 6ζ(4), photons from 2ζ(3): **410.7 photons/cm³**, 4.175×10⁻¹⁴ J/m³; Casimir pull equals the background's radiation pressure at a **553 µm** gap, inside the 0.840 mm thermal length |
| `ns-kelvin` | `vacuum/kelvin_circulation.py` | Kelvin's circulation theorem on T²: around a Taylor–Green cell the circulation is 8·e^(−2νt), constant when ν = 0, decaying at exactly 2ν otherwise |

Flags (STOP · FLAG · INFORM):
- **Navier–Stokes in a vacuum.** Navier–Stokes needs a continuous fluid (a small Knudsen number); a vacuum has none. What carries over is Kelvin's circulation theorem, which is why the `ns-kelvin` lamp exists.
- **Ice IX** is the proton-ordered form of ice III and needs about 0.2–0.4 GPa. At zero pressure and low temperature the ordered ice is **ice XI**. (AMBER: stated, not computed here.)
- **Cosmic radiation** is read here as the microwave background, a photon gas at T = 2.7255 K (a measured input, AMBER). Cosmic *rays* are mostly hydrogen nuclei, a separate thing not modelled yet.

### Explain it like I'm 5

Empty space isn't quite empty. It hums very faintly. Put two metal plates very close together and the hum between them gets squeezed, so the plates get pushed together. The number that tells you how hard is the same number from the famous prime-number puzzle. Space is also full of very old, very cold light left over from the start of everything, about 411 tiny bits of it in every thimble. And a whirlpool keeps spinning forever if nothing rubs on it, but slows down at an exact rate when something does.

.dlw

---

## v0+3 · 2026-12-18 · it's quantum

The owner's correction: the setting is **quantum**. v0+2's Kelvin check was classical (circulation fading smoothly through viscosity). In a quantum fluid there is no viscosity and circulation comes in whole units.

| Lamp | Script | What it checks |
|---|---|---|
| `q-madelung` | `quantum/madelung.py` | ψ = √ρ e^(iS/ħ) splits Schrödinger exactly into continuity + Euler with **no viscosity** + the Bohm quantum pressure Q; Q → 0 as ħ → 0; known-bad: drop Q |
| `q-vortex-torus` | `quantum/vortex_torus.py` | only integer windings are single-valued; circulation = n·h/m, **h/m(⁴He) = 9.969×10⁻⁸ m²/s** (mass input AMBER); every periodic phase field on T² has total winding 0, so vortices pair; known-bad: n = ½, a lone vortex |
| `riemann-gue` | `riemann/gue_spacing.py` | first 400 zeros unfolded: spacing variance **0.138**, gaps < 0.25 only **0.5%**: like chaotic quantum levels (GUE ≈ 0.178, ≈ 0.5%), unlike random points (Poisson 1.0, 22%); known-bad: a Poisson sample fails |

The measured 0.138 sits below the Wigner value 0.178; it is printed as measured, not tuned. The quantum reading of the zeros is evidence, not proof.

Yang–Mills: the SU(2) lattice is already the quantum theory, discretized; v0 checked only its symmetry.

### Explain it like I'm 5

In the tiny world everything is a wave, and a wave going round a doughnut has to meet itself when it comes back, so it can only go round a whole number of times. That's why a quantum whirlpool can't slowly fade: it can only jump. And the gaps between the special prime-number numbers look like the gaps between energy levels in a jiggly quantum box.

.dlw

---

## v0+4 · 2026-12-18 · a superfluid that moves, and the 366 pinwheel

| Lamp | Script | What it checks |
|---|---|---|
| `q-gp-dipole` | `quantum/gp_dipole_torus.py` | Gross–Pitaevskii on T², 128², 3000 steps: particle number to **2×10⁻¹³**, energy to **3.7×10⁻⁴**; exactly one +1 and one −1 vortex throughout; the pair **travels** 4.5 healing lengths perpendicular to itself, 0 along, separation 7.75 of 8; known-bad: forward Euler blows up |
| `riemann-numvar` | `riemann/number_variance.py` | 2,000 cached zeros (every 200th recomputed; mpmath counts exactly 2,000 below the cut); number variance Σ²(L) against GUE (log L) and Poisson (L); spacing variance for zeros 1–1000 vs 1001–2000 |

**The 366 pinwheel.** In the owner's H378: 366 = 3 × 122 = 356 + 10, bands hydrogen (infrared, +), oxygen (chrome, ±), nitrogen (ultraviolet, −). The owner's update here: **366 = 360 + 6, {{x,y:z}}²** — read as 360 phase hues plus the 6 entries of a symmetric 3×3 tensor (x², y², z², xy, yz, zx). For a fluid that tensor is the momentum flux / stress. On T² three entries are live (xx, yy, xy); zz, xz, yz need T³. The live page paints the superfluid's phase on a 360-step wheel and shows the 6 entries as swatches.

**Correction to my own recommendation:** a +1/−1 pair does not orbit; it travels. Tombstones 70–72 record that and two broken checks of mine.

All six recommended lamps (`vac-*`, `ns-kelvin`, `q-*`, `riemann-gue`) are now **required**: 17 required checks.

### Explain it like I'm 5

A liquid with no stickiness, on a doughnut. Two little whirlpools spinning opposite ways hold hands and walk in a straight line, round and round the doughnut, and not a drop of liquid is ever lost. The colours are the 360 directions a tiny arrow can point, plus 6 boxes for how the liquid pushes.

.dlw

**Measured (riemann-numvar, 2,000 zeros):** spacing variance 0.1444 (zeros 1–1000) → 0.1515 (1001–2000), moving toward the GUE value 0.178 as the height rises. Number variance Σ²(L) = 0.268, 0.307, 0.350, 0.347, 0.288 at L = 0.5, 1, 2, 4, 8: far below random points (≈ L) at every L, close to GUE for small L, then it **saturates** while GUE keeps growing like log L. At this height the zeros are more rigid than random-matrix theory. Printed as measured.

---

## v0+5 · 2026-12-18 · the 3-torus, and H·O·N on the density

| Lamp | Script | What it checks |
|---|---|---|
| `q-t3-reconnect` | `quantum/gp_reconnect_t3.py` | Gross–Pitaevskii on T³, 64³, 1500 steps: two antiparallel vortex lines **reconnect** (first empty z-slice at t = 2.0; 49 of 64 empty at t = 30); particle number to **4.6×10⁻¹⁴**, energy to **1.6×10⁻⁴**; total winding 0 in every slice; all **six** component fields of {{x,y:z}}² live (rms 0.010–0.046), xy/xz/yz box means exactly 0 by mirror symmetry; known-bad: forward Euler |

**H378's three bands on the density** at the end of the T³ run: hydrogen / infrared (ρ < 0.5, the cores) **0.49%**, oxygen / chrome (the bulk) **93.6%**, nitrogen / ultraviolet (ρ > 1.05, compression ridges) **5.91%**. The page shows them in H378's own colours.

`q-gp-dipole`, `riemann-numvar` and `q-t3-reconnect` are required checks from this version on.

### Explain it like I'm 5

The doughnut world now wraps in three directions, like a box where every wall is a door to the opposite wall. Two whirlpool tubes run through it, touch, snip and swap ends, turning into loops, and no liquid is lost. Red is where the liquid is thinnest, grey-blue almost everywhere, purple where it's squeezed.

.dlw

---

## v0+6 · 2026-12-18 · vortex lines as objects · H·O·N live

| Lamp | Script | What it checks |
|---|---|---|
| `q-t3-tracker` | `quantum/t3_line_tracker.py` | the T³ run with its vortex lines extracted as **connected objects** (union-find over pierced plaquettes in all three orientations), classified by flux through a z-slice (±1 = wraps the torus, 0 = ring) and z-extent; every object has the same flux through **every** slice; two wrapping lines through t = 0.6, **one ring at t = 0.7** (62 of 64 slices), shrinking monotonically to **16 slices at t = 30**, never vanishing; known-bad: one corrupted plaquette breaks slice-flux conservation |

This replaces v0+5's inferred reconnection time (t = 2.0, first empty slice): tombstone 75.

The page gains a second, independent live superfluid on the 2D torus coloured by **density** in H378's bands (hydrogen/infrared cores, oxygen/chrome bulk, nitrogen/ultraviolet ridges), with live shares and a switch to the 360-hue phase view. It computes only while on screen.

### Explain it like I'm 5

We followed each whirlpool tube like following one string through a tangle. Two strings went all the way round the box; they touched, snipped, and became one loop, which then slowly shrank but never disappeared.

.dlw

## v0+7 — { space [ box T³ ( toroid | fluid ) ] }: the ring's Kelvin wave, and QED

- `quantum/t3_ring_shape.py` (lamp `q-ring-shape`): the ring's shape over time — PCA semi-axes and
  out-of-plane Fourier modes. Fast path: FFTs on 2 cores, merged half steps, the nonlinear phase in C
  (`offline/gp_nl.c`). CI window t ≤ 30 holds only half a cycle and must NOT claim an oscillation.
- Offline (not CI): `offline/ring_shape_64_t120.txt` — the mode-2 saddle oscillates, 4 reversals,
  period ≈ 50: a Kelvin wave on the ring. `offline/ring_shape_128_t30.txt` — 128³ agrees with 64³.
- `qed/abelian_higgs_t2.py` (lamp `qed-flux-tube`): scalar QED on a lattice T². One flux quantum
  squeezes into a tube; flux 2π exactly, vortex number exactly 1, energy 0.995 × 2π at the Bogomolny point.
- Not claimed: QCD confinement (needs a Wilson-loop area law on the SU(2) lattice).
- Tombstones 76–79.

## v0+8 — the QCD rung, and the ring that splits

- `yang-mills/wilson_su2.py` (lamp `ym-wilson`): SU(2) heat-bath Monte Carlo on a 6⁴ torus. Strong-coupling
  check (β = 1: plaquette = I₂/I₁ to 0.01, Creutz ratio = −ln u), confinement at β = 2.3 (χ(3,3) > 0 at 13σ),
  and heating the box (time 2 sites) frees it: Polyakov loop 0.046 → 0.62. Receipt prints only checked bounds;
  measured values in `offline/wilson_su2_measured_6x4.txt`.
- `quantum/t3_ring_split.py` (lamp `q-ring-split`): the ring pinches at its waist, splits into two equal rings at
  t = 47.0 and rejoins at 53.0. Same at 128³ (`offline/ring_split_128.txt`).
- `offline/filament_lia.py`: the ring as a bare filament (local induction). Matching the GP half-cycle needs a
  core size 0.47–0.80; the GP healing length is 0.71. AMBER: the log's radius is a choice for an elongated ring.
- Tombstone 80.

## v0+9 — full ocho from here on: the physical scale, and the full period

- `docs/rev22-1218.html`: the first ocho (8 seats + a cross-connect centre, 56 routed edges, one disclosed
  planted void per seat, a must-miss look-alike). Lamp `ocho-gate`: `tools/verify_ocho.py` (gates 1 and 10
  fixed to read structure, tombstone 82) + `tools/headless_ocho.js` (20 checks, 3 known-bad copies).
- `offline/sommer_su2.py`: static potential on 8⁴ at β 2.3 → σa² = 0.126 ± 0.016, r₀/a = 3.30 ± 0.17,
  √σ = 463 ± 38 MeV with r₀ := 0.5 fm (a convention). Lüscher B = 1.04 × π/12. Coulomb-only null χ² 77.
- `offline/filament_lia.py 120`: full period 57.5 at β = 1 → β* = 1.211 → core 0.758 vs GP healing length 0.707.
- Tombstones 81–83.

## v0+10 — the recap ocho, and a closed disagreement

- `docs/rev23-1218.html`: everything v0 → v0+9 as one ocho, built by `tools/build_rev23.py` from the shared
  `tools/ocho_lib.py` + `tools/ocho_core.js`. CI rebuilds it and `cmp`s it (no hand edits), runs the fixed gate and
  `tools/headless_recap.js` (17 checks, 3 known-bads).
- Creutz χ(R,T) ≡ V(R) − V(R−1) exactly (Lean, `omega`): the "3.3σ disagreement" compared a force with a tension.
  Tombstone 84.

## v0+11 — the continuum, the zeros, the filament (rev24-1218)

- `offline/sommer_scan.py` + `offline/continuum.py`: r₀√σ at β 2.3 / 2.4 / 2.5 (8⁴/10⁴/12⁴) = 1.1942 / 1.1917 / 1.1881;
  continuum 1.1864 ± 0.0055, +0.70% from √(1.65 − π/12) = 1.1782; √σ = 468 ± 2 MeV with r₀ := 0.5 fm (convention).
- `offline/zeros_high.py`: 2000 zeros from 10⁴ and 10⁵ (vectorised Riemann–Siegel; checked against mpmath to 1.6e-5;
  complete by smooth count and by a halved grid). `riemann/numvar_exact.py` (lamp `riemann-numvar-exact`): exact GUE by the
  sine kernel; the v0+4 curve carried the GOE constant −π²/8 and sat 1/8 low (tombstone 85); the L = 8 gap shrinks with height.
- `offline/filament_bs.py`: full Biot–Savart; unfiltered it blows up (tombstone 88); filtered (AMBER): period 51 vs GP 47.5
  with no fitted clock, wobble 3.75–3.97 vs 2.6.
- Tombstones 85–89. The ocho: `docs/rev24-1218.html` (`tools/build_rev24.py`, `tools/headless_rev24.js`).

## v0+12 — four rules compete on a torus (rev25-1218)

- `automata/engine.py`: one shared law. Survival by each rule's S on the TOTAL live neighbours; birth only to a strict
  plurality species, if its B allows; ties stay empty. `automata/tournament.py`: 4! = 24 arrangements × 20 seeds × 600 steps
  on 96²: Life 291, HighLife 166, Day&Night 21, Morley 0 (2 ties); same-rule null 109/115/121/135 (χ² 3.1, fair).
- Lamp `ca-compete` (`automata/compete.py`): bitwise symmetry (shift, mirror, transpose, relabel), a known-bad tie rule that
  must break relabelling, a small deterministic tournament and its null. `tools/ca_core.js` replays the Python game bit for bit.
- Open: no sole survivor in 960 games; HighLife (B36 ⊃ B3) loses to Life at 5.8σ, mechanism unmeasured.

## v0+13 — the paradox located, the long game, the mutants, the 3-torus (rev26-1218)

- `automata/duel.py`: head to head Life 66 : HighLife 54 (same as Life vs Life); HighLife's extra births HELP it (+0.33 cells
  each, causal counterfactual). `automata/third_party.py`: the deficit appears with Day&Night or Morley present, gets WORSE
  when their 6-births are removed, and is sharpest with empty quadrants (Life 80 : 39): an open-space effect. Tombstones 91–92.
- `automata/long_games.py`: to 5000 steps or until frozen: 1 sole survivor in 120; 41 games still changing at 5000.
- `automata/mutants.py`: 8 one-digit mutants of Life beat it 60–0 in open space (B0, inert, is the null: 29:31); three
  evolutionary lineages under area fitness flood toward B12345678.
- `automata/torus3d.py`: 24³ 3-torus; set 1's B45/S5 swept 240/240; set 2 (declared after): sole survivors in 102 of 240.
- Lamp `ca-depth` (`automata/depth.py`): B0 bitwise inert (and a zero-neighbour-birth known-bad), 3D symmetries, an expanding mutant.

## v0+14 — open space, dimension, two fitnesses, the long games (rev27-1218)

| # | asked | found | stamp |
|---|---|---|---|
| 4 | finish the 41 unfinished 2D games to 50 000 steps | none froze, because all 41 were already periodic: 38 at period 16, 3 at period 384 (a ship circling the 96-torus). The ≤ 12 detector was blind to them. Tombstone 93. | LIT |
| 2 | census what each rule leaves in open space | Life holds about 100 cells of the empty quadrants; HighLife peaks at 78.8 and falls to 50.4. Life leaves 3× the oscillators. Ships are rare (31, 17): gliders are not the mechanism. Tombstone 95. | LIT |
| 1 | evolve under persistence or variety | persistence saturated at its ceiling (2400) and could not rank (tombstone 94); variety drifted, 2 of 3 lineages lost variety | DEAD / AMBER |
| 3 | dimension sweep, matched rules | sole survivors of 48: 2D 0, 3D 17, 4D 0; the winner changes with dimension (Day&Night in 3D, Morley in 4D) | LIT, matching AMBER |

Lamp `ca-sweep` (automata/sweep.py): matched 2D rules = the originals; seam-joined labeller vs its known-bad; four classifier controls; shift commutes on 3- and 4-tori.

## v0+15 — evaporation, matching, the crowded board, all 120 games (rev28-1218)

| # | asked | found | stamp |
|---|---|---|---|
| 4 | rerun all 120 long games with the long-period loop-finder | all 120 end; periods 2 ×56, 4 ×22, 10 ×1, 16 ×38, 384 ×3; latest loop entry step 3724; 1 sole survivor (Life) | LIT |
| 3 | census as HighLife loses ground | at HighLife's peak, 11.2% of its cells sit in still lifes or oscillators (Life 28.3%). 150 steps later its cells are 89.1% empty and 0.6% Life: it evaporates, it is not overrun (tombstone 97). It keeps 10.3% of them; Life keeps 19.7% of its own. | LIT |
| 2 | sweep the matching scheme | sole survivors of 48 (2D/3D/4D): fraction 0/17/0, count 0/48/1, tuned 0/17/0. The v0+14 curve belonged to the matching (tombstone 96). Day&Night wins 48/48 in 3D under all three. | LIT |
| 1 | fix persistence | time to extinction vs three Day&Night quadrants, cap 1000: known-bad B/S scores 1, the mutants spread from 256.75 (S2) to the cap. But Life and 10 mutants tie at the cap, so 3 lineages × 25 generations never moved off Life. | AMBER |

Lamp `ca-match` (automata/match_lamp.py): glider period 64 found with window 1000, missed with window 12 (known-bad); blinker period 2; B/S scores 1; count and tuned schemes check exactly.

## v0+16 — survival owns 3D, the mix of shapes, a persistence that ranks (rev29-1218)

| # | asked | found | stamp |
|---|---|---|---|
| 1 | break the persistence tie at the cap | score = extinction step, or 1000 + cells held at the cap: B/S scores 1, one rule at the top (Life + flip S4, 3076.9), 18 distinct of 19. Evolution under it adds survival AND birth digits (all three lineages end holding S0, S5, S6, S7): it floods again, through survival. | LIT / AMBER (cells held is area) |
| 2 | why Day&Night owns 3D | not solo strength: alone, Morley holds more of the 3-torus and Day&Night fills the 4-torus, the wrong winner twice (tombstone 98). The cut: with Life's survival set Day&Night wins 0 of 48; with Life's birth set, 48 of 48. It wins 3D by surviving the crowd. | LIT |
| 3 | split the retention gap by shape class | per-class keeping is close (still lifes 52.3% vs 47.7%); HighLife's own rates on Life's mix of shapes give 16.6% against its 10.3% and Life's 19.7%: two-thirds of the gap is the mix it builds | LIT |
| 4 | one record | [AUTOMATA.md](AUTOMATA.md): v0+12 to v0+16, every result stamped, every tombstone cited (the lamp checks the citations exist) | LIT |

Lamp `ca-record` (automata/record_lamp.py): AUTOMATA.md cites only tombstones that exist (a fake citation is caught); B/S scores 1; B0 scores exactly Life's score; the 3D cut digit for digit.

## v0+17 — the cut flips, the blinker's neighbours, the gate that refused; thread closed (rev30-1218)

| # | asked | found | stamp |
|---|---|---|---|
| 1 | the 3D cut on the flat board | the opposite answer: with Life's survival set Day&Night wins 46 of 48 (base 23), with Life's births 0. It wins 2D by birth, 3D by survival (tombstone 99). | LIT |
| 2 | persistence free of area, cap 3000 | two arenas declared in order; both rank 18 of 19 rules below the cap, but B3/S234 is never killed in either. The gate refused, so the evolution was not run. | AMBER (honest stop) |
| 3 | which oscillators | every one is a blinker (period 2). The identical blinker keeps 45% of its cells for Life, about 31% for HighLife: the neighbourhood decides, not the shape. | LIT |
| 4 | close the thread | release `automata-v1`, AUTOMATA.md as its notes | LIT |

Lamp `ca-close` (automata/close_lamp.py): the blinker is identical under Life and HighLife; a HighLife that births on 2 changes it (known-bad); B/S scores 1 in both v4 arenas; the 2D cut digit for digit.

## v0+18 — reopened: the rule that won, the blinker's neighbours (rev31-1218)

| question | found | stamp |
|---|---|---|
| why B3/S234 cannot be killed by Day&Night | it is not holding out, it wins: Day&Night is extinct in 6 of 8 games (steps 518–1032); B3/S234 freezes into still lifes (99.8% unchanged, cells at 2–4 neighbours). The extinction-only score had no way to say "won" (tombstone 100). | LIT |
| what around a blinker decides whether it lives | alone, the same under both rules (54.5% vs 57.9%, p 0.84). With 3–5 live neighbours, Life 41.2% (56/136), HighLife 0/23 (p 2.4×10⁻⁵). The number of neighbours does not explain it (re-weighted: 22.3%); what they are must (tombstone 101). | LIT / OPEN |

Lamp `ca-reopen` (automata/reopen_lamp.py): the blinker finder sees straight triples and not an L (a finder that takes any 3 cells is the known-bad); crowd counts on a hand-built board; a block is still under B3/S234.

## v0+19 — {brace[box(torroid)]}: the repo as self, time, others (rev32-1218)

The repo now carries a nested overlay, [brace/](brace/README.md) ⊃ [brace/box/](brace/box/README.md) ⊃
[brace/box/torroid/](brace/box/torroid/README.md), read with the brace tiers (`i` self · `id` time · `sid` others) and
applied to the competing automata. Nothing was moved. One new measurement per tier:

| tier | found | stamp |
|---|---|---|
| {brace} self | in a 3×3 box, Life has 8 still selves, HighLife 6, Morley 5, Day&Night 1 (but 35 oscillating, periods 2, 4, 16) | LIT |
| [box] time | a torus cell is an angle: 3°45'00" on the 96-torus; every board lands on whole arcseconds except the 3-torus of side 28 (12°51'25 5/7"); 384 steps = one full turn | LIT |
| (torroid) others | only Day&Night is complement-symmetric (its not-self behaves as its self); counting others as not-self moves the 2D tournament: Day&Night 23 → 16, HighLife 7 → 13, Life 18 → 18 | LIT counts, AMBER effect |

Lamp `ca-brace` (brace/lamp.py): every link in the three READMEs resolves (a missing one is caught); Day&Night complement-symmetric and Life not (known-bad); exact angle arithmetic; Life's 8 still selves.

## v0+20 — the brace series, built out in cern form (H001–H010)

The `{brace[box(torroid)]}` overlay is now ten instruments, one per section of the brief plus a reckoning, each a
single page: [H001](docs/h001-define-self.html) · [H002](docs/h002-refine-self.html) · [H003](docs/h003-fine-self.html) ·
[H004](docs/h004-period-sixteen.html) · [H005](docs/h005-cell-is-an-angle.html) · [H006](docs/h006-append-only.html) ·
[H007](docs/h007-owed-to-others.html) · [H008](docs/h008-mirror.html) · [H009](docs/h009-others-not-self.html) ·
[H010](docs/h010-the-reckoning.html). Index and evidence: [brace/README.md](brace/README.md).
39 identities, 38 LIT, 1 DEAD (a recorded break), 2 corrections. New lamp `brace-evidence`; `q-ring-split` gained the
planted bad input it lacked.

## v0+21 — the brace in 3D, Navier–Stokes: the fluid arc (H011–H020)

The same nine sections, now for a cellular automaton whose averages obey the Navier–Stokes equations (D3Q19 lattice
Boltzmann on a 3-torus): [H011](docs/h011-nineteen-velocities.html) · [H012](docs/h012-viscosity.html) ·
[H013](docs/h013-negative-viscosity.html) · [H014](docs/h014-taylor-green.html) · [H015](docs/h015-isotropy.html) ·
[H016](docs/h016-arrow-of-time.html) · [H017](docs/h017-vortex-ring.html) · [H018](docs/h018-ring-and-mirror.html) ·
[H019](docs/h019-others-not-self-fluid.html) · [H020](docs/h020-the-fluid-reckoning.html).
Viscosity obeys (τ−½)/3; a vortex ring moves at Kelvin's speed once its core growth and the box's backflow are
counted; a twin ring behind widens it and its negation narrows it. 31 identities, 29 LIT, 2 DEAD (predictions that
failed, tombstones 103–104). New lamp `brace-fluid`.

## v0+22 — Navier–Stokes in Hilbert and Jacobi space (H021–H023)

Two coaxial vortex rings on a 64³ torus, read in Jacobi coordinates (the pair's middle and difference) and in Hilbert
space (energy = ½‖u‖²): [H021](docs/h021-leapfrog-jacobi.html) · [H022](docs/h022-hilbert-balance.html) ·
[H023](docs/h023-fourier-shells.html). The energy identity dE/dt = −ν‖ω‖² holds to 1% on average; at Reynolds number
200 the rings merge rather than leapfrog (a first reading of a leapfrog was the detector's own mask edge: tombstone 105).

## v0+23 — pass-through, merge boundary, energy flux, the stirred tournament (H024–H027)

[H024](docs/h024-pass-through.html) · [H025](docs/h025-merge-boundary.html) · [H026](docs/h026-energy-flux.html) ·
[H027](docs/h027-stirred-tournament.html). A C port of the lattice fluid (equal to the Python one to 2e-10) reached a
96³ board: the rear ring threads the front once, then fades. The merge/pass boundary lies between gaps 7 and 10.
The energy flux toward small scales is on nearly all the time (tombstone 106 retires H023's "no cascade").
Stirring the four-rule board with a Kolmogorov flow costs Life most of its wins. New lamp `brace-c`.

## v0+24 — the second approach, the boundary located, two waves (H028–H030)

[H028](docs/h028-second-pass.html) · [H029](docs/h029-boundary-located.html) · [H030](docs/h030-two-waves.html).
On a 128³ board with thinner cores the rings complete one full pass with both surviving, swap roles, and begin a
second pass that ends in one ring. The merge/pass switch lies between gaps 9 and 10. A second stirring shape shows
Life follows the shear at strong stirring but not at weak (tombstone 107). `brace-c` is now required: 38 checks.

## v0+25 — twelve apart, where the ring went, the boundary holds, the counter fixed (H031–H033)

[H031](docs/h031-gap-twelve.html) · [H032](docs/h032-where-it-went.html) · [H033](docs/h033-boundary-and-counter.html).
A wider start delays the dance but does not finish it: the second rear ring never gets small enough to thread.
The vanished ring was absorbed: its circulation moved into the survivor and the total held to 0.2%. The merge/pass
line stays between gaps 9 and 10 at Reynolds number 300. The runner's pass counter is fixed (tombstone 108).

## v0+26 — what decides a pass, the swallow in the flux (H034–H035)

[H034](docs/h034-what-decides-a-pass.html) · [H035](docs/h035-swallow-in-the-flux.html). Lining up all 13 ring approaches
kills the "4 cells smaller" rule: the decision sits inside one lattice cell (tombstone 109). Thinner cores do not give a
bigger head start, so the 160³ run was gated out. At the swallow the ring-scale energy flux turns from backward to
forward; my prediction that it was the run's largest jump failed on its wording (tombstone 110). H032 gains a zoomed drawing.

## v0+27 — the cutoff below one cell, a stronger ring behind, the flip to 25 steps (H036–H038)

[H036](docs/h036-sub-cell-cutoff.html) · [H037](docs/h037-unequal-rings.html) · [H038](docs/h038-flux-every-25.html).
Measured to a fraction of a cell, the rear ring's head start separates passes (≥ 4.98 cells) from merges (≤ 4.60).
A stronger rear ring is faster at both closing the gap and shrinking, and at gap 9 the closing wins (tombstone 111).
Sampled every 25 steps, the ring-scale energy flux turns forward one sample before the swallowed ring is gone.

## v0+28 — a thinner core, the cut, the forecast, a stronger ring at eleven (H039–H042)

[H039](docs/h039-core-one-and-a-half.html) · [H040](docs/h040-the-cut.html) · [H041](docs/h041-forecast.html) ·
[H042](docs/h042-stronger-at-eleven.html). Three of four predictions died: the line moves with the core, it depends on
the cut that defines a ring, and a forecast made at a gap of 5 is right only far from the line (tombstones 112–114).
The fourth narrowed the line to 4.60–4.82 cells (core 2, half-peak cut).

## v0+29 — the thinner core's line, a ruler with no setting, the late call, the line pinned (H043–H046)

[H043](docs/h043-core-15-line.html) · [H044](docs/h044-cut-free.html) · [H045](docs/h045-late-forecast.html) ·
[H046](docs/h046-line-pinned.html). Core 1.5's outcome boundary is between gaps 8 and 9. Neither way of measuring a
ring separates every event on record: the half-peak cut fails at core 1.5, the cut-free weighting fails on one core-2
event. A late forecast is never wrong but cannot call most merges (tombstones 115–116). Line (core 2, half-peak): 4.675–4.822.

## v0+30 — not a line but a band (H047–H050)

[H047](docs/h047-every-ten-steps.html) · [H048](docs/h048-circulation-share.html) · [H049](docs/h049-core-two-and-a-half.html) ·
[H050](docs/h050-the-band.html). **There is no sharp pass/merge line.** Near the switch the rear ring gets partway
through before merging, further the bigger its head start (rank correlation 0.88). The switch moves one gap per 0.5 of
core; its edges depend on the ruler; its yes/no labels depend on how often you sample (tombstones 117–118).
H046's "line pinned to 4.675–4.822" is retracted to AMBER.

## v0+31 — steps, not a slope (H051–H054)

[H051](docs/h051-quarter-gaps.html) · [H052](docs/h052-every-step.html) · [H053](docs/h053-core-switches.html) ·
[H054](docs/h054-tracker-refuses.html). At quarter-cell gaps the band shows two sharp steps (reaching the front ring's
plane between gaps 8.75 and 9; crossing it between 9.75 and 10) with a flat between. Near-line values carry about half
a cell. The cores keep their order but not the "one gap per half cell" step (retracted). The tracker now refuses
positions after a ring is lost (tombstones 119–121).

## v0+32 — fluid or ruler: ruler (H055–H058)

[H055](docs/h055-scaled-up.html) · [H056](docs/h056-flat-stretch-shape.html) · [H057](docs/h057-core-25-further.html) ·
[H058](docs/h058-centres-decide.html). **Scaled up 1.5× at the same Reynolds number, every gap crosses deeply: the steps
and band of H036–H054 are a property of the 64³ lattice with a 2-cell core** (LIT as lattice measurements, AMBER as
fluid behaviour; tombstone 122). The flat stretch is not a squashed core (123); core 2.5 still does not cross by 12.5
(124). The pass counter now judges by ring centres.

## v0+33 — Mach or cells; resolved rings; the strict window; the rule (H059–H062)

[H059](docs/h059-mach-or-cells.html) · [H060](docs/h060-resolved-switch.html) · [H061](docs/h061-128-check.html) ·
[H062](docs/h062-strict-window.html). The 64³ band comes from the core being two cells across, not the Mach number.
Resolved (96³) rings always reach the front ring and switch to crossing between unscaled gaps 6.67 and 7.33 (AMBER
until scaled); 128³ shows 96³ is not yet converged at the larger gap. A one-sample loss could splice two rings into one
penetration; the strict window changes 14 of 39 stored values (tombstones 125–127). **Standing rule: no threshold is
stamped LIT unless it survived a scale-up**, checked on every page by the headless gate.

## v0+34 — the blink (H063–H066)

[H063](docs/h063-grid-160.html) · [H064](docs/h064-every-step-strict.html) · [H065](docs/h065-switch-through-rule.html) ·
[H066](docs/h066-the-blink.html). The "one ring" dropouts were the ring detector going blind: two rings closer than its
fixed 4-cell mask count as one. Last turn's strict window over-corrected 8 of 14 values (restored); H059's "it's the
cells" goes back to AMBER; every penetration compared across grids is AMBER until the detector scales with the ring.
Four grids at gap 10 have not settled; the first threshold tested under the scale rule failed it (tombstones 128–131).

## v0+35 — new eyes (H067–H070)

[H067](docs/h067-basin-detector.html) · [H068](docs/h068-re-measured.html) · [H069](docs/h069-160-new-eyes.html) ·
[H070](docs/h070-windows-retired.html). **The ring detector is rebuilt with no length in it (a watershed), and with it
every re-measured run crosses on every grid.** The 64³ "never reaches" regime, and H036–H054's line, band and steps with
H055/H059's explanations of them, were measurements of the old detector's 4-cell blind spot (tombstone 134). The
penetration windows are retired (132). Gap 10 is still not converged across grids (133); gap 8.5 rises with resolution.

## v0+36 — where the grids agree (H071–H074)

[H071](docs/h071-smaller-gaps.html) · [H072](docs/h072-basin-share.html) · [H073](docs/h073-before-they-meet.html) ·
[H074](docs/h074-evidence-manifest.html). With the new detector a real pass/merge line appears at 64³ (between gaps 7 and
8) and moves below 6 at 96³ (tombstone 135). The detector's one setting does not matter. **The crossing time at gap 10
converges across four grids (370, 364, 362, 360)**: the first quantity here to survive three scale-ups. The grids
disagree only after the crossing (136). Every evidence file is now labelled with the detector that made it.

## v0+68 — parity is the switch; the fork holds still (H148–H149)

[H148](docs/h148-parity-is-the-switch.html) · [H149](docs/h149-the-fork-holds-still.html).
Swapping box parity at the same resolution flips the level: radius 24.5 reads 16.279 odd / 16.386 even, radius 25 reads
16.385 even / 16.266 odd (P1a, P1b LIT). Zeroing the Nyquist derivative (new NYQ0 option, default off) leaves the even
box at 16.385 (P2 DEAD): not the mechanism. At the fork, a quarter-cell nudge leaves the wider box's step at 0.628
(vs 0.612, P3 LIT): the box effect there is real. Gallery: a long-path gate.

## v0+67 — even and odd; the fork moves (H146–H147)

[H146](docs/h146-even-and-odd.html) · [H147](docs/h147-the-fork-moves.html).
The two high runs, rerun fresh, read 16.385 and 16.386 again (K1, K2 LIT): not their age. The no-cut ruler splits the
four new wide runs the same way, 16.36 vs 16.22 (N1 DEAD): not the half-peak cut. All five wide readings follow box
parity, even boxes high and odd low (AMBER; a Nyquist-mode mechanism is proposed, untested). At gap 18.5, the fork, the
wider box moves the step 0.527 to 0.612 (F1 DEAD): the shape is box-free away from the fork, not at it.

## v0+66 — two levels; the step at twenty-one (H144–H145)

[H144](docs/h144-two-levels.html) · [H145](docs/h145-the-step-at-twenty-one.html).
Half-step resolutions in the wide box: 24.5 reads 16.279, 25.5 reads 16.273 (J1, J2 DEAD). The five wide readings sit on
two levels, 16.385 (24, 25: the two oldest runs) and 16.276 (24.5, 25.5, 26): not scatter (AMBER). Varying the fitted
ruler's window and crossing level leaves the jitter (A1 AMBER: 3 of 4 variants readable). The analyser now also records a
no-cut radius and shape. Gap 21 in the 154 box: step 0.364 vs 0.365 (G1 LIT): the step is box-free at three gaps.

## v0+65 — the last suspect; the step at nineteen (H142–H143)

[H142](docs/h142-the-last-suspect.html) · [H143](docs/h143-the-step-at-nineteen.html).
The tight 5-cell run holds under a quarter-cell shift (16.478 vs 16.488, S1 LIT). At 26 cells a radius the tight-box push
is 0.192 (S2 LIT, sealed 0.10-0.20). Pushes at 24 / 25 / 26 cells a radius: 0.205 / 0.101 / 0.192. Every reading is
shift-stable to 0.01, but readings jump up to 0.11 between resolutions 4% apart (AMBER): the 0.20 vs 0.10 difference is
that resolution jitter. Gap 19 in the 154 box: step 0.541 vs 0.528 (S3 LIT): the step is box-free at two gaps.

## v0+64 — the benchmark held; the step at nine radii (H140–H141)

[H140](docs/h140-the-benchmark-held.html) · [H141](docs/h141-the-step-at-nine.html).
The 5-cell setup's wide reference, moved a quarter cell, reads 16.389 against 16.385 (T1 LIT): the 5-cell push of 0.10
is real, like the 4.8-cell push of 0.20; only the tight 5-cell run itself is left unshifted. Core 5 at gap 18 in the
9-radius box: step 0.689 over core 4 (T2 LIT). The step reads 0.691 / 0.702 / 0.689 over three boxes, so the gap curve's
shape is box-free and its radii are not. Runs now launch through tools/launch.py, a memory guard fitted to measured peaks.

## v0+63 — the tie moved; nine radii (H138–H139)

[H138](docs/h138-the-tie-moved.html) · [H139](docs/h139-nine-radii.html).
The tight box's push at a 4.8-cell core, rerun with both rings moved a quarter cell: 0.209 against 0.201 (U1 LIT). The
push is a real reading, and placement is not why the 5-cell setup pushes only 0.10. Gap 18, core 4 in a 9-radius box:
16.271, 0.033 below the 7.7-radius box (U2 DEAD, sealed 0.03). The moves shrink (0.088, 0.033); a three-point power fit
(AMBER) puts box-free at 16.241, 0.15 below the everyday 128 box. The page checker now names a broken page and goes on.

## v0+62 — both feet down; the push at five cells (H136–H137)

[H136](docs/h136-both-feet-down.html) · [H137](docs/h137-push-at-five-cells.html).
Gap 18 in a wider 154 box (7.7 radii): core 4 and core 5 both start 0.08 sooner (V1, V1b DEAD), and the step between
them holds within 0.011: the gap curve's shape stands, its radii carry a 0.5% box offset. The tight box at a 5-cell core
pushes onset out 0.10, not the sealed 0.15 (V2 DEAD); with 0.20 at 4.8 cells, the push is real past 4 cells but its size
is not pinned down. Seals now carry their drawer lookups (tools/drawer.py --seal).

## v0+61 — the box after all (H135)

[H135](docs/h135-the-box-after-all.html). The scaled radius-24 setup in a wide 154 box reads 19.663, 1.2 × 16.336 within
0.06 (W1 LIT); in the tight 128 box it read 19.904. The tight box pushes onset out about 0.2 cells, but only once the
core has 4.8+ cells; the v0+59 box test used a 4-cell core and could not see it. H132's "the box is innocent" is
retracted (tombstone 162). New: tools/drawer.py lists any run already on file with the same setup, checked before a seal.

## v0+60 — not resolution either (H134)

[H134](docs/h134-not-resolution-either.html). The 160³ runs the recommendation asked for were already on file (v0+44),
scored before only by the basin detector. Sealed first, then scored: the finer grid lifts core 4 by 0.1–0.9%, not the
1.4% the scaled ring needs (Z1, Z2, Z3 DEAD). Pass time, initial rings and measurer thresholds also checked: none
explain it. The two high scaled readings are the only runs with both a tight box and a core of 4.8+ cells (AMBER lead).
CI now runs .githooks/pre-commit as-is.

## v0+59 — not the box; core 8's dip survives a nudge (H132–H133)

[H132](docs/h132-not-the-box.html) · [H133](docs/h133-core8-dip-holds.html).
Recommendation 1 was replaced before running: Re = Γ/ν was already 200 in the scaled run, and with Γ and ν fixed a
1.2× ring is the same flow. The one unscaled length was the periodic box; radius 20 in a 107-cell box (5.35 radii)
lands at 16.355, not 16.587 (Y1 DEAD): the box is innocent. Resolution is the remaining candidate (AMBER). Core 7 and
core 8 moved 0.25 cells: core 8 still under, each within 0.03 (Y2, Y2b LIT).

Local gates now block commits: `git config core.hooksPath .githooks` runs the headless check, the frozen-page guard
and the Lean name check before every commit (needs `npm i --no-save jsdom`).

## v0+58 — the fitted ruler holds and becomes the default; the second reading (H130–H131)

[H130](docs/h130-fitted-ruler-holds.html) · [H131](docs/h131-second-reading.html).
Core 4 at gap 18 moved 0.25 and 0.5 cells: fitted 16.391 and 16.398 (sealed 16.39 ± 0.05: X1, X2 LIT). brace/fluid/onset.py
is now the one onset import (fitted by default, first-row kept); tombstones 160 and 161. Re-scored with the fitted ruler:
core 8 still under core 7 on both grids, by about the ruler's jitter (X3 LIT); the core line rises 3 to 7 (X5 LIT); the
unscaled radius-24 ring in band (X6 LIT); the scaled ring lands 19.90 and 19.87 on the two grids, agreeing, but 0.26-0.30
above exact scaling (X4 DEAD).

## v0+57 — the fork was in the ruler; the step curve has no cliff (H128–H129)

[H128](docs/h128-the-ruler-forked.html) · [H129](docs/h129-step-curve-refitted.html).
Moving the rings 0, 0.12, 0.25, 0.37, 0.5 cells at gap 18.5 gives first-row core-5 onset radii spread over 0.48 cells,
and gap 18 flips too (V1, V3 DEAD; V2 LIT). The rear ring's σz/σr climbs slowly through 2 and jitters, so the first row
over 2 is chance. A fitted ruler (sealed before any v0+57 output was read) gives all five within 0.064 (W1, W2 LIT).
Re-measured, the core-4-to-5 step fades smoothly, 0.74 to 0.37 from gap 17.5 to 21. The cliff (H122, H124) and the
fork (H126) are retracted as readings; their pages stay as they were.

## v0+56 — gap 18.5 has two answers; the scaled ring holds on 160³ (H126–H127)

[H126](docs/h126-two-branches.html) · [H127](docs/h127-scaled-ring-fine.html).
Rerunning gap 18.5 with both rings moved 0.37 cells along the lattice (new Z_SHIFT switch, default 0) gave a core-4-to-5
step of 0.776, not 0.296 (U1, U1b DEAD): core 4 moved 0.016, core 5 jumped 0.46. Near 18.5 the core-5 ring has two
outcomes and its lattice position picks one, so the H124 "cliff" is a fork. Gap 18.25 came out low, 0.286 (U2 LIT).
The scaled radius-24 setup on 160³ reached onset at 19.797 (sealed 19.985 ± 0.2: U3 LIT by 0.012).

## v0+55 — the cliff is between gap 18 and 18.5; the scaled ring scales (H124–H125)

[H124](docs/h124-cliff-located.html) · [H125](docs/h125-scaled-ring.html).
At gap 18.5 the core-4-to-5 step is already down to 0.296 (sealed on the gap-18 side, over 0.574: T1 DEAD), so the
cliff lies between gaps 18 and 18.5. The rear ridge's length at the pass grows smoothly across 17.5–21, so nothing on
file ties the cliff to the detector break. The radius-20 shape scaled by 1.2 (radius 24, gap 42, core 4.8) reached
onset at 19.985 (sealed 19.7 ± 0.5: T3 LIT), and at t 856.9, within 0.6% of 1.2² times the radius-20 onset time.

## v0+54 — the core step holds to 18, then falls (H122–H123)

[H122](docs/h122-step-cliff.html) · [H123](docs/h123-core8-fine-and-r24.html).
At gap 18 the core-4-to-5 step is 0.79, as large as at 17.5 (0.777); it was sealed between the 19 and 17.5 values and
missed above (S1, S1b DEAD). Nearly the whole drop to 0.36 lies between gaps 18 and 19. Core 8 on 160³ again lands
under core 7 (17.82; S2, S2b LIT). A ring of radius 24 reached onset at 18.83, inside the scaled band by 0.09 (S3 LIT),
having shrunk 1.42 times as much as the radius-20 ring.

## v0+53 — the core line turns over; the core step shrinks fast (H120–H121)

[H120](docs/h120-core-line-turns.html) · [H121](docs/h121-core-step-by-gap.html).
Core 8 at gap 17.5 reaches onset at 17.83 cells, under core 7 (17.93): the core line turns over (sealed 17.93–18.19,
DEAD). Core 5 at gap 21 on 160³ gives 17.28 against 17.25 on 128³ (LIT): v0+52's miss of the additive forecast is real,
not the grid. Core 5 at gap 19, sealed on a straight-line fall of the core step (17.12 ± 0.25), came in at 16.90 (LIT by
0.03): the step falls about 90% of the way between gap 17.5 and 19.

## v0+52 — core 3 holds on a finer grid; core and gap do not simply add (H118–H119)

[H118](docs/h118-core-line-ends.html) · [H119](docs/h119-core-and-gap-interact.html).
Core 3 on 160³ reaches onset at 15.96 cells (128³: 15.98; sealed ±0.3, LIT). Core 7 at 17.93 (sealed 18.21 ± 0.5, LIT),
so the core line flattens above core 5. At gap 21 a forecast that added gap and core effects missed core 5 (17.25 against
17.72 ± 0.4, DEAD) and caught core 3 (16.76, LIT): both core steps there are about half their size at gap 17.5.

## v0+51 — fatter cores stretch sooner; the clock at gap 25 (H116–H117)

[H116](docs/h116-core-size.html) · [H117](docs/h117-gap-25-clock.html).
On the straight line through cores 4 and 5, core 3 was sealed at 15.57 ± 0.5 cells and came in at 15.98, and core 6 at
17.90 ± 0.5 and came in at 17.67 (P1, P2 LIT): fatter cores stretch sooner and at a bigger ring. The recommendation's
premise that the onset-clock exponent keeps falling was wrong (2.04, 2.09, 1.89, 2.05 from gap 16 on); the power law
through 16–23 called gap 25 at 1224.6 and it came in at 1233.4 (+0.72%, P3 LIT).

## v0+50 — the radius rule, tested three ways (H114–H115)

[H114](docs/h114-radius-rule-tested.html) · [H115](docs/h115-clock-from-the-curve.html).
The onset radius (sealed 15.5–17.1 cells) holds at Reynolds number 150 (16.21, N2 LIT) but not with a thicker core
(17.12, N1 DEAD) or at gap 23 (17.37, N4 DEAD): it barely moves with viscosity and moves with the starting geometry.
The onset time at gap 23, forecast from the five-gap power law at 1078 ± 7%, came in at 1035.8 (−3.9%, N3 LIT).

## v0+49 — the onset follows the ring, not the clock (H112–H113)

[H112](docs/h112-onset-follows-the-ring.html) · [H113](docs/h113-gap-21-called.html).
The rear core reaches twice as long as wide at 0.48 of the pass at gap 14 and 0.59 at Reynolds number 300: the
sealed "half way" rule (0.49–0.55) is DEAD twice (M1, M2). What holds in all six runs is the rear ring's radius at that
moment, 15.9 to 16.9 cells, about 0.82 of its start (M4 LIT). Gap 21's pass was called at 1745 and measured 1746.0
(+0.06%, M3 LIT). Part of the ratio's rise with gap was the fit window (AMBER).

## v0+48 — one ruler, and the stretch per radius (H110–H111)

[H110](docs/h110-one-ruler.html) · [H111](docs/h111-three-grids.html).
At gaps 16, 17.5 and 19 the rear core gains about two cells of length per cell of radius lost (1.68, 1.99, 2.30;
sealed 2.0 ± 0.5, LIT), and with the swirl-weighted ruler about one sigma per cell (0.94, 1.02, 1.10; LIT). The two shape
rulers agree (LIT), so H093's swirl-weighted aspect is now the one ruler; v0+47's "two rulers" explanation of K1 is
retracted. The core first reaches twice as long as wide at about 0.52 of the pass time at all three gaps (AMBER).
96³ gap 17.5 (blind): 1131.0, −0.40% (sealed ±2%, LIT); the grid steps shrink, 4.6 then 1.8.

## v0+47 — the stretch begins late (H108–H109)

[H108](docs/h108-the-stretch-begins.html) · [H109](docs/h109-blind-finer-grid.html).
Gap 17.5 on 128³ rerun from t = 0 with maps every 12.5 time units: the rear core starts round and lengthens steadily,
about 1.9 cells per 100 time units from t ≈ 100, at a near-fixed width (5.4 cells) while its radius shrinks. The sealed
onset (twice as long as wide before t = 400) is DEAD: it got there at t = 575 (K1). The locked ridge measure on a finer
grid (160³, gap 17.5, never run) passes at 1137.4, +0.16% from 128³'s 1135.6, sealed within 1% (K2 LIT).

## v0+46 — the ridge measure, blind (H105–H107)

[H105](docs/h105-blind-ridge.html) · [H106](docs/h106-gap-18-anchor.html) · [H107](docs/h107-what-makes-the-ridge.html).
The ridge measure, frozen by its file's SHA-256 prefix before the run, on a gap never run (17.5, 128³): passes at 1135.6
against the sealed 1140.7 (−0.45%, J1 LIT). Gap 18 with maps: the ridge middle passes at 1217.2, 0.65% after the basin
detector's 1209.4 (J2 LIT), so the curve's anchor holds; at 17.5 and 18 both instruments agree, from 19 on only the
ridge measure works. The front ring's axial pull does not make the ridge: over every saved window the ridge shortens by
ln 0.9–1.2 while the pull integrates to about zero, and the ridge is already 28–52 cells long at the first map (AMBER).

## v0+45 — the rear ring is a ridge (H102–H104)

[H102](docs/h102-the-ridge.html) · [H103](docs/h103-160-gap-19.html) · [H104](docs/h104-front-core-not-a-tail.html).
Swirl maps saved every 25 steps around each meeting show the rear core as a near-flat ridge along the axis, from 34–42
cells behind the front ring to 5–11 ahead. Its swirl-weighted middle passes the front ring at t ≈ 1378 (gap 19, 128³),
1384 (gap 19, 160³: 0.4% apart) and 1555 (gap 20); at gap 20 and on 160³ its tail passes too. Gaps 19 and 20 cross. The
sealed peak tracker missed it (its self-test used compact rings; tombstone 157), the basin detector folds the ridge on
both grids (159), and v0+44's "closing from 16.4 to 3.3 cells" was its centroid sliding (158). The front core's
lengthening is real core shape, not a tail (AMBER).

## v0+44 — the edge of the instrument (H099–H101)

[H099](docs/h099-gap-19-meets.html) · [H100](docs/h100-gap-20-long.html) · [H101](docs/h101-front-core.html).
Gap 19 (blind): the rings close on the curve's time (about 1340–1350 against 1352.9), then the basin detector sees one
region; a crossing is possible and unseen (H3 DEAD by its rule, physics open). Gap 20 run twice as long: from 1512 to
about 1950 one region holds both rings' circulation while the last two-ring sample had them 10 units apart; a weak rear
ring reappears later. This retracts v0+43's "the rear ring fades before it gets there" (tombstone 156). The front core's
lengthening is not explained by the other ring, its own curvature or the box copies; the signed axial pull also gives
only a third of the rear core's stretch (H096's 61–92% used the unsigned strain). The gates now see pages H100 and up.

## v0+43 — past the edge of the curve (H096–H098)

[H096](docs/h096-pull-and-stretch.html) · [H097](docs/h097-blind-far-gaps.html) · [H098](docs/h098-every-step-baselines.html).
Blind past the last measured gap: at 18 the extended curve is 1.0% early (inside), the thin model 5.3% late (outside its
band); at 20 the rings never meet by t = 1575 — the rear ring fades first (G1a, G1b DEAD; tombstones 153, 154). The front
ring's pull stretches the rear core along the path; its integral scales with gap like the measured stretch (−2.18 vs
−2.21) and explains 84–92% of it at close starts, 61–73% further out (AMBER). Every-step baselines: Re 300 speeds the
crossing by 7.45 (gap 8.5) and 7.75 (gap 12); the model says 1.8 and 7.1. One baseline was a rerun of a file already on
disk (tombstone 152).

## v0+42 — blind, and right (H093–H095)

[H093](docs/h093-rear-core-lengthens.html) · [H094](docs/h094-blind-gaps.html) · [H095](docs/h095-re200-every-step.html).
Blind test on gaps never run (13, 15) at 160³, forecasts sealed before the first step: the crossing curve interpolated from
128³ lands at +0.40% and +0.45%; the thin model at +3.1% and +3.3%, inside the band written for it (F1a, F1b LIT). The rear
core lengthens along its path from about t = 25, faster for closer starts ((L − 1) ∝ gap^−2.2 at fixed time, AMBER). The
Re 200 time at gap 8.5 sampled every step is 274.44, not 272.47 (F3 DEAD, tombstone 151): the Re 300 shift there is 7.45.

## v0+41 — three sealed tests, three misses (H090–H092)

[H090](docs/h090-early-third-forecast.html) · [H091](docs/h091-oval-model.html) · [H092](docs/h092-re300-every-step.html).
A forecast from the first third of 160³ gap 12 (straight-line radii and radial cores): 546.2 against 525.3, +4.0% (E1 DEAD;
not blind, v0+37 had run this gap). Oval cores from the steady elliptical patch in the other ring's strain: +0.9%/+2.6%
(radial width) and +15%/+20% (mean width), both DEAD, and the rear core comes out stretched across the path where the
lattice stretches it along (E2). Re 300 gap 8.5 sampled every step: 266.99, −5.76% (E3 DEAD). Tombstones 148–150.

## v0+40 — the cores are oval (H086–H089)

[H086](docs/h086-thick-cores.html) · [H087](docs/h087-oval-cores.html) · [H088](docs/h088-reynolds-300-gap-85.html) · [H089](docs/h089-160-line-ring-order.html).
Fat round Gaussian cores make the model 23–33% late (D1 DEAD; its thin limit checks to 0.5597 against 0.558). Vortex
stretching alone: 12–16% late (D5 DEAD). The lattice's cores are oval: the front core is thinner across than diffusion
gives, the rear core lengthens along the axis. Given the measured radii and radial core sizes, the model lands within
0.2% at gaps 14 and 16 on 160³ (AMBER, chosen after seeing). Re 300 at gap 8.5: 5.65% off the sealed forecast (D3 DEAD,
narrowly). 160³ crosses at gap 5 (D2 DEAD): no merge line has held. The front ring is now fixed first, checked in the gate.

## v0+39 — three grids, a line found, Re 300, the lateness hunted (H082–H085)

[H082](docs/h082-160-far-curve.html) · [H083](docs/h083-128-merges.html) · [H084](docs/h084-reynolds-300.html) · [H085](docs/h085-lateness.html).
160³ agrees with 128³ at gaps 14 and 16 (−4.7, +1.2 steps). 128³ merges at 4 and 5: its line is 5|5.5 (lines 7|8, 5.5|6,
5|5.5; the moves shrink). At Reynolds number 300 the sealed forecast holds: 519.8 measured, 538.9 forecast (−3.5%), 6.4
steps earlier than Re 200 against 7.1 forecast. The model's 2–4% lateness is not its radii (C4 DEAD), not the box's
periodic copies, and not one Kelvin constant (tombstones 141–143); the next suspect is that the cores are not thin.

## v0+38 — the curve from first principles (H078–H081)

[H078](docs/h078-128-line.html) · [H079](docs/h079-curve-extended.html) · [H080](docs/h080-first-principles.html) · [H081](docs/h081-frozen-pages.html).
**Two filament rings, Biot–Savart between them and Kelvin's self-speed with a diffusing core predict the crossing time,
nothing fitted:** the version without core smoothing predicted gaps 14 and 16 (742.8, 982.6) before those runs finished;
128³ measured 726.4 and 947.3 (−2.2%, −3.6%). The version I specified first (smoothed) missed by 14–18% (tombstone 140).
96³ and 128³ agree at gaps 14 and 16 within 2.5 steps; the curve goes as gap^2.03 from 12 to 16. 128³ crosses at gaps
5.5 and 6, so the merge line moved again (tombstone 139). A new required check keeps every published page byte-frozen
unless an appended block is declared.

## v0+37 — the crossing curve (H075–H077)

[H075](docs/h075-crossing-curve.html) · [H076](docs/h076-96-line.html) · [H077](docs/h077-every-step-crossing.html).
**The crossing time is the first curve here that survives scale-ups:** on 96³, 128³ and 160³ the rings pass at 272, 367
and 526 (64³ time scale) for gaps 8.5, 10 and 12, agreeing within the interpolation's 2.5-step error, measured by
every-step runs. 64³ runs late by about 6 steps. The 96³ pass/merge line is between gaps 5.5 and 6 (64³: 7 and 8).
Penetration is now read as the aftermath (appended to H050 and H070). Tombstones 137–138.

## v0+69 — half a pane; where the fork starts (H150–H151)

[H150](docs/h150-half-a-pane.html) · [H151](docs/h151-where-the-fork-starts.html).
An even box given an odd box's geometry (ring axis and analyser both shifted half a cell; new XY_SHIFT and ANA_SHIFT
options, default off) reads 16.295, the odd level (Q1 LIT). Moving only the analyser onto the ring's axis reads
16.336, halfway (Q2 DEAD, sealed to stay at 16.385): the analyser's placement carries part of the parity shift. At gap
18.25 the wider box puts the step at 0.6558, 0.0008 outside 0.625 ± 0.03 (Q3 DEAD), and lowers both cores: the fork's box effect has begun, small. Gallery: a 3-pass flake sweep; riso's reader withdrawn, knotwork's known-bad spread out.

## v0+70 — four corners; four places (H152–H153)

[H152](docs/h152-four-corners.html) · [H153](docs/h153-four-places.html).
The even 160 box with only the ring moved half a cell reads 16.255, not the 16.344 that adding the two halves gives
(R1 DEAD). The odd 161 box with only the analyser moved onto the axis climbs to 16.405, above every even box (R2 DEAD;
an addendum pushed mid-run that predicted a drop, R2', DEAD too). Six placements of one ring read 16.255 to 16.405.
Re-reading every sealed bet since v0+66 on four places: only v0+69's Q3 sat on its edge. Runs now record their options;
the drawer shows them. Gallery: a weekly 3-pass flake sweep in CI.

## v0+71 — four rulers; the band (H154–H155)

[H154](docs/h154-four-rulers.html) · [H155](docs/h155-the-band.html).
One even-box run read from four analyser centres spans 0.078 (S1 LIT; new ANA_MULTI option, every centre on the
same vorticity). Averaging the ring over four placements leaves even 16.321 and odd 16.208, 0.113 apart (S2
DEAD). Sorted by the analyser's offset from the ring's axis, the offset carries most of the spread. With a ±0.075
placement band, every LIT level verdict since v0+66 becomes can't tell; P2 and R2' stay DEAD. Gallery: the sweep
clears the oscilloscope (S3 LIT) and caught etched, fixed with a reverse control.

## v0+72 — centring; the steps move too (H156–H157)

[H156](docs/h156-centring.html) · [H157](docs/h157-the-steps-too.html).
Two analyser options (extra analysers only): auto, centred each step on the rings' measured axis; cic, radius split
between the two nearest bins. Centred alone, even 16.335 and odd 16.405 (T1 DEAD; it repeats v0+69/70's analyser-on-axis
runs, knowable before sealing). Fractional bins halve the four-centre span, 0.078 to 0.036 (T2 DEAD). Centred and
fractional together, not sealed: even 16.315, odd 16.302, 0.013 apart. The steps carry the analyser's error
too: core 5 minus core 4 spans 0.091 across four centres (T3 DEAD). Five level pages carry an appended band note.

## v0+73 — a ring it had not seen; the step band (H158–H159)

[H158](docs/h158-a-ring-it-had-not-seen.html) · [H159](docs/h159-the-step-band.html).
Sealed first, on radius 24 in the even 154 and odd 155 boxes: the legacy reading puts them 0.150 apart (U2 LIT), the
reading centred on the measured axis with fractional bins 0.0082 apart (U1 LIT). The even-odd split was the analyser.
brace/fluid/reading.py gives both readings under fixed names (legacy, centred), with a pre-commit self-test. A ±0.045
band on the four step bets: G1, P3 and Q3 become can't tell, F1 stays DEAD; notes appended to h145, h147, h149, h151.

## v0+74 — held still; the default ruler (H160–H161)

[H160](docs/h160-held-still.html) · [H161](docs/h161-the-default-ruler.html).
Moved half a cell, the centred reading of radius 25 moves -0.0016 and -0.0054 (V1 LIT); the legacy reading of the
same runs swings 0.130. Measured band for the centred reading: ±0.0027. Radius 26 reads 16.3067, level with
radius 25 (16.3083), not on the 24-25 line (V2 DEAD). Every run now carries the centred analyser; every sealed bet
reads through reading.centred() (tools/reading_lint.py). Gallery: the oscilloscope's fault was a lossy random-number
multiply on nine pages, fixed, with tools/rng_audit.py.

## v0+75 — the short hour; parity on the trusted ruler (H162–H163)

[H162](docs/h162-the-short-hour.html) · [H163](docs/h163-parity-on-the-trusted-ruler.html).
On the centred reading, radius 27 reads 16.3069, level with 25 and 26 (W1 LIT). Radius 23 reads 16.2905, above radius 24, not
below it (W2 DEAD): radius 24 is the outlier, and its runs are the short ones (they end 62-75 time units after the moment
the ruler reads, against 133-170 for the rest). Radius 26 in the even 166 box reads 16.3032 against the odd 167's 16.3067
(W3 LIT). Gallery: the knotwork failure was a crossing counted twice; the rng audit now checks mulberry32 exactly.

## v0+76 — long enough; the short-run guard (H164–H165)

[H164](docs/h164-long-enough.html) · [H165](docs/h165-the-short-run-guard.html).
Radius 24 run to 4600 steps reads 16.2958 centred, up 0.024 from the 3800-step runs, 0.0117 short of the 25-27 level (X1
DEAD). Radius 23 run longer does not move (16.2905; X2 LIT). With every run long enough the reading rises from 23 to 25 and
then holds. reading.py now refuses a run that ends under 100 time units after its read moment (known-bad: the 3800-step
radius-24 run); three past runs behind sealed bets fall short (K2, F1, P3). Gallery: the weekly sweep passed 18 of 18.
