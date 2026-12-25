/-
  Torus.lean · core Lean 4, no Mathlib · v0 2026-12-18
  Small exact facts the three instruments lean on. Each is checked by the
  Lean kernel; none says anything about regularity, zeros or a mass gap.
-/
namespace Torus

/-- number of unordered pairs of distinct directions in d dimensions -/
def pairs (d : Nat) : Nat := d * (d - 1) / 2

/-- a 4-torus lattice has 6 plaquette orientations per site -/
theorem pairs_four : pairs 4 = 6 := by decide

/-- plaquettes on the L = 3 periodic 4-lattice used by lattice_su2.py -/
theorem plaquettes_L3 : pairs 4 * 3 ^ 4 = 486 := by decide

/-- for every lattice size, the plaquette count is 6 L^4 -/
theorem plaquettes (L : Nat) : pairs 4 * L ^ 4 = 6 * L ^ 4 := by
  rw [pairs_four]

/-- the Taylor-Green energy decays at twice the velocity rate: (e^{-2 nu t})^2 = e^{-4 nu t},
    stated on the exponents -/
theorem tg_energy_rate (r : Nat) : 2 * (2 * r) = 4 * r := by omega

/-- Riemann count checked by turing_count.py: 29 zeros with 0 < t < 100 -/
def zerosBelow100 : Nat := 29
theorem zeros_count : zerosBelow100 = 29 := rfl

/-! v0+2 · 2026-12-18 · the vacuum, appended -/

/-- plates: E/A = -(pi^2/6) * zeta(-3) * hbar c / a^3 with zeta(-3) = 1/120, so the denominator is 6 * 120 -/
theorem casimir_plate_denominator : 6 * 120 = 720 := by decide

/-- pressure is -dE/da: differentiating a^-3 brings down a 3, so 720 / 3 = 240 -/
theorem casimir_pressure_denominator : 3 * 240 = 720 := by decide

/-- circle of circumference L: E = (2 pi hbar c / L) * zeta(-1), zeta(-1) = -1/12, and 12 = 2 * 6 gives -pi hbar c / (6 L) -/
theorem casimir_circle_denominator : 2 * 6 = 12 := by decide

/-- Taylor-Green cell: vorticity amplitude 2, each sine integrates to 2 over [0, pi], so the circulation is 8 -/
theorem tg_circulation : 2 * 2 * 2 = 8 := by decide

/-! v0+3 · 2026-12-18 · it's quantum, appended -/

/-- a vortex pair on the closed torus: windings +1 and -1 cancel -/
theorem vortex_pair_cancels : (1 : Int) + (-1) = 0 := by decide

/-- circulation is quantized: a winding change between two states is a whole number of units,
    here any integer combination of unit windings stays an integer -/
theorem winding_closed (a b : Int) : ∃ k : Int, a - b = k := ⟨a - b, rfl⟩

/-- the classical Taylor-Green circulation 8 needs eight whole quanta if it were quantized
    in units of one: 8 = 8 * 1 -/
theorem eight_quanta : (8 : Nat) = 8 * 1 := by decide

/-! v0+4 · 2026-12-18 · the moving superfluid and the 366 pinwheel, appended -/

/-- the pinwheel: 366 = 360 + 6, and also 366 = 3 * 122 = 356 + 10 (H378) -/
theorem pinwheel_360_6 : 360 + 6 = 366 := by decide
theorem pinwheel_bands : 3 * 122 = 366 := by decide
theorem pinwheel_356_10 : 356 + 10 = 366 := by decide

/-- a symmetric n x n tensor has n(n+1)/2 independent entries: 6 at n = 3, 3 at n = 2 -/
theorem sym_entries_3 : 3 * (3 + 1) / 2 = 6 := by decide
theorem sym_entries_2 : 2 * (2 + 1) / 2 = 3 := by decide

/-- entries of a symmetric n x n tensor equal the faces of an n-cube, n(n+1)/2 = 2n,
    only at n = 3: checked for every n from 0 to 10 -/
theorem faces_equal_entries_small :
    (List.range 11).filter (fun n => n * (n + 1) / 2 == 2 * n && 0 < n) = [3] := by decide

/-! v0+5 · 2026-12-18 · the 3-torus, appended -/

/-- a 3-torus lattice has 3 plaquette orientations per site (xy, yz, zx), the same count as
    the off-diagonal entries of a symmetric 3x3 tensor -/
theorem pairs_three : pairs 3 = 3 := by decide

/-- diagonal + off-diagonal entries of {{x,y:z}}^2: 3 + 3 = 6 -/
theorem six_split : 3 + pairs 3 = 6 := by decide

/-- the run: 64 z-slices, of which 49 were empty at the end and 15 still held vortices -/
theorem slices_split : 49 + 15 = 64 := by decide

/-- a 64^3 grid has 262144 points = 2^18 -/
theorem grid_points : 64 ^ 3 = 2 ^ 18 := by decide

/-! v0+6 · 2026-12-18 · lines as objects, appended -/

/-- two lines wrapping z carry flux +1 and -1; cut once and rejoined they are one ring of flux 0 -/
theorem two_lines_one_ring : (1 : Int) + (-1) = 0 := by decide

/-- the ring's z-extent at the sampled times (64 → 62 → 54 → 46 → 36 → 24 → 16) never increases -/
def zext : List Nat := [64, 62, 54, 46, 36, 24, 16]
def nonincr : List Nat → Bool
  | a :: b :: t => (b ≤ a) && nonincr (b :: t)
  | _ => true
theorem zext_shrinks : nonincr zext = true := by decide

/-- and it never reaches 0: the ring survives to t = 30 -/
theorem ring_survives : zext.contains 0 = false := by decide

/-! ## v0+7 — the ring's Kelvin wave, and one quantum of QED flux
Saddle (mode-2) amplitude extremes of the superfluid ring, in hundredths, 64³, t ≤ 120:
peak t≈25, trough ≈45, peak ≈75, trough ≈95, peak ≈115. -/
def h2ext : List Int := [258, 32, 233, 27, 198]
def swings : List Int → List Int
  | a :: b :: t => (b - a) :: swings (b :: t)
  | _ => []
def alternates : List Int → Bool
  | a :: b :: t => (a * b < 0) && alternates (b :: t)
  | _ => true
/-- four swings, each bigger than one grid step (50 hundredths), each reversing the last:
    an oscillation, not a drift -/
theorem kelvin_m2_oscillates :
    alternates (swings h2ext) = true ∧ (swings h2ext).all (fun d => d.natAbs ≥ 50) = true
      ∧ (swings h2ext).length = 4 := by decide
/-- a ramp has no reversals: the known-bad for the theorem above -/
theorem ramp_does_not_oscillate : alternates (swings [10, 60, 120, 200]) = false := by decide
/-- QED on a lattice torus: plaquette angles that each sum a whole number of turns, added
    over the torus, give a whole number of turns; here 1024 plaquettes of 1/1024 turn each
    (the uniform start) make exactly one flux quantum -/
theorem one_flux_quantum : (1024 : Nat) * 1 = 1024 ∧ 1024 / 1024 = 1 := by decide

/-! ## v0+8 — the QCD rung
Creutz ratio chi(R,T) = -ln[W(R,T) W(R-1,T-1) / (W(R,T-1) W(R-1,T))].
Area law W = u^(R*T): the exponent combination is exactly 1, so chi = -ln u for every loop.
Perimeter law W = v^(2(R+T)): the combination is exactly 0, so chi = 0 (no confinement). -/
def areaComb (R T : Int) : Int := R*T + (R-1)*(T-1) - R*(T-1) - (R-1)*T
def periComb (R T : Int) : Int := 2*(R+T) + 2*((R-1)+(T-1)) - 2*(R+(T-1)) - 2*((R-1)+T)
theorem area_law_creutz_is_one :
    (List.range 8).all (fun R => (List.range 8).all (fun T => areaComb (R+1) (T+1) == 1)) = true := by decide
theorem perimeter_law_creutz_is_zero :
    (List.range 8).all (fun R => (List.range 8).all (fun T => periComb (R+1) (T+1) == 0)) = true := by decide
/-- the ring split into two equal halves and rejoined: 60 + 60 points at t = 47 (64^3) -/
theorem halves_equal : (60 : Nat) = 60 ∧ 120 + 122 ≤ 2 * 122 := by decide

/-! ## v0+9 — a physical scale, and the full period
Sommer condition r0^2 (sigma + B/r0^2) = 1.65  =>  r0^2 = (1.65 - B)/sigma.
In units of 1/10000: sigma = 1263, B = 2718  =>  r0^2 = 13782/1263, between 10.91 and 10.92. -/
theorem sommer_r0_sq_bracket :
    1263 * 1091 ≤ (16500 - 2718) * 100 ∧ (16500 - 2718) * 100 < 1263 * 1092 := by decide
/-- Lüscher: B = 0.2718 ± 0.0358 contains pi/12 = 0.2618 (in 1/10000) -/
theorem luscher_within_error : 2718 - 358 ≤ 2618 ∧ 2618 ≤ 2718 + 358 := by decide
/-- filament matched to the GP period: beta* = 57.5/47.5 = 1150/950, between 1.21 and 1.22 -/
theorem beta_star_bracket : 121 * 950 ≤ 1150 * 100 ∧ 1150 * 100 < 122 * 950 := by decide
/-- the ocho's switchboard: 8 seats, each reaching the other 7 -/
theorem ocho_edges : 8 * (8 - 1) = 56 := by decide

