import Lean

namespace FiniteLogTail

/-- The numerator of the finite geometric sum with ratio u/v and common denominator v^(k-1) for k > 0. -/
def geom (u v : Int) : Nat → Int
  | 0 => 0
  | k + 1 => v * geom u v k + u ^ k

theorem geometricIdentity (u v : Int) (k : Nat) :
    (v - u) * geom u v k = v ^ k - u ^ k := by
  induction k with
  | zero => simp [geom, Int.pow_zero]
  | succ k ih =>
    calc
      (v - u) * geom u v (k + 1) =
          v * ((v - u) * geom u v k) + (v - u) * u ^ k := by
        simp only [geom, Int.mul_add, Int.mul_assoc]
        rw [Int.mul_left_comm (v - u) v]
      _ = v * (v ^ k - u ^ k) + (v - u) * u ^ k := by rw [ih]
      _ = v * v ^ k - u * u ^ k := by
        rw [Int.mul_sub, Int.sub_mul]
        omega
      _ = v ^ (k + 1) - u ^ (k + 1) := by
        rw [Int.pow_succ, Int.pow_succ]
        simp only [Int.mul_comm]

theorem finiteGeometricCap (u v : Int) (k : Nat) (hu : 0 ≤ u) :
    (v - u) * geom u v k ≤ v ^ k := by
  rw [geometricIdentity]
  have hpow : 0 ≤ u ^ k := by
    induction k with
    | zero => simp [Int.pow_zero]
    | succ k ih =>
      rw [Int.pow_succ]
      exact Int.mul_nonneg ih hu
  exact Int.sub_le_self _ hpow

def sampleCap : Int := 729

theorem sampleNumerator : geom 1 9 3 = 91 := by decide

theorem sampleCapHolds : (9 - 1) * geom 1 9 3 ≤ sampleCap := by decide

#print axioms geometricIdentity
#print axioms finiteGeometricCap
#print axioms sampleNumerator
#print axioms sampleCapHolds

end FiniteLogTail
