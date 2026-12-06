import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Tactic
import Mathlib.Analysis.Normed.Lp.lpSpace

set_option autoImplicit false

noncomputable section

open Classical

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

namespace QNNS.Exact

noncomputable section

-- A nonzero raw number stores ln magnitude in re and phase in im.
-- None is the separate zero state.
abbrev Raw := Option ℂ

def decodeRaw : Raw → ℂ
  | none => 0
  | some z => Complex.exp z

def rel : Setoid Raw where
  r x y := decodeRaw x = decodeRaw y
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h k => h.trans k⟩

def Scalar := Quotient rel

def read : Scalar → ℂ :=
  Quotient.lift decodeRaw (fun _ _ h => h)

def encode (z : ℂ) : Scalar := by
  classical
  exact if z = 0 then Quotient.mk rel none
    else Quotient.mk rel (some (Complex.log z))

@[simp] theorem read_encode (z : ℂ) : read (encode z) = z := by
  by_cases h : z = 0
  · simp [encode, h, read, decodeRaw]
  · simpa [encode, h, read, decodeRaw] using Complex.exp_log h

@[simp] theorem encode_read (q : Scalar) : encode (read q) = q := by
  refine Quotient.inductionOn q ?_
  intro x
  change encode (decodeRaw x) = Quotient.mk rel x
  by_cases h : decodeRaw x = 0
  · rw [encode, if_pos h]
    exact Quotient.sound (show decodeRaw none = decodeRaw x from h.symm)
  · rw [encode, if_neg h]
    apply Quotient.sound
    exact Complex.exp_log h

def add (x y : Scalar) := encode (read x + read y)
def multiply (x y : Scalar) := encode (read x * read y)
def neg (x : Scalar) := encode (-read x)
def inv (x : Scalar) := encode (read x)⁻¹
def zero : Scalar := encode 0
def one : Scalar := encode 1

theorem Q008 (x : Scalar) : add x zero = x ∧ multiply x zero = zero := by
  simp [add, multiply, zero]

-- Adding a complete turn does not change a scalar.
theorem Q009 (z : ℂ) :
    (Quotient.mk rel (some (z + 2 * (Real.pi : ℂ) * Complex.I)) : Scalar) =
    Quotient.mk rel (some z) := by
  apply Quotient.sound
  change Complex.exp (z + 2 * (Real.pi : ℂ) * Complex.I) = Complex.exp z
  rw [Complex.exp_add, Complex.exp_two_pi_mul_I, mul_one]

theorem Q010 (x : Scalar) : add x (neg x) = zero := by
  simp [add, neg, zero]

theorem Q011 (z w : ℂ) :
    multiply (Quotient.mk rel (some z)) (Quotient.mk rel (some w)) =
      Quotient.mk rel (some (z+w)) := by
  apply (show Function.Injective read from fun x y h => by
    rw [← encode_read x, ← encode_read y, h])
  change read (encode (Complex.exp z * Complex.exp w)) = Complex.exp (z+w)
  rw [read_encode, Complex.exp_add]

theorem Q012 (x y z : Scalar) :
    multiply x (add y z) = add (multiply x y) (multiply x z) := by
  simp [multiply, add, mul_add]

theorem Q013 (x : Scalar) (h : x ≠ zero) : multiply x (inv x) = one := by
  have hn : read x ≠ 0 := by
    intro hz
    apply h
    rw [← encode_read x, hz]
    rfl
  simp [multiply, inv, one, hn]

theorem Q014 (x y z : Scalar) :
    add (add x y) z = add x (add y z) ∧
    multiply (multiply x y) z = multiply x (multiply y z) ∧
    add x y = add y x ∧ multiply x y = multiply y x := by
  simp [add, multiply, add_assoc, mul_assoc, add_comm, mul_comm]

theorem Q015 (x : Scalar) : multiply x one = x := by
  simp [multiply, one]

-- Exact semantic equivalence; field laws transport via this equivalence.
def equivalence : Scalar ≃ ℂ where
  toFun := read
  invFun := encode
  left_inv := encode_read
  right_inv := read_encode

