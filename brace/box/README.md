# [box · `id` · time]

Inside [{brace}](../README.md). Holds [(torroid)](torroid/README.md).

## sec 1 · define time related to self
A rule's time is its steps. Measured: every one of the 120 long 2D games ends in a loop (periods 2, 4, 10, 16, 384;
the latest enters its loop at step 3724) ([automata/long_all.py](../../automata/long_all.py)).

## sec 2 · {{year, month, day [[hour, minute, second ((degree, arcminute, arcsecond))]]}}
Read for this repo: {{version, turn, game [[step ((cell as angle))]]}}. The innermost (( )) is angle, and on a torus a
cell IS an angle. **New, exact** ([time.py](time.py) → [time.json](time.json)):

| board | one cell | whole arcsecond? |
|---|---|---|
| 2D, 96 | 3°45'00" | yes |
| 2D, 144 | 2°30'00" | yes |
| crowded, 64 | 5°37'30" | yes |
| 3D, 24 | 15°00'00" | yes |
| **3D, 28** | **12°51'25 5/7"** | **no: 7 does not divide 1,296,000** |
| 4D, 12 | 30°00'00" | yes |

A ship on the 96-torus moves one cell every 4 steps, so the period-384 loops are exactly one full turn (360°).
The 3-torus of side 28 is the only board in the repo whose cell is not a whole arcsecond. **LIT**

## sec 3 · past lives, present reads, future writes
- past lives: [graveyard/](../../graveyard) (tombstones 91–101 for the automata)
- present reads: every ocho page replays the engine in the browser and checks it against the files ([docs/](../../docs))
- future writes: append-only ([WORKFLOW.ascii](../../WORKFLOW.ascii)); nothing frozen is edited, new results arrive as v0+n
