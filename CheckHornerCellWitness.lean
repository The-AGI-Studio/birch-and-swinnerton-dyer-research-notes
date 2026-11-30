import CheckRationalHorner

namespace BSDHornerCellWitness
open BSDRationalHorner

/-- The input midpoint in grid units is half an odd integer. -/
def gridMidpoint : Int × Int := (1443561969233, 2)

def ordinaryDenominator : Int := cellScale * gridMidpoint.2

def directNumerator (n d : Int) : List Int → Nat → Int
  | [], _ => 0
  | a :: rest, i => a*n^i*d^rest.length + directNumerator n d rest (i + 1)

def directGridValue : Int × Int :=
  (cellScale * directNumerator gridMidpoint.1 ordinaryDenominator cellCoefficients 1,
   ordinaryDenominator ^ cellCoefficients.length)

def hornerGridValue : Int × Int := exactHorner cellScale gridMidpoint cellCoefficients

def witnessLower : Int := -896476799087

def witnessUpper : Int := witnessLower + 1

theorem midpointInput :
    gridMidpoint.1 = cellBand.1 + cellBand.2 ∧
    gridMidpoint.2 = 2 ∧ gridMidpoint.1 % 2 = 1 := by
  decide

theorem midpointInBand : Covers cellBand gridMidpoint := by
  change 0 < gridMidpoint.2 ∧ cellBand.1 * gridMidpoint.2 ≤ gridMidpoint.1 ∧
    gridMidpoint.1 ≤ cellBand.2 * gridMidpoint.2
  decide

theorem hornerModelEnclosesMidpoint : Covers cellPolynomial hornerGridValue :=
  cellRationalsCovered midpointInBand

set_option maxRecDepth 4096 in
theorem directMatchesHorner : directGridValue = hornerGridValue := by
  decide

set_option maxRecDepth 4096 in
theorem directHasTightBracket :
    0 < directGridValue.2 ∧
    witnessLower * directGridValue.2 < directGridValue.1 ∧
    directGridValue.1 < witnessUpper * directGridValue.2 ∧
    witnessUpper - witnessLower = 1 := by
  decide

#print axioms midpointInput
#print axioms midpointInBand
#print axioms hornerModelEnclosesMidpoint
#print axioms directMatchesHorner
#print axioms directHasTightBracket

end BSDHornerCellWitness
