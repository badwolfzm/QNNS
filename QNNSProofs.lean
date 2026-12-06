import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

set_option autoImplicit false

namespace QNNS

-- Unwrapped nonzero log-polar coordinates; phase quotient is a later obligation.
structure LogPolar where
  mag : ℝ
  phase : ℝ

def mul (x y : LogPolar) : LogPolar :=
  ⟨x.mag + y.mag, x.phase + y.phase⟩

def div (x y : LogPolar) : LogPolar :=
  ⟨x.mag - y.mag, x.phase - y.phase⟩

def powNat (x : LogPolar) (n : ℕ) : LogPolar :=
  ⟨(n : ℝ) * x.mag, (n : ℝ) * x.phase⟩

def magnitude (x : LogPolar) : ℝ := Real.exp x.mag

def probability (x : LogPolar) : ℝ := magnitude x ^ 2

theorem Q001 (x y : LogPolar) :
    magnitude (mul x y) = magnitude x * magnitude y := by
  simp [magnitude, mul, Real.exp_add]

theorem Q002 (x y : LogPolar) :
    magnitude (div x y) = magnitude x / magnitude y := by
  simp [magnitude, div, Real.exp_sub]

theorem Q003 (x : LogPolar) (n : ℕ) :
    magnitude (powNat x n) = magnitude x ^ n := by
  induction n with
  | zero => simp [magnitude, powNat]
  | succ n ih =>
    change Real.exp ((↑(n + 1) : ℝ) * x.mag) = Real.exp x.mag ^ (n + 1)
    rw [Nat.cast_add, Nat.cast_one, add_mul, one_mul, Real.exp_add, pow_succ]
    change Real.exp ((n : ℝ) * x.mag) = Real.exp x.mag ^ n at ih
    rw [ih]

theorem Q004 (x : LogPolar) :
    Real.log (probability x) = 2 * x.mag := by
  unfold probability magnitude
  rw [pow_two, ← Real.exp_add, Real.log_exp]
  ring

theorem Q005 (x y z : LogPolar) :
    mul (mul x y) z = mul x (mul y z) := by
  cases x
  cases y
  cases z
  simp [mul, add_assoc]

def Vector (n : ℕ) := Fin n → LogPolar

def scale {n : ℕ} (x : LogPolar) (v : Vector n) : Vector n :=
  fun i => mul x (v i)

theorem Q006 {n : ℕ} (x y : LogPolar) (v : Vector n) :
    scale (mul x y) v = scale x (scale y v) := by
  funext i
  exact Q005 x y (v i)

def tensor {m n : ℕ} (u : Vector m) (v : Vector n) :
    Fin m → Fin n → LogPolar := fun i j => mul (u i) (v j)

theorem Q007 {m n : ℕ} (u : Vector m) (v : Vector n)
    (i : Fin m) (j : Fin n) :
    (tensor u v i j).mag = (u i).mag + (v j).mag ∧
    (tensor u v i j).phase = (u i).phase + (v j).phase := by
  exact ⟨rfl, rfl⟩

end QNNS

#print axioms QNNS.Q001
#print axioms QNNS.Q002
#print axioms QNNS.Q003
#print axioms QNNS.Q004
#print axioms QNNS.Q005
#print axioms QNNS.Q006
#print axioms QNNS.Q007
