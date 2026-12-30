import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace ExampleLab
/- Scalar identities over any field. In the interpolation experiment the
   field is the rationals. No tensor rank or circuit lower bound imported. -/
variable {K : Type} [Field K]

def slope (a b c d t : K) := ((a+t*b)*(c+t*d)-a*c)/t

theorem two_product (a b c d t : K) (ht : t ≠ 0) :
    slope a b c d t = a*d+b*c+t*(b*d) := by
  unfold slope
  field_simp
  ring

theorem opposite (a b c d t : K) (ht : t ≠ 0) :
    slope a b c d t + slope a b c d (-t) = 2*(a*d+b*c) := by
  rw [two_product _ _ _ _ _ ht, two_product _ _ _ _ _ (neg_ne_zero.mpr ht)]
  ring

theorem outer (u v r s : K) : (u*r)*(v*s)-(u*s)*(v*r) = 0 := by ring

theorem obstruction (u v r s x y : K)
    (h₁ : u*r=x) (h₂ : u*s=y) (h₃ : v*r=y) (h₄ : v*s=0) : y=0 := by
  have h := outer u v r s
  rw [h₁,h₂,h₃,h₄,mul_zero,zero_sub,neg_eq_zero,mul_eq_zero] at h
  exact h.elim id id

def poly (a b c d e t : K) := a+b*t+c*t^2+d*t^3+e*t^4

theorem recover (a b c d e : K) :
    5*poly a b c d e 1 - 10*poly a b c d e 2 + 10*poly a b c d e 3 -
    5*poly a b c d e 4 + poly a b c d e 5 = a := by
  unfold poly
  ring

theorem price : (3+1)*2^3 > (3:ℕ)^3 ∧ (4+1)*2^4 < (3:ℕ)^4 := by norm_num

theorem savings (k : ℕ) (hk : 4 ≤ k) : (k+1)*2^k < 3^k := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    rw [pow_succ, pow_succ]
    apply lt_of_le_of_lt _ (Nat.mul_lt_mul_of_pos_right ih (by decide : 0 < 3))
    have t : (k+1+1)*2 ≤ (k+1)*3 := by omega
    convert Nat.mul_le_mul_right (2^k) t using 1 <;> ring
end ExampleLab
#print axioms ExampleLab.two_product
#print axioms ExampleLab.opposite
#print axioms ExampleLab.outer
#print axioms ExampleLab.obstruction
#print axioms ExampleLab.recover
#print axioms ExampleLab.price
#print axioms ExampleLab.savings