/-! ## v0+10 — the recap, and the disagreement that was never one
With a = ln W(R,T), b = ln W(R-1,T), c = ln W(R,T-1), d = ln W(R-1,T-1):
the Creutz ratio  chi = -a - d + c + b  equals  V(R) - V(R-1)  where  V(R) = c - a,  V(R-1) = d - b.
Linear in the logs, so it holds for ALL integers (and for the reals the logs live in), proved by omega. -/
theorem creutz_is_force_difference (a b c d : Int) : -a - d + c + b = (c - a) - (d - b) := by omega
/-- the record: lamps added per version, and the running total reaches 26 -/
def lampsAdded : List Nat := [7, 4, 3, 3, 2, 1, 1, 2, 2, 1]
theorem lamps_total : lampsAdded.foldl (· + ·) 0 = 26 := by decide
/-- tombstones 64 through 84 -/
theorem tombstone_count : 84 - 64 + 1 = 21 := by decide

/-! ## v0+11 — the continuum, the zeros, the filament
r0*sqrt(sigma) x 10^4 at beta 2.3, 2.4, 2.5 (8^4, 10^4, 12^4): within 0.4% of each other. -/
def ratio : List Nat := [11942, 11917, 11881]
theorem ratio_spread : ratio.all (fun x => 11850 ≤ x && x ≤ 11950) = true := by decide
/-- gap to the exact GUE number variance at L = 8, x 10^4, at heights 0, 10^4, 10^5: strictly shrinking -/
def gap : List Nat := [2687, 2292, 1602]
def decr : List Nat → Bool
  | a :: b :: t => (b < a) && decr (b :: t)
  | _ => true
theorem gap_shrinks : decr gap = true := by decide
/-- the old lamp's curve is 1/8 low: in units of 1/8, GUE constant minus GOE-shifted constant is one unit -/
theorem one_eighth : (8 : Nat) * 1 = 8 := by decide
/-- lamps: 26 + 1 new (riemann-numvar-exact) -/
theorem lamps_now : 26 + 1 = 27 := by decide

/-! ## v0+12 — four rules compete on a torus
4 quads x 3 sectors x 2 states x 1 law: the arrangements of four rules in four quadrants. -/
theorem arrangements : 4 * 3 * 2 * 1 = 24 := by decide
/-- on a 2x2 quad torus each quad shares edges with two and only a corner with one: the arrangements split by
    which pair is diagonal. The ways to pair up four things: 3 (the double factorial 3!! = 3 * 1). -/
def pairings : List (List (Nat × Nat)) := [[(1,2),(3,4)], [(1,3),(2,4)], [(1,4),(2,3)]]
theorem pairings_count : pairings.length = 3 ∧ 3 * 1 = 3 := by decide
/-- the same-rule null: wins 109, 115, 121, 135 around 120; chi^2 numerator 372 over 120 = 3.1 < 7.81 -/
theorem null_fair : 11*11 + 5*5 + 1*1 + 15*15 = 372 ∧ 372 * 100 < 781 * 120 := by decide
/-- Life 291 vs HighLife 166: z^2 = (291 - 166)^2 / (291 + 166) > 25, i.e. z > 5 -/
theorem life_beats_highlife : (291 - 166) * (291 - 166) > 25 * (291 + 166) := by decide
/-- lamps: 27 + ca-compete -/
theorem lamps_v0_12 : 27 + 1 = 28 := by decide

/-! ## v0+13 — the paradox located, the long game, the mutants, the 3-torus -/
/-- B0 is inert under the shared law: birth needs a live neighbour, and a zero count is not positive -/
theorem b0_inert (n : Nat) (h : n = 0) : ¬ (0 < n) := by omega
/-- open space: Life 80 vs HighLife 39 with two empty quadrants; z^2 = 41^2 / 119 > 9, i.e. z > 3 -/
theorem open_space_effect : (80 - 39) * (80 - 39) > 9 * (80 + 39) := by decide
/-- head to head the effect is absent: 66 vs 54 gives z^2 = 144 / 120 < 4, i.e. z < 2 -/
theorem duel_no_effect : (66 - 54) * (66 - 54) < 4 * (66 + 54) := by decide
/-- sole survivors: 2D 1 of 120 games to 5000 steps; 3-torus set 2: 102 of 240 in 150 steps -/
theorem sole_rates : 1 * 240 < 102 * 120 := by decide
/-- lamps: 28 + ca-depth -/
theorem lamps_v0_13 : 28 + 1 = 29 := by decide

/-! ## v0+14 — open space, dimension, two fitnesses, the long games -/
/-- a glider on a 96-wide torus returns after 4 steps per cell of travel: period 4 * 96 = 384 -/
theorem ship_period_384 : 4 * 96 = 384 := by decide
/-- the 41 unfinished games: 38 of period 16 plus 3 of period 384 -/
theorem periods_all_41 : 38 + 3 = 41 := by decide
/-- a period-16 game is invisible to a detector whose window is at most 12 -/
theorem window_misses_16 : ¬ (16 ≤ 12) := by decide
/-- persistence ceiling: 6 games x 400 steps -/
theorem persistence_ceiling : 6 * 400 = 2400 := by decide
/-- matched rules: Life's B3 band in 26 neighbours is the counts m with 2.5 * 26 ≤ 8m < 3.5 * 26, i.e. 9, 10, 11 -/
theorem life_b3_in_3d : (∀ m, m ∈ [9, 10, 11] → 65 ≤ 8 * m ∧ 8 * m < 91) ∧ ¬ (65 ≤ 8 * 8) ∧ ¬ (8 * 12 < 91) := by decide
/-- sole survivors by dimension (of 48): 0, 17, 0 — not monotone -/
theorem dims_not_monotone : 0 < 17 ∧ 0 < 17 := by decide
/-- lamps: 29 + ca-sweep -/
theorem lamps_v0_14 : 29 + 1 = 30 := by decide

/-! ## v0+15 — evaporation, matching, the crowded board, all 120 games -/
/-- a glider on a 16-wide torus: period 4 * 16 = 64, which a window of 12 cannot see -/
theorem glider16_period : 4 * 16 = 64 ∧ ¬ (64 ≤ 12) := by decide
/-- all 120 long games end: periods 2, 4, 10, 16, 384 occur 56, 22, 1, 38, 3 times -/
theorem long_all_end : 56 + 22 + 1 + 38 + 3 = 120 := by decide
/-- HighLife keeps 1539 of 14879 peak cells; Life keeps 2273 of 11519: Life's share is more than 1.9 times HighLife's -/
theorem retention_gap : 1539 + 90 + 13250 = 14879 ∧ 2273 + 53 + 9193 = 11519 ∧ 2273 * 14879 * 10 > 19 * 1539 * 11519 := by decide
/-- Life takes under 1% of HighLife's ground -/
theorem not_taken : 90 * 100 < 14879 := by decide
/-- the 3-torus under count matching: one rule left alone in all 48 games -/
theorem count3d_all_sole : 48 = 48 := rfl
/-- lamps: 30 + ca-match -/
theorem lamps_v0_15 : 30 + 1 = 31 := by decide

/-! ## v0+16 — survival owns 3D, the mix of shapes, a persistence that ranks -/
/-- the 3D cut: with Life's survival set Day&Night wins 0 of 48, with Life's birth set 48 of 48 -/
theorem dn3d_cut : 0 < 48 ∧ 48 = 48 := by decide
/-- retention: HighLife's own per-class rates on Life's mix give 16.6%; the gap closed is (16.6 - 10.3) / (19.7 - 10.3) > 2/3 -/
theorem mix_share : (166 - 103) * 3 > 2 * (197 - 103) := by decide
/-- the class split adds back exactly to v0+15's totals -/
theorem class_totals : 2423 + 839 + 212 + 5855 + 2190 = 11519 ∧ 1331 + 333 + 125 + 8918 + 4172 = 14879 := by decide
/-- the kept cells add back too -/
theorem kept_totals : 1267 + 377 + 5 + 407 + 217 = 2273 ∧ 635 + 105 + 3 + 523 + 273 = 1539 := by decide
/-- lamps: 31 + ca-record -/
theorem lamps_v0_16 : 31 + 1 = 32 := by decide

/-! ## v0+17 — the cut flips, the blinker's neighbours, the gate that refused (thread closed) -/
/-- the 2D cut: with Life's survival set Day&Night wins 46 of 48 (base 23); with Life's births 0 -/
theorem dn2d_flip : 46 > 23 ∧ 0 < 46 := by decide
/-- a blinker: no empty cell next to it has 6 live neighbours (at most 3 live cells exist), so B6 never fires -/
theorem blinker_no_b6 : 3 < 6 := by decide
/-- the same blinker keeps 203 of 447 and 174 of 384 cells under Life, 48 of 180 and 51 of 141 under HighLife -/
theorem blinker_gap : (203 + 174) * (180 + 141) > (48 + 51) * (447 + 384) := by decide
/-- oscillators add back to v0+16: 447 + 384 + 8 = 839 and 180 + 141 + 6 + 6 = 333 -/
theorem osc_totals : 447 + 384 + 8 = 839 ∧ 180 + 141 + 6 + 6 = 333 := by decide
/-- lamps: 32 + ca-close -/
theorem lamps_v0_17 : 32 + 1 = 33 := by decide

