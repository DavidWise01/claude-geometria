# Competing automata on tori — the record, v0+12 to v0+17 (closed; release automata-v1)

A single record of the automata thread. Every line carries a stamp: **LIT** = measured, **AMBER** = a choice made,
**DEAD** = tested and disproven (tombstone number in brackets). Pages: rev25 to rev30 at
https://davidwise01.github.io/claude-geometria/.

## The law (fixed since v0+12)
Four species on a torus, Moore neighbourhood. A live cell survives if the TOTAL number of live neighbours (any rule)
is in its own S. An empty cell is born to the species with a strict plurality of its neighbours, if that species' B
allows; ties stay empty. Rules: Life B3/S23, HighLife B36/S23, Day&Night B3678/S34678, Morley B368/S245.
The brief "4 quads, 3 sectors, 2 cells, 1 automata" was read as 4 x 3 x 2 x 1 = 24 arrangements. **AMBER**

## What was found, in order
| ver | result | stamp |
|---|---|---|
| v0+12 | 24 arrangements x 20 seeds, 96^2, 600 steps: Life 291, HighLife 166, Day&Night 21, Morley 0; same-rule null fair (chi^2 3.1) | LIT |
| v0+12 | no game of 960 ends with one rule alone | LIT |
| v0+13 | Life vs HighLife head to head: 66:54, the same as the null | LIT |
| v0+13 | "HighLife's extra births poison it" — counterfactual: each one helps (+0.33 cells) | DEAD (91) |
| v0+13 | "it loses fights over shared 6-births" — ablation made it worse | DEAD (92) |
| v0+13 | it loses in OPEN SPACE: with two empty quadrants Life 80, HighLife 39 | LIT |
| v0+13 | 8 one-digit mutants beat Life 60-0; evolution for area floods toward B12345678 | LIT; area as fitness AMBER |
| v0+14 | "41 long games were still evolving" — all were looping (16, 384); the window was 12 | DEAD (93) |
| v0+14 | "alive at each step" as persistence — everyone scored the ceiling | DEAD (94) |
| v0+14 | "gliders carry the invasion" — ships are 31 of 4473 shapes | DEAD (95) |
| v0+15 | all 120 long games loop (periods 2, 4, 10, 16, 384); latest loop entry step 3724; one sole survivor | LIT |
| v0+15 | "lone survivors rise and fall with dimension (0, 17, 0)" — count matching gives 0, 48, 1 | DEAD (96) |
| v0+15 | "Life takes HighLife's ground" — 0.6% does; 89.1% goes empty | DEAD (97) |
| v0+15 | Day&Night wins 48 of 48 on the 3-torus under all three matchings | LIT |
| v0+16 | "solo strength explains Day&Night in 3D" — alone, solo densities name the wrong winner in 3D and 4D | DEAD (98) |
| v0+16 | Day&Night owns 3D through its SURVIVAL set (with Life's S it wins 0 of 48; with Life's B, 48 of 48) | LIT (3D only) |
| v0+16 | the retention gap is two-thirds composition: HighLife's own per-class rates on Life's mix of shapes give 16.6% (actual 10.3%, Life 19.7%) | LIT |
| v0+16 | persistence with a tie-break at the cap ranks 18 of 19; evolution under it adds survival and birth digits (S0, S5, S6, S7 in all three lineages) | LIT; cells held = area AMBER |
| v0+17 | "survival wins" as a general law — on the 2-torus the same cut gives the opposite: with Life's S Day&Night wins 46 of 48, with Life's B 0 | DEAD (99) |
| v0+17 | Day&Night wins 2D by its births and 3D by its survival; why the mechanism flips is not measured | LIT / OPEN |
| v0+17 | every oscillator in the open-space census is a blinker (period 2); the identical blinker keeps 45% for Life, about 31% for HighLife: its neighbourhood, not its shape | LIT |
| v0+17 | extinction-only persistence (cap 3000), two declared arenas: 18 of 19 rank below the cap, but B3/S234 is never killed in either, so the gate refused and the evolution was not run | AMBER (honest stop) |

## How the instruments were kept honest
Every lamp has a known-bad input that must fail: a biased tie rule (ca-compete), a zero-neighbour birth (ca-depth),
a plain labeller that splits a seam block (ca-sweep), the old 12-step loop window (ca-match), a fake tombstone
citation (ca-record), a HighLife that births on 2 (ca-close).
Every page replays the engine in the browser and checks its numbers against the files.

## What the record cannot see
Other neighbourhoods; other board sizes beyond one per dimension; any rule outside the four and their one-digit
mutants; why Day&Night wins by birth in 2D and by survival in 3D; why B3/S234 cannot be killed by Day&Night; what in
a blinker's neighbourhood decides whether it lives.

## v0+17+1 · 2026-12-18 · the release, as published
The release was published by the owner as tag `claude-geometria` (title "goemetria") at commit 090b608, the merge that
closed this thread. The name `automata-v1` used above was the plan; this tag is the release. AUTOMATA.md is in the
tagged tree.

## v0+18 · 2026-12-18 · reopened for the two open questions (rev31)
| ver | result | stamp |
|---|---|---|
| v0+18 | "B3/S234 withstands Day&Night" — it wins: Day&Night is extinct in 6 of 8 games, and B3/S234 freezes (99.8% unchanged over the last 100 steps) | DEAD (100) |
| v0+18 | a lone blinker lives the same under Life and HighLife (54.5% vs 57.9%, p 0.84); with 3-5 neighbours, 41.2% vs 0 of 23 (p 2.4e-5) | LIT |
| v0+18 | "crowding explains the blinker gap" — re-weighted to Life's crowd mix HighLife reaches 22.3%, no closer to 39.9% | DEAD (101) |
| v0+18 | what the neighbours ARE, not how many, decides; which kinds is not yet measured | OPEN |

## v0+19 · 2026-12-18 · the {brace[box(torroid)]} overlay (rev32)
| ver | result | stamp |
|---|---|---|
| v0+19 | self: Life has the most still selves in a 3×3 box (8; HighLife 6, Morley 5, Day&Night 1) | LIT |
| v0+19 | time: a torus cell is an angle; only the 28-torus misses whole arcseconds; a period-384 loop is one full turn of the 96-torus | LIT |
| v0+19 | others: only Day&Night is complement-symmetric; with others counted as not-self it falls 23 → 16 of 48 in 2D | LIT / AMBER |
| v0+19 | Day&Night's period-16 small self and the 38 long games looping at period 16: not joined | OPEN |

## v0+20 · 2026-12-18 · the brace series built out (H001–H010)
| ver | result | stamp |
|---|---|---|
| v0+20 | Day&Night's period-16 small selves carry the period of all 38 period-16 long games (H004) | LIT |
| v0+20 | on the 3-torus, Day&Night's wins fall 48 → 9 when each rule counts only its own cells (H009) | LIT |
| v0+20 | this record was not append-only: 6 lines deleted at v0+17 (H006) | DEAD (102) |
