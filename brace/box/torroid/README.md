# (torroid · `sid` · others)

Inside [[box]](../README.md), inside [{brace}](../../README.md).

## sec 1 · self to others
The shared law: a live cell stays if the TOTAL live neighbours, its own kind and the others, is in its S. A cell is
born to the kind with a strict plurality. The others are inside every self's arithmetic
([automata/engine.py](../../../automata/engine.py)).

## sec 2 · receive, deceive (mirror), reflect
- receive: birth by plurality, taking cells from empty ground (v0+15: Life keeps what it receives, HighLife loses it)
- deceive (mirror): the nulls; a rule against its own mirror image (same-rule tournaments, fair at chi² 3.1), and the
  mirror/shift/relabel symmetries that must commute bitwise ([automata/compete.py](../../../automata/compete.py))
- reflect: the duel that matched its null exactly, 66 : 54, checked rather than assumed (v0+13)

## sec 3 · others != not self
**New, measured** ([others.py](others.py) → [others.json](others.json)):
1. **Not self.** Flip every cell of a one-species board. Only **Day&Night** treats that not-self exactly like its self
   (stepping the complement = the complement of the step, bitwise, 50 boards). Life, HighLife, Morley do not. **LIT**
2. **Others.** Make each species count only its own cells, so another species is to it what empty ground is
   ("others = not self"). Same 2D tournament, 48 games:

| law | Life | HighLife | Day&Night | Morley |
|---|---|---|---|---|
| others count (the real law) | 18 | 7 | 23 | 0 |
| others = not self | 18 | 13 | 16 | 0 |

The rule whose not-self equals its self is the one that loses most when others are made into not-self (23 → 16).
**LIT** as counts; 48 games is small, so the shift is AMBER as an effect.
