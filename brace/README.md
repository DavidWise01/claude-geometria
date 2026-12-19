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