theorem Q016 (x y : Scalar) :
    read (add x y) = read x + read y ∧
    read (multiply x y) = read x * read y := by
  simp [add, multiply]

end
end QNNS.Exact

#print axioms QNNS.Exact.Q008
#print axioms QNNS.Exact.Q009
#print axioms QNNS.Exact.Q010
#print axioms QNNS.Exact.Q011
#print axioms QNNS.Exact.Q012
#print axioms QNNS.Exact.Q013
#print axioms QNNS.Exact.Q014
#print axioms QNNS.Exact.Q015
#print axioms QNNS.Exact.Q016


namespace QNNS.Space
open QNNS.Exact
open scoped BigOperators

def Vec (n : ℕ) := Fin n → Scalar
def Mat (m n : ℕ) := Fin m → Fin n → Scalar
def vadd {n : ℕ} (u v : Vec n) : Vec n := fun i => add (u i) (v i)
def smul {n : ℕ} (a : Scalar) (v : Vec n) : Vec n := fun i => multiply a (v i)
def vzero (n : ℕ) : Vec n := fun _ => zero
def vneg {n : ℕ} (v : Vec n) : Vec n := fun i => neg (v i)
def outer {m n : ℕ} (u : Vec m) (v : Vec n) : Mat m n :=
  fun i j => multiply (u i) (v j)

theorem V001 {n : ℕ} (u v w : Vec n) :
    vadd (vadd u v) w = vadd u (vadd v w) := by
  funext i
  exact (Q014 (u i) (v i) (w i)).1

theorem V002 {n : ℕ} (u v : Vec n) : vadd u v = vadd v u := by
  funext i
  exact (Q014 (u i) (v i) zero).2.2.1

theorem V003 {n : ℕ} (u : Vec n) :
    vadd u (vzero n) = u ∧ vadd u (vneg u) = vzero n := by
  constructor
  · funext i
    exact (Q008 (u i)).1
  · funext i
    exact Q010 (u i)

theorem V004 {n : ℕ} (a b : Scalar) (v : Vec n) :
    smul (multiply a b) v = smul a (smul b v) := by
  funext i
  exact (Q014 a b (v i)).2.1

theorem V005 {n : ℕ} (a : Scalar) (u v : Vec n) :
    smul a (vadd u v) = vadd (smul a u) (smul a v) := by
  funext i
  exact Q012 a (u i) (v i)

theorem V006 {n : ℕ} (a b : Scalar) (v : Vec n) :
    smul (add a b) v = vadd (smul a v) (smul b v) := by
  funext i
  apply equivalence.injective
  change read (multiply (add a b) (v i)) =
    read (add (multiply a (v i)) (multiply b (v i)))
  simp [multiply, add, add_mul]

theorem V007 {n : ℕ} (v : Vec n) : smul one v = v := by
  funext i
  exact ((Q014 one (v i) zero).2.2.2).trans (Q015 (v i))

theorem V008 {m n : ℕ} (u : Vec m) (v w : Vec n) :
    outer u (vadd v w) = fun i j => add (outer u v i j) (outer u w i j) := by
  funext i j
  exact Q012 (u i) (v j) (w j)

def encodeVec {n : ℕ} (v : Fin n → ℂ) : Vec n := fun i => encode (v i)
def readVec {n : ℕ} (v : Vec n) : Fin n → ℂ := fun i => read (v i)

theorem V009 {n : ℕ} (v : Vec n) : encodeVec (readVec v) = v := by
  funext i
  exact encode_read (v i)

theorem V010 {n : ℕ} (v : Fin n → ℂ) : readVec (encodeVec v) = v := by
  funext i
  exact read_encode (v i)

def inner {n : ℕ} (u v : Vec n) : Scalar :=
  encode (∑ i, (starRingEnd ℂ) (read (u i)) * read (v i))

theorem V011 {n : ℕ} (u v : Vec n) :
    read (inner u v) = ∑ i, (starRingEnd ℂ) (read (u i)) * read (v i) := by
  exact read_encode _

def act {m n : ℕ} (a : Mat m n) (v : Vec n) : Vec m :=
  fun i => encode (∑ j, read (a i j) * read (v j))

