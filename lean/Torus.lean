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

end Torus
