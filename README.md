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