theorem V012 {m n : ℕ} (a : Mat m n) (u v : Vec n) :
    act a (vadd u v) = vadd (act a u) (act a v) := by
  funext i
  apply equivalence.injective
  change read (encode (∑ j, read (a i j) * read (add (u j) (v j)))) =
    read (add (encode (∑ j, read (a i j) * read (u j)))
      (encode (∑ j, read (a i j) * read (v j))))
  simp [add, mul_add, Finset.sum_add_distrib]

end QNNS.Space
#print axioms QNNS.Space.V001
#print axioms QNNS.Space.V002
#print axioms QNNS.Space.V003
#print axioms QNNS.Space.V004
#print axioms QNNS.Space.V005
#print axioms QNNS.Space.V006
#print axioms QNNS.Space.V007
#print axioms QNNS.Space.V008
#print axioms QNNS.Space.V009
#print axioms QNNS.Space.V010
#print axioms QNNS.Space.V011
#print axioms QNNS.Space.V012


namespace QNNS.Hilbert
open QNNS.Exact QNNS.Space
open scoped BigOperators

def energy {n : ℕ} (v : Vec n) : ℝ :=
  ∑ i, ‖read (v i)‖ ^ 2

def normalized {n : ℕ} (v : Vec n) : Prop := energy v = 1

def normalize {n : ℕ} (v : Vec n) : Vec n :=
  QNNS.Space.smul (encode ((Real.sqrt (energy v) : ℂ)⁻¹)) v

theorem H001 {n : ℕ} (v : Vec n) : 0 ≤ energy v := by
  unfold energy
  exact Finset.sum_nonneg (fun i _ => sq_nonneg _)

theorem H002 {n : ℕ} (a : Scalar) (v : Vec n) :
    energy (QNNS.Space.smul a v) = ‖read a‖ ^ 2 * energy v := by
  unfold energy
  simp only [QNNS.Space.smul, multiply, read_encode, norm_mul, mul_pow,
    Finset.mul_sum]

theorem H003 {n : ℕ} (v : Vec n) (h : 0 < energy v) :
    normalized (normalize v) := by
  unfold normalized normalize
  rw [H002, read_encode, norm_inv, Complex.norm_real,
    Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _), inv_pow,
    Real.sq_sqrt (le_of_lt h)]
  exact inv_mul_cancel₀ (ne_of_gt h)

def orthogonal {n : ℕ} (u v : Vec n) : Prop := read (inner u v) = 0

theorem H004 {n : ℕ} (u v : Vec n) (h : orthogonal u v) :
    orthogonal v u := by
  unfold orthogonal at *
  rw [V011] at h ⊢
  have hc := congrArg (starRingEnd ℂ) h
  simp only [map_sum, map_mul, map_zero] at hc
  simpa only [starRingEnd_apply, star_star, mul_comm] using hc

def pairInner {m n : ℕ} (a b : Mat m n) : Scalar :=
  encode (∑ i, ∑ j, (starRingEnd ℂ) (read (a i j)) * read (b i j))

theorem H005 {m n : ℕ} (u x : Vec m) (v y : Vec n) :
    read (pairInner (outer u v) (outer x y)) =
      read (inner u x) * read (inner v y) := by
  simp only [pairInner, outer, multiply, read_encode, map_mul, V011]
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