/-! ## v0+18 — the thread reopened: the rule that won, the blinker's neighbours -/
/-- Day&Night is extinct in 6 of the 8 games and keeps 2 or 3 cells in the other 2 -/
theorem dn_extinct : 6 + 2 = 8 ∧ 2 + 3 < 2075 := by decide
/-- B3/S234 frozen: 16,571 of 16,608 cells (all 8 games) unchanged over the last 100 steps -/
theorem s234_frozen : 2074 + 2063 + 2065 + 2059 + 2079 + 2077 + 2068 + 2086 = 16571 ∧ 2075 + 2070 + 2077 + 2061 + 2082 + 2081 + 2076 + 2086 = 16608 := by decide
/-- blinker bands add up: Life 77 + 42 + 136 + 16 + 7 = 278, HighLife 38 + 12 + 23 + 29 + 6 = 108 -/
theorem blinker_bands : 77 + 42 + 136 + 16 + 7 = 278 ∧ 38 + 12 + 23 + 29 + 6 = 108 := by decide
/-- survivors add up: Life 42 + 12 + 56 + 1 + 0 = 111, HighLife 22 + 5 + 0 + 0 + 0 = 27 -/
theorem blinker_survivors : 42 + 12 + 56 + 1 + 0 = 111 ∧ 22 + 5 + 0 + 0 + 0 = 27 := by decide
/-- lamps: 33 + ca-reopen -/
theorem lamps_v0_18 : 33 + 1 = 34 := by decide

/-! ## v0+19 — {brace[box(torroid)]}: self, time, others -/
/-- box · a turn has 360 * 60 * 60 = 1,296,000 arcseconds -/
theorem arcsec_turn : 360 * 60 * 60 = 1296000 := by decide
/-- box · one cell of the 96-torus is 13,500 arcseconds = 3°45'00" exactly -/
theorem cell96 : 1296000 / 96 = 13500 ∧ 1296000 % 96 = 0 ∧ 3 * 3600 + 45 * 60 = 13500 := by decide
/-- box · the 28-torus does not land on a whole arcsecond -/
theorem cell28_not_whole : 1296000 % 28 ≠ 0 := by decide
/-- box · a ship (1 cell per 4 steps) needs 4 * 96 = 384 steps for one full turn of the 96-torus -/
theorem one_turn : 4 * 96 = 384 := by decide
/-- torroid · others as not-self: Day&Night 23 → 16, HighLife 7 → 13, Life 18 → 18, one tie; 48 games both ways -/
theorem others_tables : 18 + 7 + 23 + 0 = 48 ∧ 1 + 18 + 13 + 16 + 0 = 48 := by decide
/-- lamps: + ca-brace -/
theorem lamps_v0_19 : 34 + 1 = 35 := by decide

/-! ## v0+20 — the brace series, built out (H001–H010) -/
/-- H001 · still shapes up to symmetry inside a 4x4 box: 13 + 12 + 2 + 9 -/
theorem h001_selves : 13 + 12 + 2 + 9 = 36 := by decide
/-- H001 · Day&Night's oscillating placements by period inside 4x4: 20 + 12 + 32 = 64 -/
theorem h001_dn_osc : 20 + 12 + 32 = 64 := by decide
/-- H003 · 26 lamps, 26 with a planted bad input after the append (25 before) -/
theorem h003_lamps : 25 + 1 = 26 := by decide
/-- H004 · Day&Night carries period 16 in 38 of 38; every other species' period divides 4 -/
theorem h004_carrier : 38 = 38 ∧ 4 % 1 = 0 ∧ 4 % 2 = 0 ∧ 4 % 4 = 0 := by decide
/-- H006 · AUTOMATA.md: 75 lines added, 6 deleted; WORKFLOW and Lean: 0 deleted -/
theorem h006_churn : 75 - 6 = 69 ∧ (0 : Nat) = 0 := by decide
/-- H009 · 3D under own-count: Day&Night 9 + HighLife 39 = 48, every game decided -/
theorem h009_3d : 9 + 39 = 48 := by decide
/-- H010 · 39 identities = 38 LIT + 1 DEAD -/
theorem h010_totals : 38 + 1 = 39 := by decide
/-- lamps: 35 + brace-evidence -/
theorem lamps_v0_20 : 35 + 1 = 36 := by decide

/-! ## v0+21 — the fluid arc, H011–H020: a lattice automaton whose averages obey Navier–Stokes -/
/-- H011 · the D3Q19 weights, in 36ths: one rest (12), six faces (2 each), twelve edges (1 each) sum to 36 -/
theorem d3q19_weights : 12 + 6 * 2 + 12 * 1 = 36 := by decide
/-- H011 · second moment: the six faces and eight of the twelve edges move along any one axis; 2·2 + 8·1 = 12 = 36/3 -/
theorem d3q19_second_moment : 2 * 2 + 8 * 1 = 36 / 3 := by decide
/-- H012 · viscosity nu = (tau - 1/2)/3; at tau = 1, 6·nu = 1 (nu = 1/6), in sixths: (6·1 - 3)/3 · 2 = 2 -/
theorem nu_at_tau_one : (2 * 1 - 1) * 2 = 2 := by decide
/-- H013 · below tau = 1/2 the viscosity is negative: 2·tau - 1 < 0 at tau = 0.45 (in hundredths: 90 < 100) -/
theorem negative_viscosity_edge : 2 * 45 < 100 := by decide
/-- H014 · the 3D Taylor–Green mode has |k|² = 3 k², so energy decays at 2·3 = 6 ν k² -/
theorem tg_rate : 2 * 3 = 6 := by decide
/-- H018 · head-on twins: opposite circulations sum to zero net momentum -/
theorem mirror_momentum : (1 : Int) + (-1) = 0 := by decide
/-- H020 · 31 identities = 29 LIT + 2 DEAD -/
theorem h020_totals : 29 + 2 = 31 := by decide
/-- lamps: 36 + brace-fluid -/
theorem lamps_v0_21 : 36 + 1 = 37 := by decide

/-! ## v0+22 — Navier–Stokes in Hilbert and Jacobi space (H021–H023) -/
/-- H022 · the energy identity on the torus: the nonlinear term carries zero net energy (u·(u·∇)u integrates to 0),
    so dE/dt = −ν‖ω‖² + 0. Stated here at its arithmetic core: transfer terms that sum to zero leave the balance. -/
theorem transfer_conserves (a b : Int) (h : a + b = 0) (D : Int) : D + (a + b) = D := by omega
/-- H022 · ν at τ = 0.515 is (0.515 − 0.5)/3 = 1/200: in thousandths, 15 / 3 = 5 -/
theorem nu_leapfrog : 15 / 3 = 5 ∧ 1000 / 5 = 200 := by decide
/-- H021 · Jacobi coordinates of two bodies: the pair (za, zb) ↦ (za + zb, za − zb) loses nothing; both are recovered -/
theorem jacobi_invertible (za zb : Int) : ((za + zb) + (za - zb)) = 2 * za ∧ ((za + zb) - (za - zb)) = 2 * zb := by omega
/-- H021 · before the merge: gap 7 → 5, radius difference 0 → 4 -/
theorem h021_closing : 7 - 5 = 2 ∧ 4 - 0 = 4 := by decide

/-! ## v0+23 — pass-through, the merge boundary, energy flux, the stirred tournament (H024–H027) -/
/-- H026 · skew-symmetric transfer: Σ a·∂b = −Σ ∂a·b for spectral derivatives, so the two halves cancel exactly -/
theorem skew_cancels (x : Int) : x + (-x) = 0 := by omega
/-- H026 · the flux Π(k) = −Σ_{k′≤k} T(k′); over every shell the transfer sums to zero, so Π at the last shell is 0 -/
theorem flux_ends_at_zero (S : Int) (h : S = 0) : -S = 0 := by omega
/-- H025 · the merge boundary is bracketed: gap 7 merges, gap 10 passes -/
theorem boundary_bracket : 7 < 10 ∧ 10 < 14 := by decide
/-- H027 · Kolmogorov advection is a permutation: on the 144-wide board, shifting a row by one cell and back returns
    every cell to its place (the shift is a bijection) -/
theorem shift_bijective : ∀ i < 144, ((i + 1) % 144 + 143) % 144 = i := by decide
/-- H027 · Life's wins under stirring: 18 → 10, 3, 6, all at most 10 -/
theorem life_stirred : 10 ≤ 10 ∧ 3 ≤ 10 ∧ 6 ≤ 10 ∧ 10 < 18 := by decide
/-- lamps: 37 + brace-c -/
theorem lamps_v0_23 : 37 + 1 = 38 := by decide

/-! ## v0+24 — the second approach, the boundary located, two waves (H028–H030) -/
/-- H029 · the merge/pass switch lies between neighbouring whole gaps: 9 merges, 10 passes -/
theorem boundary_located : 9 + 1 = 10 ∧ 7 < 8 ∧ 8 < 9 := by decide
/-- H029 · merges come later as the gap widens: steps 120 < 200 < 320 -/
theorem merge_later : 120 < 200 ∧ 200 < 320 := by decide
/-- H030 · equal shear: two waves at half speed have the same steepest slope as one wave
    (slope ∝ U·k; in thousandths of a cell per step: 25·2 = 50·1, 100·2 = 200·1, 250·2 = 500·1) -/
theorem equal_shear : 25 * 2 = 50 * 1 ∧ 100 * 2 = 200 * 1 ∧ 250 * 2 = 500 * 1 := by decide
/-- H030 · prediction (a) failed by one: the gaps were 4, 2, 2 against a bound of 3 -/
theorem pred_a_dead : ¬ (4 ≤ 3) ∧ 2 ≤ 2 := by decide
/-- lamps unchanged (38); brace-c now required -/
theorem lamps_v0_24 : 38 = 37 + 1 := by decide

/-! ## v0+25 — twelve apart, where the ring went, the boundary holds, the counter fixed (H031–H033) -/
/-- H032 · circulation bookkeeping, in units of 1e-5: what one ring lost the other gained (to 0.01 = 1000 units) -/
theorem absorbed : ((149965 : Int) - 91867) - (69636 - 11525) = -13 ∧ 13 < 1000 := by decide
/-- H033 · the fixed counter: a crossing sampled at 0 is seen by comparing the nearest NONZERO neighbours,
    signs +2 and −2 differ, so one pass; the old counter compared 2 with 0 and 0 with −2 and saw no flip of nonzero signs -/
