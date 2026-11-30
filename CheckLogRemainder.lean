import Lean

namespace BSDLogRemainder

theorem nonnegativeSquareOrder {x y : Int} (hx : 0 ≤ x) (hxy : x ≤ y) :
    x*x ≤ y*y :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_right hxy hx)
    (Int.mul_le_mul_of_nonneg_left hxy (Int.le_trans hx hxy))

theorem positiveSquareDifference {x y : Int} (hx : 0 ≤ x) (hxy : x < y) :
    0 < y*y - x*x := by
  have hy : 0 < y := Int.lt_of_le_of_lt hx hxy
  have ordered : x*x < y*y :=
    Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hxy) hx)
      (Int.mul_lt_mul_of_pos_left hxy hy)
  exact Int.sub_pos_of_lt ordered

/-- For 0 ≤ a/b ≤ n/d < 1, clear the denominators of the reciprocal comparison. -/
theorem reciprocalDenominatorOrder {a b n d : Int}
    (ha : 0 ≤ a) (hb : 0 < b) (hn : 0 ≤ n) (hd : 0 < d)
    (hnlt : n < d) (horder : a*d ≤ n*b) :
    0 < d*d-n*n ∧ 0 < b*b-a*a ∧
    (d*d-n*n)*(b*b) ≤ (b*b-a*a)*(d*d) := by
  have scaled : a*d < b*d := by
    calc
      a*d ≤ n*b := horder
      _ < d*b := Int.mul_lt_mul_of_pos_right hnlt hb
      _ = b*d := Int.mul_comm d b
  have hab : a < b := by
    by_cases inside : a < b
    · exact inside
    · have reverse : b ≤ a := Int.not_lt.1 inside
      exact False.elim ((Int.not_lt.2
        (Int.mul_le_mul_of_nonneg_right reverse (Int.le_of_lt hd))) scaled)
  have squares : (a*a)*(d*d) ≤ (n*n)*(b*b) := by
    have ordered := nonnegativeSquareOrder (Int.mul_nonneg ha (Int.le_of_lt hd)) horder
    simpa only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] using ordered
  refine ⟨positiveSquareDifference hn hnlt, positiveSquareDifference ha hab, ?_⟩
  calc
    (d*d-n*n)*(b*b) = (b*b)*(d*d) - (n*n)*(b*b) := by
      rw [Int.sub_mul, Int.mul_comm (d*d) (b*b)]
    _ ≤ (b*b)*(d*d) - (a*a)*(d*d) := Int.sub_le_sub_left squares _
    _ = (b*b-a*a)*(d*d) := (Int.sub_mul _ _ _).symm

abbrev Ratio := Int × Int

def firstOmitted (n d : Int) : Ratio := (2*n^21, 21*d^21)

def firstTwo (n d : Int) : Ratio :=
  let first := firstOmitted n d
  let second : Ratio := (2*n^23, 23*d^23)
  (first.1*second.2 + second.1*first.2, first.2*second.2)

def remainderCap (divisor n d : Int) : Ratio :=
  (2*n^21*d*d, divisor * d^21 * (d*d-n*n))

def capDivisor : Int := 21

def covers (small large : Ratio) : Bool :=
  decide (0 < small.2 ∧ 0 < large.2 ∧ small.1 * large.2 ≤ large.1 * small.2)

theorem gridControls :
    covers (firstTwo 0 1) (remainderCap capDivisor 0 1) = true ∧
    covers (firstTwo 1 129) (remainderCap capDivisor 1 129) = true ∧
    covers (firstTwo 1 65) (remainderCap capDivisor 1 65) = true ∧
    covers (firstTwo 1 3) (remainderCap capDivisor 1 3) = true := by
  decide

theorem smallCapMissesFirstTerm :
    covers (firstOmitted 1 65) (remainderCap 23 1 65) = false := by
  decide

#print axioms nonnegativeSquareOrder
#print axioms positiveSquareDifference
#print axioms reciprocalDenominatorOrder
#print axioms gridControls
#print axioms smallCapMissesFirstTerm

end BSDLogRemainder