-- Countable states with summable p=2 norm, represented by native scalars.
-- Transport the standard complete l2 metric through the coordinate equivalence.
def Seq := {v : ℕ → Scalar // Memℓp (fun i => read (v i)) 2}

def toL2 (v : Seq) : lp (fun _ : ℕ => ℂ) 2 :=
  ⟨fun i => read (v.val i), v.property⟩

def fromL2 (v : lp (fun _ : ℕ => ℂ) 2) : Seq :=
  ⟨fun i => encode (v i), by
    simpa only [read_encode] using v.property⟩

theorem H006 (v : Seq) : fromL2 (toL2 v) = v := by
  apply Subtype.ext
  funext i
  exact encode_read (v.val i)

theorem H007 (v : lp (fun _ : ℕ => ℂ) 2) : toL2 (fromL2 v) = v := by
  apply Subtype.ext
  funext i
  exact read_encode (v i)

def seqEquiv : Seq ≃ lp (fun _ : ℕ => ℂ) 2 :=
  ⟨toL2, fromL2, H006, H007⟩

-- Completeness of the target metric is supplied by Mathlib.
-- This is a prerequisite for pulling back the metric to Seq.
theorem H008 : CompleteSpace (lp (fun _ : ℕ => ℂ) 2) := by
  infer_instance

end QNNS.Hilbert
#print axioms QNNS.Hilbert.H001
#print axioms QNNS.Hilbert.H002
#print axioms QNNS.Hilbert.H003
#print axioms QNNS.Hilbert.H004
#print axioms QNNS.Hilbert.H005
#print axioms QNNS.Hilbert.H006
#print axioms QNNS.Hilbert.H007
#print axioms QNNS.Hilbert.H008


namespace QNNS.Native
open QNNS.Exact

-- The scaled residual is computed from raw logarithmic coordinates.
def shifted (m : ℝ) (z : ℂ) : ℂ := Complex.exp (z - (m : ℂ))
def residual (m : ℝ) (z w : ℂ) : ℂ := shifted m z + shifted m w

-- Repack the residual: add the scale to its complex logarithm.
-- Complex.log has real part log norm and imaginary part argument.
def repack (m : ℝ) (r : ℂ) : Raw := by
  classical
  exact if r = 0 then none else some ((m : ℂ) + Complex.log r)

theorem A001 (m : ℝ) (z : ℂ) :
    Complex.exp (m : ℂ) * shifted m z = Complex.exp z := by
  unfold shifted
  rw [← Complex.exp_add]
  congr 1
  ring

theorem A002 (m : ℝ) (r : ℂ) :
    decodeRaw (repack m r) = Complex.exp (m : ℂ) * r := by
  classical
  by_cases h : r = 0
  · simp [repack, h, decodeRaw]
  · simp [repack, h, decodeRaw, Complex.exp_add, Complex.exp_log h]

-- Both zero and nonzero outputs, for any scale (in particular max a b).
theorem A003 (m : ℝ) (z w : ℂ) :
    decodeRaw (repack m (residual m z w)) =
      Complex.exp z + Complex.exp w := by
  rw [A002]
  unfold residual
  rw [mul_add, A001, A001]

-- Raw algorithm, not the transported definition of addition.
def nativeAdd (x y : Raw) : Raw :=
  match x, y with
  | none, y => y
  | x, none => x
  | some z, some w => repack (max z.re w.re) (residual (max z.re w.re) z w)

theorem A004 (x y : Raw) :
    decodeRaw (nativeAdd x y) = decodeRaw x + decodeRaw y := by
  cases x with
  | none => simp [nativeAdd, decodeRaw]
  | some z =>
    cases y with
    | none => simp [nativeAdd, decodeRaw]
    | some w => exact A003 (max z.re w.re) z w

-- Identity behind the stable opposition real-part formula:
-- cos(2t)=1-2 sin(t)^2, with expm1(d)=exp(d)-1 in exact reals.
theorem A005 (d t : ℝ) :
    1 - Real.exp d * Real.cos (2*t) =
      -(Real.exp d - 1) + 2 * Real.exp d * Real.sin t ^ 2 := by
  rw [Real.cos_two_mul]
  have h := Real.sin_sq_add_cos_sq t
  have hc : Real.cos t ^ 2 = 1 - Real.sin t ^ 2 := by linarith
  rw [hc]
  ring

-- The factorization of dominant phase is a separate exact identity.
theorem A006 (z w : ℂ) :
    Complex.exp z * (1 + Complex.exp (w-z)) =
      Complex.exp z + Complex.exp w := by
  rw [mul_add, mul_one, ← Complex.exp_add]
  congr 1
  ring

end QNNS.Native
#print axioms QNNS.Native.A001
#print axioms QNNS.Native.A002
#print axioms QNNS.Native.A003
#print axioms QNNS.Native.A004
#print axioms QNNS.Native.A005
#print axioms QNNS.Native.A006

end