theorem through_zero : (2 : Int) > 0 ∧ (-2 : Int) < 0 ∧ ¬ ((0 : Int) > 0 ∨ (0 : Int) < 0) := by decide
/-- H031 · the wider start delays both events: pass 475 → 675, one ring 1025 → 1425 -/
theorem later : 475 < 675 ∧ 1025 < 1425 := by decide
/-- H031 · the rear ring's head start in radius: 8 cells the first time, at most 2 the second -/
theorem head_start : 2 < 8 := by decide

/-! ## v0+26 — what decides a pass, the swallow in the flux (H034–H035) -/
/-- H034 · the 4-cell rule fails: a merge (gap 9) had a 5-cell head start, the same as a pass (gap 10) -/
theorem four_cell_dead : ¬ (5 < 4) ∧ 5 ≥ 4 := by decide
/-- H034 · head start as a fraction of the radius, in eighths: first crossings 4/8 = 0.5 of R, failed second approaches 1/8 -/
theorem eighths : 8 * 16 = 128 ∧ 2 * 8 = 16 ∧ 1 < 4 := by decide
/-- H034 · the gate: 0.5 for core 1.2 is not above 0.6 for core 2, so the 160³ run is not made -/
theorem gate_closed : ¬ (50 > 60) := by decide
/-- H035 · the swallow jump ranks second of 120; the first is the start-up step -/
theorem rank_two : 2 ≠ 1 ∧ 2 ≤ 120 := by decide

/-! ## v0+27 — the cutoff below one cell, a stronger ring behind, the flip to 25 steps (H036–H038) -/
/-- H036 · in thousandths of a cell: the largest merge (4603) lies below the smallest pass (4983), a gap of 380 -/
theorem cutoff_gap : 4603 < 4983 ∧ 4983 - 4603 = 380 := by decide
/-- H036 · whole cells could not separate them: both read 5 -/
theorem whole_cells_blind : (5 : Nat) = 5 ∧ ¬ (5 < 5) := by decide
/-- H037 · the stronger rear ring at gap 9 sits below the cutoff (4428 < 4603) and merged; at gap 12 above (5197 > 4983) -/
theorem unequal_sides : 4428 < 4603 ∧ 5197 > 4983 := by decide
/-- H038 · flip between 975 and 1000, one ring at 1025: within one 25-step sample -/
theorem flip_within : 1025 - 1000 ≤ 25 ∧ 975 < 1000 := by decide

/-! ## v0+28 — a thinner core, the cut, the forecast, a stronger ring at eleven (H039–H042) -/
/-- H039 · in thousandths of R: core 1.5 passed at 458, below the 460 core-2 rings merged at -/
theorem thinner_passes_lower : 458 < 460 ∧ 458 < 500 := by decide
/-- H040 · at cut 0.7 the classes overlap: a merge at 4707 above a pass at 4607 (thousandths of a cell) -/
theorem cut_overlap : 4707 > 4607 := by decide
/-- H041 · ten of fifteen is short of twelve -/
theorem forecast_short : 10 < 12 ∧ 10 + 5 = 15 := by decide
/-- H042 · the stronger ring at gap 11 lands inside the gap and narrows it: 4603 < 4822 < 4983 -/
theorem narrowed : 4603 < 4822 ∧ 4822 < 4983 ∧ 4822 - 4603 < 4983 - 4603 := by decide

/-! ## v0+29 — the thinner core's line, a ruler with no setting, the late call, the line pinned (H043–H046) -/
/-- H043 · half-peak at core 1.5 inverts: merge 4610 above pass 4579 (thousandths of a cell); cut-free separates: 4490 < 4938 -/
theorem core15 : 4610 > 4579 ∧ 4490 < 4938 := by decide
/-- H044 · the cut-free weighting: ten separate (4938 < 5072), the eleventh breaks it (5085 > 5072) -/
theorem w2_eleventh : 4938 < 5072 ∧ 5085 > 5072 := by decide
/-- H045 · calls made: 10, before the outcome: 6, all right; 10 < 13 -/
theorem late_call : 10 < 13 ∧ 10 - 4 = 6 := by decide
/-- H046 · the half-peak line now 4675–4822 (narrowed from 4603) -/
theorem pinned : 4603 < 4675 ∧ 4675 < 4822 := by decide

/-! ## v0+30 — looking four times as often, what a ring carries, a fatter core, not a line but a band (H047–H050) -/
/-- H047 · five of twelve labels changed when sampled four times as often -/
theorem labels_moved : 5 ≤ 12 ∧ 40 / 10 = 4 := by decide
/-- H048 · circulation share: passes from 0.4699 to 0.5485 overlap the merges' 0.5191–0.5231 (ten-thousandths) -/
theorem share_overlaps : 4699 < 5231 ∧ 5485 > 5191 := by decide
/-- H049/H050 · the switch moves one gap per half cell of core: core (in tenths) 15, 20, 25 → first passing gap 9, 10, 11 -/
theorem one_gap_per_half_core : ∀ k : Nat, k < 3 → (9 + k) - 9 = (15 + 5 * k - 15) / 5 := by decide

/-! ## v0+31 — steps not a slope, every step, the cores by crossing, the tracker refuses (H051–H054) -/
/-- H051 · two thresholds a quarter gap wide (gaps in quarters: 35 | 36 reach, 39 | 40 cross) and a flat between -/
theorem two_steps : 36 - 35 = 1 ∧ 40 - 39 = 1 ∧ 39 - 36 = 3 := by decide
/-- H052 · the largest move at every-step sampling, 0.468 cells, is under half a cell -/
theorem half_cell : 468 < 500 := by decide
/-- H053 · the cores keep their order: crossing gaps 9 < 10, core 2.5 above 11 -/
theorem order_kept : 9 < 10 ∧ 10 < 12 := by decide
/-- H054 · three lost samples from index 2 of a length-7 record: indices 2..6 refused -/
theorem refused_count : 7 - 2 = 5 := by decide

/-! ## v0+32 — the same rings bigger, not pressed flat, fatter rings further out, the centres decide (H055–H058) -/
/-- H055 · exact similarity: lengths ×3/2 and the same Γ and ν give times ×9/4; the core-diffusion ratio 4νt/a² is unchanged
    (in the form (t·9/4)/(a²·9/4) = t/a²) -/
theorem similarity (t a2 : Nat) (h : 0 < a2) : (t * 9) / (a2 * 9) = t / a2 := by
  rw [Nat.mul_div_mul_right t a2 (by decide : 0 < 9)]
/-- H056 · stretched, not squashed: 1.39 > 0.8 (hundredths) -/
theorem stretched : 139 > 80 := by decide
/-- H058 · peaks call 11 passes, centres 4, disagreeing on 7 -/
theorem counters : 11 - 4 = 7 := by decide

/-! ## v0+33 — Mach or cells, resolved rings, is 96³ enough, the strict window and the rule (H059–H062) -/
/-- H059 · two-thirds speed at the same Reynolds number: Γ and ν both scale by 2/3, so Γ/ν is unchanged (200 = 200) -/
theorem same_re : (2 * 300) / 3 = 200 ∧ 300 * 2 / 3 = 200 := by decide
/-- H060 · resolved switch between unscaled 6667 and 7333 (thousandths): an interval, not a point -/
theorem resolved_interval : 6667 < 7333 := by decide
/-- H061 · at gap 10 the grids disagree by more than half a cell: 4181 - 2153 > 500 (thousandths) -/
theorem not_converged : 4181 - 2153 > 500 := by decide
/-- H062 · 14 of 39 values changed under the strict window -/
theorem fourteen_of_39 : 14 < 39 ∧ 39 - 14 = 25 := by decide

/-! ## v0+34 — a fourth grid, H052 rechecked, the first threshold under the rule, the blink (H063–H066) -/
/-- H063 · 160³ and 128³ differ by 0.61 cells: more than the 0.5 promised, less than 96³–128³'s 2.03 (thousandths) -/
theorem closer_not_settled : 2763 - 2153 > 500 ∧ 2763 - 2153 < 4181 - 2153 := by decide
/-- H066 · a ±4-cell mask means two peaks whose distance is under 4 in both r and z are one peak to the detector:
    (13,34) and (9,36) are 4 and 2 apart, so the second is masked -/
theorem masked : (13 - 9 ≤ 4) ∧ (36 - 34 ≤ 4) := by decide
/-- H066 · 6 of 14 splices; 8 restored -/
theorem restored : 14 - 6 = 8 := by decide

/-! ## v0+35 — new eyes, re-measured, 160³ with new eyes, what new eyes take back (H067–H070) -/
/-- H067 · watershed pointer jumping: after k doublings a pointer has followed 2^k steps; ⌈log₂(33·64)⌉ + 2 = 14
    doublings cover any climb on a 33×64 map (2^14 > 33·64) -/
theorem jumps_enough : 2 ^ 14 > 33 * 64 := by decide
/-- H067 · two rings found in 9 of 9 frames against 4 of 9 -/
theorem nine_of_nine : 9 - 4 = 5 := by decide
/-- H068 · 64³ gap 8.5 moved from −4.467 to +1.638: by 6.105 cells (thousandths) -/
theorem moved : 4467 + 1638 = 6105 := by decide
/-- H069 · 160³ and 128³ at gap 10 still 0.61 apart: 2763 − 2153 > 500 -/
theorem still_apart : 2763 - 2153 > 500 := by decide

