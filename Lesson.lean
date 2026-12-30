import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace ExampleLab
/- Algebra of pressure projection at one Fourier mode. -/
noncomputable def gain (a b : ℝ) := 2*a*b / (a^2+b^2)

theorem perpendicular (a b : ℝ) (h : 0 < a^2+b^2) :
    a*(b-a*gain a b)+b*(a-b*gain a b) = 0 := by
  unfold gain
  field_simp
  ring

theorem unique_pressure (a b c : ℝ) (h : 0 < a^2+b^2)
    (hc : a*(b-a*c)+b*(a-b*c) = 0) : c = gain a b := by
  unfold gain
  rw [eq_div_iff h.ne']
  nlinarith

theorem projected_x (a b : ℝ) (h : 0 < a^2+b^2) :
    b-a*gain a b = b*(b^2-a^2)/(a^2+b^2) := by
  unfold gain
  field_simp
  ring

theorem projected_y (a b : ℝ) (h : 0 < a^2+b^2) :
    a-b*gain a b = a*(a^2-b^2)/(a^2+b^2) := by
  unfold gain
  field_simp
  ring

theorem size_identity (a b c : ℝ) :
    (a^2+b^2)*((b-a*c)^2+(a-b*c)^2) =
    (b^2-a^2)^2+(a*(b-a*c)+b*(a-b*c))^2 := by ring

theorem cancellation (a b : ℝ) (ha : 0 < a) (hb : 0 < b)
    (h : 0 < a^2+b^2) : b-a*gain a b = 0 ↔ a = b := by
  rw [projected_x a b h,div_eq_zero_iff,mul_eq_zero]
  constructor
  · rintro ((k|k)|k) <;> nlinarith
  · intro e
    subst a
    simp

theorem example_pair : gain 1 2 = 4/5 ∧
    2-1*gain 1 2 = 6/5 ∧ 1-2*gain 1 2 = -3/5 := by norm_num [gain]
end ExampleLab
#print axioms ExampleLab.perpendicular
#print axioms ExampleLab.unique_pressure
#print axioms ExampleLab.projected_x
#print axioms ExampleLab.projected_y
#print axioms ExampleLab.size_identity
#print axioms ExampleLab.cancellation
#print axioms ExampleLab.example_pair
