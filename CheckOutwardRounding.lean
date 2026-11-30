import Init

namespace BSDOutwardRounding

def floorScaled (scale numerator : Int) : Int := numerator / scale

def ceilScaled (scale numerator : Int) : Int := -((-numerator) / scale)

/-- The rounded lower endpoint is at most the input and less than one unit away. -/
theorem floorScaledBounds (scale numerator : Int) (positive : 0 < scale) :
    scale * floorScaled scale numerator ≤ numerator ∧
    numerator < scale * floorScaled scale numerator + scale :=
  ⟨Int.mul_ediv_self_le (Int.ne_of_gt positive), Int.lt_mul_ediv_self_add positive⟩

/-- The rounded upper endpoint is at least the input and less than one unit away. -/
theorem ceilScaledBounds (scale numerator : Int) (positive : 0 < scale) :
    numerator ≤ scale * ceilScaled scale numerator ∧
    scale * ceilScaled scale numerator - scale < numerator := by
  have h := floorScaledBounds scale (-numerator) positive
  constructor
  · simpa [floorScaled, ceilScaled, Int.mul_neg] using Int.neg_le_neg h.1
  · simpa [floorScaled, ceilScaled, Int.mul_neg, Int.neg_add, Int.sub_eq_add_neg]
      using Int.neg_lt_neg h.2

/-- Directed rounding preserves any enclosure already expressed in integer numerators. -/
theorem roundContains {scale lower upper value : Int}
    (positive : 0 < scale) (lowerBound : lower ≤ value) (upperBound : value ≤ upper) :
    scale * floorScaled scale lower ≤ value ∧ value ≤ scale * ceilScaled scale upper :=
  ⟨Int.le_trans (floorScaledBounds scale lower positive).1 lowerBound,
    Int.le_trans upperBound (ceilScaledBounds scale upper positive).1⟩

def cellScale : Int := 1000000000000
def cellUpperCorner : Int := -212464803604169399400

theorem checkedCellUpperCorner :
    cellUpperCorner ≤ cellScale * ceilScaled cellScale cellUpperCorner := by
  decide

theorem inwardCellMiss :
    cellUpperCorner - cellScale * floorScaled cellScale cellUpperCorner = 395830600600 := by
  decide

#print axioms floorScaledBounds
#print axioms ceilScaledBounds
#print axioms roundContains
#print axioms checkedCellUpperCorner
#print axioms inwardCellMiss

end BSDOutwardRounding