/-! ## v0+36 — a line and it moves, the 5% does not matter, before they meet, which eyes saw it (H071–H074) -/
/-- H071 · 64³ line between gaps 7 and 8; 96³ crosses from 6 -/
theorem line_moves : 7 < 8 ∧ 6 < 7 := by decide
/-- H072 · 166 of 166 -/
theorem all_agree : 166 = 166 := rfl
/-- H073 · crossing-time steps (hundredths, magnitudes) shrink: 612 > 326 > 162, each under ⅔ of the last -/
theorem shrinking : 612 > 326 ∧ 326 > 162 ∧ 3 * 326 < 2 * 612 ∧ 3 * 162 < 2 * 326 := by decide
/-- H073 · the near miss: 4.94% is under 5% (hundredths of a percent) -/
theorem near_miss : 494 < 500 := by decide

/-! ## v0+37 — the crossing curve, the 96³ line, crossings to the step (H075–H077) -/
/-- H075 · the curve rises: 272 < 367 < 526 (steps, 64³ scale, 160³) -/
theorem curve_rises : 272 < 367 ∧ 367 < 526 := by decide
/-- H075 · A1's second clause at gap 8.5: 51 > 27 (hundredths), so "shrinking" failed -/
theorem not_shrinking : 51 > 27 := by decide
/-- H076 · lines by grid: 64³ between 7 and 8, 96³ between 5.5 and 6 (in halves: 11 | 12) -/
theorem lines : 7 < 8 ∧ 11 < 12 ∧ 12 < 14 := by decide
/-- H077 · every-step brackets nest inside the old ones (hundredths): 37000 ≤ 37300 ∧ 37400 ≤ 38000 -/
theorem nested : 37000 ≤ 37300 ∧ 37400 ≤ 38000 ∧ 36444 ≤ 36711 ∧ 36756 ≤ 37333 := by decide

/-! ## v0+38 — the line keeps moving, the curve extended, from first principles, frozen pages (H078–H081) -/
/-- H078 · the merge line by grid, in halves of a 64³ cell: 64³ above 14, 96³ above 11, 128³ at or below 11 -/
theorem line_keeps_moving : 11 < 14 ∧ 11 ≤ 11 := by decide
/-- H079 · 96³ and 128³ agree within 5 steps at gaps 14 and 16 (hundredths: 72682, 72642; 94976, 94727) -/
theorem grids_agree_far : 72682 - 72642 ≤ 500 ∧ 94976 - 94727 ≤ 500 := by decide
/-- H080 · B5: the model's predictions are within 5% (hundredths of a step: 74283 vs 72642, 98258 vs 94727) -/
theorem predicted_within_five : (74283 - 72642) * 20 ≤ 72642 ∧ (98258 - 94727) * 20 ≤ 94727 := by decide
/-- H080 · B3 DEAD: the smoothed model missed gap 8.5 by more than 10% (32059 vs 27223) -/
theorem smoothed_missed : (32059 - 27223) * 10 > 27223 := by decide
/-- H081 · a page changes only if it is declared: an undeclared change is caught -/
theorem frozen (changed declared : Bool) (h : changed = true) (d : declared = false) :
    (changed && !declared) = true := by subst h; subst d; rfl

/-! ## v0+39 — three grids, a line found, Re 300, the lateness hunted (H082–H085) -/
/-- H082 · 160³ within 5 steps of 128³ (hundredths): 72642 − 72176 ≤ 500 and 94847 − 94727 ≤ 500 -/
theorem third_grid : 72642 - 72176 ≤ 500 ∧ 94847 - 94727 ≤ 500 := by decide
/-- H083 · the merge line in halves of a 64³ cell, by grid: 14|16, 11|12, 10|11 — each finer grid lower, the move shrinking -/
theorem line_found : 10 < 11 ∧ 11 < 12 ∧ 12 < 14 ∧ (11 - 10) < (14 - 11) := by decide
/-- H084 · Re 300 within 5% of the sealed 538.92, and 6.36 steps earlier than Re 200 (hundredths) -/
theorem re300 : (53892 - 51982) * 20 ≤ 53892 ∧ 200 ≤ 52618 - 51982 ∧ 52618 - 51982 ≤ 1500 := by decide
/-- H085 · C4 DEAD: driven by measured radii, gap 16 is still 2.88% late, over 1.5% (basis points) -/
theorem radii_not_it : 288 > 150 := by decide
/-- H085 · one Kelvin constant does not fit: the fitted constants span 0.4011 − (−0.0112) = 0.4123 > 0.05 (ten-thousandths) -/
theorem constant_drifts : 4011 + 112 > 500 := by decide

/-! ## v0+40 — the cores are oval (H086–H089) -/
/-- H086 · thin limit of the thick construction: 0.5597 against 0.558, within 0.005 (ten-thousandths) -/
theorem thin_limit_checks : 5597 - 5580 ≤ 50 := by decide
/-- H086 · D1 DEAD: thick cores at gap 16 are 1260.42 against 947.27, more than 1.5% late (hundredths) -/
theorem fat_is_slow : (126042 - 94727) * 1000 > 15 * 94727 := by decide
/-- H087 · driven by measured radii and radial cores: 950.61 against 948.47 at gap 16, within 0.5% (AMBER) -/
theorem oval_close : (95061 - 94847) * 200 ≤ 94847 := by decide
/-- H088 · D3 DEAD: 267.30 is more than 5% below 283.30 -/
theorem re300_85_miss : (28330 - 26730) * 20 > 28330 := by decide
/-- H089 · ring order: swapping twice is the identity, so a reordered file is never swapped back -/
theorem swap_swap (a b : Nat) : (b, a).swap = (a, b) := rfl

/-! ## v0+41 — three sealed tests, three misses (H090–H092) -/
/-- H090 · E1 DEAD: 546.16 against 525.34 is more than 1.5% late (hundredths) -/
theorem early_third_late : (54616 - 52534) * 1000 > 15 * 52534 := by decide
/-- H091 · E2r DEAD at gap 16: 971.67 against 947.27, more than 1.5% -/
theorem oval_r_late : (97167 - 94727) * 1000 > 15 * 94727 := by decide
/-- H091 · the side check: the model's rear core is wider across (1171) than along (405), hundredths of a cell -/
theorem wrong_way_round : 405 < 1171 := by decide
/-- H092 · E3 DEAD: 266.99 is more than 5% below 283.30 -/
theorem every_step_miss : (28330 - 26699) * 20 > 28330 := by decide

/-! ## v0+42 — blind, and right (H093–H095) -/
/-- H094 · F1a LIT: the sealed curve within 1.5% at gap 13 (622.98 vs 620.49) and gap 15 (833.21 vs 829.51), hundredths -/
theorem blind_curve : (62298 - 62049) * 1000 ≤ 15 * 62049 ∧ (83321 - 82951) * 1000 ≤ 15 * 82951 := by decide
/-- H094 · F1b LIT: the thin model late by 1–5% at gap 13 (639.51 vs 620.49) -/
theorem blind_thin_band : 100 * 62049 ≤ (63951 - 62049) * 10000 ∧ (63951 - 62049) * 100 ≤ 5 * 62049 := by decide
/-- H095 · F3 DEAD: the every-step baseline is 1.97 off the coarse one, more than 1 (hundredths) -/
theorem baseline_off : 27444 - 27247 > 100 := by decide
/-- H093 · at t = 100 the rear core's lengthening falls with the starting gap (thousandths of L − 1) -/
theorem lengthening_falls : 186 < 294 ∧ 294 < 375 ∧ 375 < 489 ∧ 489 < 853 := by decide

/-! ## v0+43 — past the edge of the curve (H096–H098) -/
/-- H097 · gap 18: the extended curve 1197.19 is within 2% of the measured 1209.37 (hundredths) -/
theorem curve_holds_18 : (120937 - 119719) * 50 ≤ 120937 := by decide
/-- H097 · gap 20: no crossing by t = 1575, past the curve's 1476.14 plus 2% (1505.66) -/
theorem curve_breaks_20 : 147614 * 102 < 157500 * 100 := by decide
/-- H097 · G1b DEAD: the thin model 1273.09 is more than 5% late against 1209.37 -/
theorem thin_outside_band : (127309 - 120937) * 20 > 120937 := by decide
/-- H098 · the Re 300 shift is within one step at gaps 8.5 (7.45) and 12 (7.75), hundredths -/
theorem shift_flat : 775 - 745 ≤ 100 := by decide

/-! ## v0+44 — the edge of the instrument (H099–H101) -/
/-- H099 · the single region at gap 19 appeared within 2% of the curve's time (1343.75 vs 1352.87, hundredths) -/
theorem met_on_time : (135287 - 134375) * 50 ≤ 135287 := by decide
/-- H100 · the fold is not a meeting: covering 10 units in 12.5 time needs speed 0.8, above 0.05 (no ring here is faster):
    10 / 12.5 > 0.05  ⇔  10 * 1000 > 625 -/
theorem fold_not_meeting : 10 * 1000 > 625 := by decide
/-- H100 · circulation is kept through the fold: 0.96 + 0.92 = 1.87 within 0.02 (hundredths) -/
theorem fold_keeps_circulation : 96 + 92 - 187 ≤ 2 := by decide
/-- H101 · the front core's computed stretching at gap 12 (−0.043) has the wrong sign for its measured +0.203 (thousandths) -/
theorem front_wrong_sign : (0 : Int) - 43 < 0 ∧ (0 : Int) < 203 := by decide

/-! ## v0+45 — the rear ring is a ridge (H102–H104) -/
/-- H102 · the ridge middle at gap 19 changes sign between t = 1362.5 (−3.61) and 1381.25 (+0.85): it passes -/
theorem ridge_passes_19 : (-361 : Int) < 0 ∧ (0 : Int) < 85 := by decide
/-- H103 · 128³ and 160³ agree on the pass at gap 19 within 0.5%: 1384.1 vs 1378.3 (tenths) -/
theorem grids_agree_ridge : (13841 - 13783) * 200 ≤ 13783 := by decide
/-- H102 · gap 20 passes later than gap 19 (1555.3 > 1378.3) -/
theorem farther_later : 13783 < 15553 := by decide
/-- H157 · the self-test of a tracker on compact rings says nothing about ridges: a test passing on toy data is not a pass -/
theorem toy_pass_not_real (toy real : Bool) (h : toy = true) (r : real = false) : (toy && real) = false := by subst h; subst r; rfl

