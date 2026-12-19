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
