import Init

namespace BSDSignedHorner

def Between (lower value upper : Int) : Prop := lower ≤ value ∧ value ≤ upper

/-- A fixed signed factor can reverse the order of the input endpoints. -/
theorem scaleWithin {lo x hi k lower upper : Int}
    (hx : Between lo x hi) (hlo : Between lower (lo*k) upper)
    (hhi : Between lower (hi*k) upper) : Between lower (x*k) upper := by
  cases Int.le_total 0 k with
  | inl nonnegative =>
    exact ⟨Int.le_trans hlo.1 (Int.mul_le_mul_of_nonneg_right hx.1 nonnegative),
      Int.le_trans (Int.mul_le_mul_of_nonneg_right hx.2 nonnegative) hhi.2⟩
  | inr nonpositive =>
    exact ⟨Int.le_trans hhi.1 (Int.mul_le_mul_of_nonpos_right hx.2 nonpositive),
      Int.le_trans (Int.mul_le_mul_of_nonpos_right hx.1 nonpositive) hlo.2⟩

def cornerLower (a b c d : Int) : Int := min (min (a*c) (a*d)) (min (b*c) (b*d))

def cornerUpper (a b c d : Int) : Int := max (max (a*c) (a*d)) (max (b*c) (b*d))

theorem pairWithin (x y : Int) : Between (min x y) x (max x y) ∧
    Between (min x y) y (max x y) := by
  by_cases ordered : x ≤ y
  · simp only [Int.min_def, Int.max_def, if_pos ordered]
    exact ⟨⟨Int.le_refl x, ordered⟩, ⟨ordered, Int.le_refl y⟩⟩
  · simp only [Int.min_def, Int.max_def, if_neg ordered]
    have reversed := Int.le_of_lt (Int.not_le.1 ordered)
    exact ⟨⟨reversed, Int.le_refl x⟩, ⟨Int.le_refl y, reversed⟩⟩

/-- The extreme products of the endpoints enclose every integer product. -/
theorem fourCornersContain {a b c d x y : Int}
    (hx : Between a x b) (hy : Between c y d) :
    Between (cornerLower a b c d) (x*y) (cornerUpper a b c d) := by
  let leftLow := min (a*c) (a*d)
  let leftHigh := max (a*c) (a*d)
  let rightLow := min (b*c) (b*d)
  let rightHigh := max (b*c) (b*d)
  have leftPair := pairWithin (a*c) (a*d)
  have rightPair := pairWithin (b*c) (b*d)
  have hleft : Between leftLow (a*y) leftHigh := by
    rw [Int.mul_comm a y]
    exact scaleWithin hy
      (by simpa only [Int.mul_comm c a] using leftPair.1)
      (by simpa only [Int.mul_comm d a] using leftPair.2)
  have hright : Between rightLow (b*y) rightHigh := by
    rw [Int.mul_comm b y]
    exact scaleWithin hy
      (by simpa only [Int.mul_comm c b] using rightPair.1)
      (by simpa only [Int.mul_comm d b] using rightPair.2)
  have lows := pairWithin leftLow rightLow
  have highs := pairWithin leftHigh rightHigh
  exact scaleWithin hx
    ⟨Int.le_trans lows.1.1 hleft.1, Int.le_trans hleft.2 highs.1.2⟩
    ⟨Int.le_trans lows.2.1 hright.1, Int.le_trans hright.2 highs.2.2⟩

def hornerLower (s lo hi c d a : Int) : Int :=
  cornerLower (lo + a*s) (hi + a*s) c d / s

def hornerUpper (s lo hi c d a : Int) : Int :=
  -((-cornerUpper (lo + a*s) (hi + a*s) c d) / s)

/-- Signed addition, corner products and directed rounding preserve one grid step. -/
theorem signedHornerStep {s lo x hi c q d a : Int}
    (hs : 0 < s) (hx : Between lo x hi) (hq : Between c q d) :
    Between (s * hornerLower s lo hi c d a) ((x + a*s)*q)
      (s * hornerUpper s lo hi c d a) := by
  have shifted : Between (lo + a*s) (x + a*s) (hi + a*s) :=
    ⟨Int.add_le_add_right hx.1 _, Int.add_le_add_right hx.2 _⟩
  have raw := fourCornersContain shifted hq
  have floorLe : s * hornerLower s lo hi c d a ≤ cornerLower (lo + a*s) (hi + a*s) c d :=
    Int.mul_ediv_self_le (Int.ne_of_gt hs)
  have ceilGe : cornerUpper (lo + a*s) (hi + a*s) c d ≤ s * hornerUpper s lo hi c d a := by
    let upper := cornerUpper (lo + a*s) (hi + a*s) c d
    have h : s * ((-upper) / s) ≤ -upper := Int.mul_ediv_self_le (Int.ne_of_gt hs)
    simpa [hornerUpper, Int.mul_neg] using Int.neg_le_neg h
  exact ⟨Int.le_trans floorLe raw.1, Int.le_trans raw.2 ceilGe⟩

theorem mixedSignControl :
    (cornerLower (-2) 3 (-5) 7 = -15) ∧ (cornerUpper (-2) 3 (-5) 7 = 21) := by
  decide

#print axioms scaleWithin
#print axioms pairWithin
#print axioms fourCornersContain
#print axioms signedHornerStep
#print axioms mixedSignControl

end BSDSignedHorner