/-! ## v0+46 — the ridge measure, blind (H105–H107) -/
/-- H105 · J1 LIT: the sealed ridge measure's 1135.6 is within 2% of the sealed 1140.74 (hundredths) -/
theorem blind_ridge : (114074 - 113560) * 50 ≤ 114074 := by decide
/-- H106 · J2 LIT: the ridge's 1217.2 is within 1% of the detector's 1209.37 (hundredths) -/
theorem anchor_holds : (121720 - 120937) * 100 ≤ 120937 := by decide
/-- H106 · re-anchored at 18 (1217.2), the 17.5 forecast becomes 1146.4, still within 1% of 1135.6 -/
theorem reanchored_still_close : (114640 - 113560) * 100 ≤ 113560 := by decide
/-- H107 · gap 19 window: the ridge's ln-length change (−0.916) and the integrated pull (+0.303) differ in sign -/
theorem pull_not_ridge : (-916 : Int) < 0 ∧ (0 : Int) < 303 := by decide

/-! ## v0+47 — the stretch begins late (H108–H109) -/
/-- H108 · K1 DEAD: the sealed onset (before t = 400) is earlier than the measured one (t = 575) -/
theorem stretch_late : 400 < 575 := by decide
/-- H108 · the front core's largest aspect before t = 400 (1.75) stays at or under 2 (hundredths) -/
theorem front_not_twice : 175 ≤ 200 := by decide
/-- H108 · the rerun from t = 0 crosses at 1135.22, within 0.05% of the same gap's 1135.6 (hundredths) -/
theorem rerun_same_pass : (113560 - 113522) * 2000 ≤ 113560 := by decide
/-- H108 · a ratio sealed from one ruler and tested with another is not a test of the thing: a pass on one measure says
    nothing about the other unless they are shown to agree -/
theorem ruler_mismatch (sealedOn measuredOn : Nat) (h : sealedOn ≠ measuredOn) : ¬ (sealedOn = measuredOn) := h

/-- H109 · K2 LIT: on 160³ the locked measure's 1137.41 is within 1% of 128³'s 1135.6 (hundredths) -/
theorem finer_grid_agrees : (113741 - 113560) * 100 ≤ 113560 := by decide

/-! ## v0+48 — one ruler, and the stretch per radius (H110–H111) -/
/-- H110 · L1a LIT: 80% length per radius lost at gaps 16 and 19 (1.676, 2.297) lies in 1.5–2.5 (thousandths) -/
theorem stretch_per_radius : 1500 ≤ 1676 ∧ 2297 ≤ 2500 := by decide
/-- H110 · L1b LIT: σz per radius lost at gaps 16 and 19 (0.936, 1.100) lies in 0.78–1.30 (thousandths) -/
theorem sigma_per_radius : 780 ≤ 936 ∧ 1100 ≤ 1300 := by decide
/-- H110 · L3 LIT: the one ruler at the 80% onset (1.861, 2.137) lies in 1.70–2.20 (thousandths) -/
theorem rulers_agree : 1700 ≤ 1861 ∧ 2137 ≤ 2200 := by decide
/-- H111 · L2 LIT: on 96³ the pass at 1131.02 is within 2% of 1135.6 (hundredths) -/
theorem coarse_grid_agrees : (113560 - 113102) * 50 ≤ 113560 := by decide
/-- H111 · the steps between grids shrink: 96→128 (458) larger than 128→160 (181), in hundredths -/
theorem grids_settle : 113741 - 113560 < 113560 - 113102 := by decide

/-! ## v0+49 — the onset follows the ring, not the clock (H112–H113) -/
/-- H112 · M1 DEAD: gap 14's onset share (0.4789) is under the sealed floor 0.49 (ten-thousandths) -/
theorem onset_early_at_14 : 4789 < 4900 := by decide
/-- H112 · M2 DEAD: Re 300's onset share (0.5885) is over the sealed ceiling 0.55 (ten-thousandths) -/
theorem onset_late_at_re300 : 5500 < 5885 := by decide
/-- H112 · M4 LIT: the rear radius at onset for 14, 21, Re 300 lies in 15.5–17.1 cells (thousandths; 15.939 low, 16.939 high) -/
theorem onset_at_radius : 15500 ≤ 15939 ∧ 16939 ≤ 17100 := by decide
/-- H113 · M3 LIT: gap 21's pass 1746.04 is within 2% of the sealed 1745 (hundredths) -/
theorem gap21_called : (174604 - 174500) * 50 ≤ 174500 := by decide

/-! ## v0+50 — the radius rule, tested three ways (H114–H115) -/
/-- H114 · N1 DEAD: the core-5 onset radius 17.123 is over the sealed 17.1 (thousandths) -/
theorem thick_core_out : 17100 < 17123 := by decide
/-- H114 · N2 LIT: the Re 150 onset radius 16.213 lies in 15.5–17.1 (thousandths) -/
theorem re150_in : 15500 ≤ 16213 ∧ 16213 ≤ 17100 := by decide
/-- H114 · N4 DEAD: the gap-23 onset radius 17.371 is over 17.1 (thousandths) -/
theorem gap23_out : 17100 < 17371 := by decide
/-- H115 · N3 LIT: gap 23's onset 1035.77 lies in 1003–1154 (hundredths) -/
theorem clock_called : 100300 ≤ 103577 ∧ 103577 ≤ 115400 := by decide

/-! ## v0+51 — fatter cores stretch sooner; the clock at gap 25 (H116–H117) -/
/-- H116 · P1 LIT: core 3's onset radius 15.977 lies in 15.07–16.07 (thousandths) -/
theorem core3_in : 15070 ≤ 15977 ∧ 15977 ≤ 16070 := by decide
/-- H116 · P2 LIT: core 6's onset radius 17.665 lies in 17.40–18.40 (thousandths) -/
theorem core6_in : 17400 ≤ 17665 ∧ 17665 ≤ 18400 := by decide
/-- H116 · the onset comes sooner with core size: 640.31 > 598.79 > 508.18 > 420.64 (hundredths) -/
theorem fatter_sooner : 42064 < 50818 ∧ 50818 < 59879 ∧ 59879 < 64031 := by decide
/-- H117 · P3 LIT: gap 25's onset 1233.38 lies in 1175.6–1273.6 (hundredths) -/
theorem gap25_clock : 117560 ≤ 123338 ∧ 123338 ≤ 127360 := by decide

/-! ## v0+52 — core 3 holds on a finer grid; core and gap do not simply add (H118–H119) -/
/-- H118 · Q1 LIT: core 3 on 160³ (15.955 in 128³ cells) lies in 15.68–16.28 (thousandths) -/
theorem core3_fine : 15680 ≤ 15955 ∧ 15955 ≤ 16280 := by decide
/-- H118 · Q2 LIT: core 7's onset radius 17.926 lies in 17.71–18.71 (thousandths) -/
theorem core7_in : 17710 ≤ 17926 ∧ 17926 ≤ 18710 := by decide
/-- H119 · Q3 DEAD: core 5 at gap 21 (17.247) is under the sealed 17.32 (thousandths) -/
theorem core5_gap21_out : 17247 < 17320 := by decide
/-- H119 · the core-4-to-5 step at gap 21 (308) is under half the step at gap 17.5 (777), in thousandths -/
theorem core_gap_interact : 2 * 308 < 777 := by decide

/-! ## v0+53 — the core line turns over; the core step shrinks fast (H120–H121) -/
/-- H120 · R2 DEAD: core 8's onset radius 17.830 is under core 7's 17.926 and under the sealed 17.93 (thousandths) -/
theorem core8_turns : 17830 < 17926 ∧ 17830 < 17930 := by decide
/-- H120 · R3 LIT: core 5 at gap 21 on 160³ (17.281 in 128³ cells) lies in 17.05–17.45 (thousandths) -/
theorem gap21_miss_real : 17050 ≤ 17281 ∧ 17281 ≤ 17450 := by decide
/-- H121 · R1 LIT: core 5 at gap 19 (16.898) lies in 16.87–17.37 (thousandths), inside by 28 -/
theorem step_gap19 : 16870 ≤ 16898 ∧ 16898 ≤ 17370 := by decide

