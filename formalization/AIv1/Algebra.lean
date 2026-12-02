import Mathlib

namespace AIv1

/-- Reciprocal-factor replacement in any commutative ring, including rings
    with zero divisors. No cancellation or division is used. -/
theorem reciprocal_factor {R : Type*} [CommRing R]
    (G Gs V Vs u us : R) (h : u * us = 1) :
    (G*V)*(Gs*Vs) = (G*(u*Vs))*(Gs*(us*V)) := by
  calc
    (G*V)*(Gs*Vs) = (G*Gs)*(V*Vs) := by ring
    _ = (G*Gs)*(V*Vs)*(u*us) := by rw [h, mul_one]
    _ = (G*(u*Vs))*(Gs*(us*V)) := by ring

/-- A signed coefficient at residue r. -/
def impulse (r t : ℕ) : ℤ := if r = t then 1 else 0

/-- Residue coefficients of (y-1)(1-y^k), with no overall monomial shift. -/
def obstruction (m k r : ℕ) : ℤ :=
    impulse r (1 % m) + impulse r (k % m) -
      impulse r 0 - impulse r ((k+1) % m)

/-- Exact modular obstruction; no roots of unity or field hypothesis needed.
    A monomial shift permutes residues and is handled separately in the paper. -/
theorem obstruction_iff (m k : ℕ) (hm : 2 ≤ m) :
    (∀ r : ℕ, obstruction m k r = 0) ↔ m ∣ k := by
  have h1 : 1 % m = 1 := Nat.mod_eq_of_lt (by omega)
  constructor
  · intro h
    by_contra hn
    have hk : k % m ≠ 0 := by
      intro hz
      exact hn (Nat.dvd_of_mod_eq_zero hz)
    have hk' : 0 ≠ k % m := Ne.symm hk
    have hzero := h 0
    by_cases hh : 0 = (k+1) % m
    · have hlast : (k+1) % m = 0 := hh.symm
      norm_num [obstruction, impulse, h1, hk', hlast] at hzero
    · norm_num [obstruction, impulse, h1, hk', hh] at hzero
  · intro hd r
    have hk : k % m = 0 := Nat.mod_eq_zero_of_dvd hd
    have hk1 : (k+1) % m = 1 := by
      rw [Nat.add_mod, hk, h1, zero_add, h1]
    simp only [obstruction, hk, hk1, h1]
    <;> ring

end AIv1
