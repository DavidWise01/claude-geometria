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