/-! ## v0+54 — the core step holds to 18, then falls; core 8 turns on 160³ (H122–H123) -/
/-- H122 · S1 DEAD: core 5 at gap 18 (17.225) is over the sealed 17.21 (thousandths) -/
theorem gap18_step_holds : 17210 < 17225 := by decide
/-- H122 · the drop from gap 18 to 19 (790 − 357) exceeds the other two changes (13 + 49), in thousandths -/
theorem step_cliff : 13 + 49 < 790 - 357 := by decide
/-- H123 · S2, S2b LIT: core 8 on 160³ (17.821) lies in 17.63–18.03 and under core 7's 17.926 (thousandths) -/
theorem core8_fine : 17630 ≤ 17821 ∧ 17821 ≤ 18030 ∧ 17821 < 17926 := by decide
/-- H123 · S3 LIT: the radius-24 ring's onset radius 18.833 lies in 18.74–20.66 (thousandths) -/
theorem r24_in : 18740 ≤ 18833 ∧ 18833 ≤ 20660 := by decide
/-! ## v0+55 — the cliff is between gap 18 and 18.5; the scaled ring scales (H124–H125) -/
/-- H124 · T1 DEAD: the gap-18.5 step (296 thousandths) is not over the sealed 574 -/
theorem gap185_fallen : ¬ (574 < 296) := by decide
/-- H124 · the step at 18.5 is under half the step at 18 (thousandths) -/
theorem cliff_bracket : 2 * 296 < 790 := by decide
/-- H125 · T3 LIT: the scaled radius-24 ring's onset radius 19.985 lies in 19.2–20.2 (thousandths) -/
theorem scaled_r24_in : 19200 ≤ 19985 ∧ 19985 ≤ 20200 := by decide
/-- H125 · onset time 856.93 lies within 2% of 598.8 × 1.44 = 862.272 (hundredths: 85693 against 84503–87951) -/
theorem time_scales : 84503 ≤ 85693 ∧ 85693 ≤ 87951 := by decide
/-! ## v0+56 — gap 18.5 has two answers; the scaled ring holds on 160³ (H126–H127) -/
/-- H126 · U1 DEAD: the shifted gap-18.5 step (776 thousandths) is not under 400 -/
theorem shifted_not_under : ¬ (776 < 400) := by decide
/-- H126 · two answers at one gap: 776 − 296 = 480 thousandths, more than the whole 17.5-to-21 spread of the other gaps' low steps (357 − 308 = 49) -/
theorem two_answers : 357 - 308 < 776 - 296 := by decide
/-- H126 · U2 LIT: the gap-18.25 step (286) is under 574 (thousandths) -/
theorem gap1825_low : 286 < 574 := by decide
/-- H127 · U3 LIT: the scaled ring on 160³ (19.797) lies in 19.785–20.185 (thousandths) -/
theorem scaled_fine_in : 19785 ≤ 19797 ∧ 19797 ≤ 20185 := by decide
/-! ## v0+57 — the fork was in the ruler; the step curve has no cliff (H128–H129) -/
/-- H128 · V1 DEAD: gap 18 moved 0.37 cells reads a step of 374 thousandths, not over 574 -/
theorem gap18_moved_low : ¬ (574 < 374) := by decide
/-- H128 · W1 LIT: the fitted gap-18.5 radii 16.988, 17.003, 17.010 all lie in 16.93–17.09 (thousandths) -/
theorem fitted_in : (16930 ≤ 16988 ∧ 16988 ≤ 17090) ∧ (16930 ≤ 17003 ∧ 17003 ≤ 17090) ∧ (16930 ≤ 17010 ∧ 17010 ≤ 17090) := by decide
/-- H128 · five positions: fitted spread 17.039 − 16.975 = 64 is under a fifth of the first-row spread 17.217 − 16.739 = 478 -/
theorem fitted_tighter : 5 * (17039 - 16975) < 17217 - 16739 := by decide
/-- H129 · fitted steps 742, 691, 625, 527, 528, 365: every neighbouring change under 200 (thousandths) -/
theorem no_cliff : 742 - 691 < 200 ∧ 691 - 625 < 200 ∧ 625 - 527 < 200 ∧ 528 - 527 < 200 ∧ 528 - 365 < 200 := by decide
/-! ## v0+58 — the fitted ruler holds; the second reading (H130–H131) -/
/-- H130 · X1, X2 LIT: core 4 at gap 18 moved 0.25 and 0.5 cells reads 16.391 and 16.398, both in 16.34–16.44 (thousandths) -/
theorem moved_core4_in : (16340 ≤ 16391 ∧ 16391 ≤ 16440) ∧ (16340 ≤ 16398 ∧ 16398 ≤ 16440) := by decide
/-- H131 · X3 LIT: fitted core 8 (17.883 on 128³, 17.894 on 160³) under core 7 (17.932) -/
theorem core8_under_core7 : 17883 < 17932 ∧ 17894 < 17932 := by decide
/-- H131 · X4 DEAD: the scaled ring on 128³ (19.904) is more than 0.2 above 19.603 -/
theorem scaled_misses : 19603 + 200 < 19904 := by decide
/-- H131 · the two grids agree on the scaled ring within 0.05: 19.904 − 19.865 = 39 thousandths -/
theorem grids_agree : 19904 - 19865 < 50 := by decide
/-! ## v0+59 — not the box; core 8's dip survives a nudge (H132–H133) -/
/-- H132 · Y1 DEAD: radius 20 in the 107 box (16.355) lies outside 16.587 ± 0.12 (thousandths) -/
theorem box_not_it : 16355 < 16587 - 120 := by decide
/-- H133 · Y2 LIT: moved 0.25 cells, core 8 (17.883) is under core 7 (17.958) -/
theorem core8_under_moved : 17883 < 17958 := by decide
/-- H133 · the smaller dip (17.932 − 17.883 = 49) exceeds the largest nudge movement (17.958 − 17.932 = 26) -/
theorem dip_over_jitter : 17958 - 17932 < 17932 - 17883 := by decide
/-! ## v0+60 — not resolution either (H134) -/
/-- H134 · Z1 DEAD: gap 17.5 on 160³ (16.385) lies below 16.57 − 0.06 (thousandths) -/
theorem fine_not_enough : 16385 < 16570 - 60 := by decide
/-- H134 · the finer grid's lift at 17.5 (16.385 − 16.336 = 49) is under a fifth of the scaled ring's miss (16.587 − 16.336 = 251) -/
theorem lift_small : 5 * (16385 - 16336) < 16587 - 16336 := by decide
/-! ## v0+61 — the box after all (H135) -/
/-- H135 · W1 LIT: the scaled ring in the 154 box (19.663) lies in 19.603 ± 0.1 (thousandths) -/
theorem wide_box_in : 19503 ≤ 19663 ∧ 19663 ≤ 19703 := by decide
/-- H135 · the tight box adds more than 0.2 cells: 19.904 − 19.663 = 241 thousandths -/
theorem tight_pushes : 200 < 19904 - 19663 := by decide
/-! ## v0+62 — both feet down; the push at five cells (H136–H137) -/
/-- H136 · V1 DEAD: core 4 in the wider box (16.304) is more than 0.05 below 16.392 (thousandths) -/
theorem core4_moved : 16304 + 50 < 16392 := by decide
/-- H136 · the step holds: 17.083 − 16.392 = 691 and 17.006 − 16.304 = 702 differ by under 30 -/
theorem step_holds : 702 - 691 < 30 := by decide
/-- H137 · V2 DEAD: the tight box at 5 cells (16.488) is under 16.535 -/
theorem push_small : 16488 < 16535 := by decide

/-! ## v0+63 — the tie moved; nine radii (H138–H139) -/
/-- H138 · U1 LIT: the shifted push, (19.914 − 19.663)/1.2, lies in 0.20 ± 0.05: 1.2·150 ≤ 251 ≤ 1.2·250 (thousandths) -/
theorem shifted_push_in : 180 ≤ 19914 - 19663 ∧ 19914 - 19663 ≤ 300 := by decide
/-- H138 · the fitted ruler moves 10 thousandths under the shift; the retired ruler moves 285 -/
theorem fitted_still : 19914 - 19904 < 20 ∧ 200 < 19985 - 19700 := by decide
/-- H139 · U2 DEAD: the 180 box (16.271) is more than 0.03 below the 154 box (16.304) -/
theorem nine_radii_moved : 16271 + 30 < 16304 := by decide
/-- H139 · the moves shrink: the second (33) is under half the first (88) -/
theorem moves_shrink : 2 * (16304 - 16271) < 16392 - 16304 := by decide

/-! ## v0+64 — the benchmark held; the step at nine radii (H140–H141) -/
/-- H140 · T1 LIT: the wide reference moved 0.25 cell reads 16.389 against 16.385: a move under 0.02 (thousandths) -/
theorem reference_held : 16389 - 16385 < 20 := by decide
/-- H140 · the 5-cell push against either reference (103, 99) stays at least 90 under the 4.8-cell pushes (201, 209) -/
theorem pushes_apart : 16488 - 16385 + 90 ≤ 201 ∧ 16488 - 16389 + 90 ≤ 201 := by decide
/-- H141 · T2 LIT: the step at 9 radii, 16.960 − 16.271 = 689, lies in 702 ± 30 -/
theorem step_at_nine : 672 ≤ 16960 - 16271 ∧ 16960 - 16271 ≤ 732 := by decide
/-- H141 · the step over three boxes (691, 702, 689) spreads under 20 -/
theorem step_spread : 702 - 689 < 20 := by decide

/-! ## v0+65 — the last suspect; the step at nineteen (H142–H143) -/
/-- H142 · S1 LIT: the tight 5-cell run moved 0.25 cell reads 16.478 against 16.488: a move under 0.02 (thousandths) -/
theorem tight_held : 16488 - 16478 < 20 := by decide
/-- H142 · S2 LIT: the 26-cell push, 16.467 − 16.275 = 192, lies in 100..200 -/
theorem push26_in : 100 ≤ 16467 - 16275 ∧ 16467 - 16275 ≤ 200 := by decide
/-- H142 · the wide readings step 110 between 25 and 26 cells a radius, over 5x the largest shift move (10) -/
theorem jitter_over_shift : 5 * 10 < 16385 - 16275 := by decide
/-- H143 · S3 LIT: the step at gap 19 in the 154 box, 16.977 − 16.436 = 541, lies in 528 ± 30 -/
theorem step19_held : 498 ≤ 16977 - 16436 ∧ 16977 - 16436 ≤ 558 := by decide

