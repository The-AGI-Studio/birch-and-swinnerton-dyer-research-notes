import CheckSignedHorner
import ReplayIntegrationCell

namespace BSDRationalHorner
open BSDSignedHorner

/-- For positive denominators, order on fractions can be checked by cross multiplication. -/
def Covers (band : Int × Int) (value : Int × Int) : Prop :=
  0 < value.2 ∧ Between (band.1 * value.2) value.1 (band.2 * value.2)

theorem minScale (x y k : Int) (hk : 0 ≤ k) : min (x*k) (y*k) = (min x y)*k := by
  by_cases ordered : x ≤ y
  · have scaled := Int.mul_le_mul_of_nonneg_right ordered hk
    simp only [Int.min_def, if_pos ordered, if_pos scaled]
  · have reversed := Int.le_of_lt (Int.not_le.1 ordered)
    rw [Int.min_eq_right (Int.mul_le_mul_of_nonneg_right reversed hk), Int.min_eq_right reversed]

theorem maxScale (x y k : Int) (hk : 0 ≤ k) : max (x*k) (y*k) = (max x y)*k := by
  by_cases ordered : x ≤ y
  · have scaled := Int.mul_le_mul_of_nonneg_right ordered hk
    simp only [Int.max_def, if_pos ordered, if_pos scaled]
  · have reversed := Int.le_of_lt (Int.not_le.1 ordered)
    rw [Int.max_eq_left (Int.mul_le_mul_of_nonneg_right reversed hk), Int.max_eq_left reversed]

theorem productCornersScaled {a b c d x y tx ty : Int}
    (htx : 0 < tx) (hty : 0 < ty)
    (hx : Between (a*tx) x (b*tx)) (hy : Between (c*ty) y (d*ty)) :
    Between (cornerLower a b c d * (tx*ty)) (x*y) (cornerUpper a b c d * (tx*ty)) := by
  have rearrange (i j : Int) : (i*tx)*(j*ty) = (i*j)*(tx*ty) := by
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  have nonnegative := Int.le_of_lt (Int.mul_pos htx hty)
  have raw := fourCornersContain hx hy
  simpa only [cornerLower, cornerUpper, rearrange, minScale _ _ _ nonnegative,
    maxScale _ _ _ nonnegative] using raw

def gridStep (s : Int) (q band : Int × Int) (a : Int) : Int × Int :=
  (hornerLower s band.1 band.2 q.1 q.2 a, hornerUpper s band.1 band.2 q.1 q.2 a)

/-- Values are kept in grid units and the two fractions need not share a denominator. -/
def exactStep (s : Int) (q value : Int × Int) (a : Int) : Int × Int :=
  ((value.1 + a*s*value.2)*q.1, s*(value.2*q.2))

theorem rationalStepCovered {s a : Int} {q qValue band value : Int × Int}
    (hs : 0 < s) (hq : Covers q qValue) (hx : Covers band value) :
    Covers (gridStep s q band a) (exactStep s qValue value a) := by
  have tx := hx.1
  have ty := hq.1
  have denominators := Int.mul_pos tx ty
  have shifted : Between ((band.1 + a*s)*value.2) (value.1 + a*s*value.2)
      ((band.2 + a*s)*value.2) := by
    simpa only [Int.add_mul] using
      (show Between (band.1*value.2 + a*s*value.2) (value.1 + a*s*value.2)
          (band.2*value.2 + a*s*value.2) from
        ⟨Int.add_le_add_right hx.2.1 _, Int.add_le_add_right hx.2.2 _⟩)
  have raw := productCornersScaled tx ty shifted hq.2
  have floorLe : s * (gridStep s q band a).1 ≤
      cornerLower (band.1 + a*s) (band.2 + a*s) q.1 q.2 :=
    Int.mul_ediv_self_le (Int.ne_of_gt hs)
  have ceilGe : cornerUpper (band.1 + a*s) (band.2 + a*s) q.1 q.2 ≤
      s * (gridStep s q band a).2 := by
    let upper := cornerUpper (band.1 + a*s) (band.2 + a*s) q.1 q.2
    have h : s*((-upper)/s) ≤ -upper := Int.mul_ediv_self_le (Int.ne_of_gt hs)
    simpa [gridStep, hornerUpper, Int.mul_neg] using Int.neg_le_neg h
  have low := Int.le_trans (Int.mul_le_mul_of_nonneg_right floorLe (Int.le_of_lt denominators)) raw.1
  have high := Int.le_trans raw.2 (Int.mul_le_mul_of_nonneg_right ceilGe (Int.le_of_lt denominators))
  exact ⟨Int.mul_pos hs denominators,
    by simpa only [gridStep, exactStep, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] using low,
    by simpa only [gridStep, exactStep, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] using high⟩

def gridHorner (s : Int) (q : Int × Int) : List Int → Int × Int
  | [] => (0, 0)
  | a :: rest => gridStep s q (gridHorner s q rest) a

def exactHorner (s : Int) (q : Int × Int) : List Int → Int × Int
  | [] => (0, 1)
  | a :: rest => exactStep s q (exactHorner s q rest) a

/-- Endpoints enclose exact rational Horner evaluation for a whole list of coefficients. -/
theorem hornerCovered {s : Int} {q qValue : Int × Int}
    (hs : 0 < s) (hq : Covers q qValue) (coeff : List Int) :
    Covers (gridHorner s q coeff) (exactHorner s qValue coeff) := by
  induction coeff with
  | nil =>
    change 0 < (1 : Int) ∧ 0 ≤ (0 : Int) ∧ 0 ≤ (0 : Int)
    decide
  | cons a rest ih =>
    exact rationalStepCovered hs hq ih

def cellBand : Int × Int := (719984598714, 723577370519)

def cellPolynomial : Int × Int := (-909162462452, -883871288703)

def cellScale : Int := BSDIntegrationCell.scale

def cellCoefficients : List Int := BSDIntegrationCell.coefficients

set_option maxRecDepth 4096 in
theorem cellGridReplay :
    cellCoefficients.length = 48 ∧
    cellBand = BSDIntegrationCell.qCell ∧
    gridHorner cellScale cellBand cellCoefficients = cellPolynomial ∧
    cellPolynomial = BSDIntegrationCell.polynomial := by
  decide

theorem cellRationalsCovered {numerator denominator : Int}
    (hq : Covers cellBand (numerator, denominator)) :
    Covers cellPolynomial (exactHorner cellScale (numerator, denominator) cellCoefficients) := by
  rw [← cellGridReplay.2.2.1]
  exact hornerCovered (by decide : 0 < cellScale) hq cellCoefficients

#print axioms minScale
#print axioms maxScale
#print axioms productCornersScaled
#print axioms rationalStepCovered
#print axioms hornerCovered
#print axioms cellGridReplay
#print axioms cellRationalsCovered

end BSDRationalHorner