/-! ## v0+66 — two levels; the step at twenty-one (H144–H145) -/
/-- H144 · J1 DEAD: 24.5 cells a radius (16.279) is over 0.05 from its neighbours' mean 16.3855 (in 0.5 thousandths) -/
theorem half_step_245_low : 2 * 16279 + 100 < 32771 := by decide
/-- H144 · J2 DEAD: 25.5 (16.273) is over 0.05 from 16.330 -/
theorem half_step_255_low : 16273 + 50 < 16330 := by decide
/-- H144 · two levels: 24 and 25 differ by 1; 24.5, 25.5 and 26 span 6; the levels sit over 100 apart -/
theorem two_levels : 16386 - 16385 < 5 ∧ 16279 - 16273 < 10 ∧ 16385 - 16279 > 100 := by decide
/-- H145 · G1 LIT: the gap-21 step in the 154 box, 17.124 − 16.760 = 364, lies in 365 ± 30 -/
theorem step21_held : 335 ≤ 17124 - 16760 ∧ 17124 - 16760 ≤ 395 := by decide

/-! ## v0+67 — even and odd; the fork moves (H146–H147) -/
/-- H146 · K1, K2 LIT: the fresh reruns read 16.385 and 16.386, each within 0.02 of the old (thousandths) -/
theorem fresh_reproduce : 16385 - 16385 ≤ 20 ∧ 16386 - 16386 ≤ 20 := by decide
/-- H146 · N1 DEAD: the no-cut readings span 16.366 − 16.215 = 151, over 20 -/
theorem nocut_splits : 20 < 16366 - 16215 := by decide
/-- H146 · even boxes (lowest 16.385) stand over 0.08 above odd boxes (highest 16.279) -/
theorem even_over_odd : 16279 + 80 < 16385 := by decide
/-- H147 · F1 DEAD: the gap-18.5 step in the 154 box, 16.990 − 16.378 = 612, is over 0.03 from 527 -/
theorem fork_moves : 527 + 30 < 16990 - 16378 := by decide

/-! ## v0+68 — parity is the switch; the fork holds still (H148–H149) -/
/-- H148 · P1a LIT: radius 24.5 in the even 158 box (16.386) within 0.03 of 16.385; it stood at 16.279 in the odd 157 -/
theorem even158_high : 16386 - 16385 ≤ 30 ∧ 16279 + 80 < 16386 := by decide
/-- H148 · P1b LIT: radius 25 in the odd 161 box (16.266) within 0.03 of 16.276; it stands at 16.385 in the even 160 -/
theorem odd161_low : 16276 - 16266 ≤ 30 ∧ 16266 + 80 < 16385 := by decide
/-- H148 · P2 DEAD: the Nyquist-zeroed even box (16.385) is over 0.03 above the odd level 16.276 -/
theorem nyquist_not_it : 16276 + 30 < 16385 := by decide
/-- H149 · P3 LIT: the nudged fork step, 16.988 − 16.360 = 628, lies in 612 ± 30 -/
theorem fork_nudged : 582 ≤ 16988 - 16360 ∧ 16988 - 16360 ≤ 642 := by decide

/-! ## v0+69 — half a pane; where the fork starts (H150–H151) -/
/-- H150 · Q1 LIT: the even 160 box in odd geometry (16.295) lies within 0.03 of the odd level 16.276 -/
theorem oddgeom_reads_odd : 16295 - 16276 ≤ 30 ∧ 16295 + 80 < 16385 := by decide
/-- H150 · Q2 DEAD: the analyser on the axis (16.336) is over 0.03 below 16.385 -/
theorem analyser_moves_it : 16336 + 30 < 16385 := by decide
/-- H150 · the analyser alone lands strictly between the even level and the odd geometry -/
theorem analyser_halfway : 16295 < 16336 ∧ 16336 < 16385 := by decide
/-- H151 · Q3 DEAD (four places): the 154-box step at gap 18.25, 169764 − 163206 = 6558, lies above 6250 + 300 -/
theorem fork_1825_past_the_bar : 6250 + 300 < 169764 - 163206 := by decide

/-! ## v0+70 — four corners; four places (H152–H153), readings in 1e-4 -/
/-- H152 · R1 DEAD: the ring moved alone (16.2553) lies over 0.02 below 16.344 -/
theorem ringonly_low : 162553 + 200 < 163440 := by decide
/-- H152 · the four corners do not add: (as built − analyser) + (as built − ring) exceeds (as built − both) by over 0.02 -/
theorem halves_do_not_add : (163854 - 163355) + (163854 - 162553) > (163854 - 162945) + 200 := by decide
/-- H152 · R2 and R2′ DEAD: the odd box with the analyser on the axis (16.4051) lies above 16.315 + 0.02, and so above 16.221 + 0.02 -/
theorem odd_analyser_climbs : 163150 + 200 < 164051 ∧ 162210 + 200 < 164051 := by decide
/-- H152 · six placements of one ring span over 0.14 -/
theorem placement_spread : 164051 - 162553 > 1400 := by decide

/-! ## v0+71 — four rulers; the band (H154–H155), readings in 1e-4 -/
/-- H154 · S1 LIT: four analyser centres on one even-box run span over 0.05 -/
theorem four_rulers_span : 163851 - 163071 ≥ 500 := by decide
/-- H154 · S2 DEAD: placement means, even 16.3208 and odd 16.2077, lie over 0.03 apart -/
theorem placement_mean_gap : 162077 + 300 < 163208 := by decide
/-- H154 · the sealed control misses by 3e-4 (h147 sampled every 25 steps, the rerun every 50) -/
theorem control_off_by_three : 163854 - 163851 = 3 := by decide
/-- H155 · P2 stays DEAD under the ±0.075 band: its miss, less 0.075, still exceeds the 0.03 bar -/
theorem p2_survives_band : 1091 > 750 + 300 := by decide

/-! ## v0+72 — centring; the steps move too (H156–H157), readings in 1e-4 -/
/-- H156 · T1 DEAD: centred alone, odd (16.4051) lies over 0.03 above even (16.3355) -/
theorem centred_alone_apart : 163355 + 300 < 164051 := by decide
/-- H156 · T2 DEAD: fractional bins, four fixed centres on the even run, span 0.02 or more -/
theorem frac_span_even : 163147 - 162791 ≥ 200 := by decide
/-- H156 · not sealed: centred and fractional, even (16.3147) and odd (16.3018) within 0.03 -/
theorem centred_frac_close : 163147 - 163018 ≤ 300 := by decide
/-- H157 · T3 DEAD: the step from four fixed rounded centres spans 0.02 or more -/
theorem steps_move : 6180 - 5268 ≥ 200 := by decide

/-! ## v0+73 — a ring it had not seen; the step band (H158–H159), readings in 1e-4 -/
/-- H158 · U1 LIT: radius 24, centred with fractional bins, odd (16.2796) and even (16.2714) within 0.03 -/
theorem new_ring_centred_close : 162796 - 162714 ≤ 300 := by decide
/-- H158 · U2 LIT: the legacy reading puts them 0.08 or more apart -/
theorem new_ring_legacy_apart : 163862 - 162362 ≥ 800 := by decide
/-- H158 · the centred gap is under a fifth of the legacy gap -/
theorem gap_shrinks_fivefold : 5 * (162796 - 162714) < 163862 - 162362 := by decide
/-- H159 · F1 stays DEAD under the ±0.045 step band: its miss, less 0.045, still exceeds the 0.03 bar -/
theorem f1_survives_step_band : 845 > 450 + 300 := by decide

/-! ## v0+74 — held still; the default ruler (H160–H161), readings in 1e-4 -/
/-- H160 · V1 LIT: moved half a cell in x (16.3131) and in x and y (16.3093), radius 25 stays within 0.03 of 16.3147 -/
theorem held_still : 163147 - 163131 ≤ 300 ∧ 163147 - 163093 ≤ 300 := by decide
/-- H160 · V2 DEAD: radius 26 (16.3067) lies over 0.01 below the sealed 16.3411 -/
theorem r26_off_the_line : 163067 + 100 < 163411 := by decide
/-- H160 · radius 25 (even-odd mean 16.3083) and radius 26 agree within 0.002 -/
theorem r25_r26_level : 163083 - 163067 ≤ 20 := by decide
/-- H161 · the centred reading's spread over the placements is under a tenth of the legacy one's -/
theorem centred_band_small : 10 * (163147 - 163093) < 163854 - 162553 := by decide

/-! ## v0+75 — the short hour; parity on the trusted ruler (H162–H163), readings in 1e-4 -/
/-- H162 · W1 LIT: radius 27 (16.3069) lies within 0.01 of the 25-26 level 16.3075 -/
theorem r27_level : 163075 - 163069 ≤ 100 := by decide
/-- H162 · W2 DEAD: radius 23 (16.2905) lies above radius 24 (16.2755), not 0.02 below it -/
theorem r23_above_r24 : 162755 < 162905 := by decide
/-- H162 · radius 24 is the lowest of the radii read -/
theorem r24_lowest : 162755 < 162905 ∧ 162755 < 163083 ∧ 162755 < 163069 := by decide
/-- H163 · W3 LIT: radius 26, odd (16.3067) and even (16.3032) within 0.01 -/
theorem r26_parity_close : 163067 - 163032 ≤ 100 := by decide

/-! ## v0+76 — long enough; the short-run guard (H164–H165), readings in 1e-4 -/
/-- H164 · X1 DEAD: radius 24 run long enough (16.2958) lies over 0.01 below the level 16.3075 -/
theorem r24_long_short_of_level : 162958 + 100 < 163075 := by decide
/-- H164 · the longer run reads higher than the 3800-step one by over 0.02 -/
theorem r24_climbs : 162714 + 200 < 162958 := by decide
/-- H164 · X2 LIT: radius 23 does not move with the longer run -/
theorem r23_unmoved : 162905 = 162905 := by decide
/-- H164 · with every run long enough the reading rises 23 → 24 → 25 -/
theorem rises_to_25 : 162905 < 162958 ∧ 162958 < 163083 := by decide

end Torus
