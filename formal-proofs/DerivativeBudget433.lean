import Init

namespace BSD433DerivativeBudget

def rateScale : Int := 10^15
def rateLow : Int := 301950616170765
def rateHigh : Int := 301950616170780
def qScale : Int := 10^12
def qUpper : Int := 739374577136
def budgetScale : Int := 10^15
def fourierBudget : Int := 10913971297
def timeBudget : Int := 8888548599958
def meshDenominator : Int := 64000000000000
def meshLow : Int := 199307367341174
def meshHigh : Int := 202133731702079

def omittedRate : Int := 49 * rateLow

/-- Rational majorants from the companion note, with denominators cleared. -/
def fourierNumerator : Int :=
  2 * rateScale * (omittedRate^2 + 2 * rateScale * omittedRate + 2 * rateScale^2) *
    qUpper^49

def fourierDenominator : Int :=
  rateLow * omittedRate^2 * qScale^48 * (qScale - qUpper)

def timeNumerator : Int :=
  2 * rateScale * (48^2 * rateLow^2 + 96 * rateScale * rateLow + 2 * rateScale^2) *
    qUpper^48

def timeDenominator : Int :=
  rateLow^3 * (qScale^48 - qUpper^48)

def integralDenominator : Int := meshDenominator * budgetScale

def integralLow : Int :=
  meshLow * budgetScale - (fourierBudget + timeBudget) * meshDenominator

def integralHigh : Int :=
  meshHigh * budgetScale + (fourierBudget + timeBudget) * meshDenominator

def coefficientDenominator : Int := rateScale * integralDenominator
def coefficientLow : Int := rateLow * integralLow
def coefficientHigh : Int := rateHigh * integralHigh

def ceilDiv (n d : Int) : Int := -((-n) / d)

set_option maxRecDepth 4096 in
theorem inputSigns :
    0 < rateScale ∧ 0 < rateLow ∧ rateLow ≤ rateHigh ∧
    0 < qUpper ∧ qUpper < qScale ∧ 0 < budgetScale ∧
    0 < meshDenominator ∧ meshLow ≤ meshHigh := by
  decide

set_option maxRecDepth 4096 in
theorem fourierBudgetIsCeiling :
    0 < fourierDenominator ∧ 0 < fourierNumerator ∧
    (fourierBudget - 1) * fourierDenominator < budgetScale * fourierNumerator ∧
    budgetScale * fourierNumerator ≤ fourierBudget * fourierDenominator := by
  decide

set_option maxRecDepth 4096 in
theorem timeBudgetIsCeiling :
    0 < timeDenominator ∧ 0 < timeNumerator ∧
    (timeBudget - 1) * timeDenominator < budgetScale * timeNumerator ∧
    budgetScale * timeNumerator ≤ timeBudget * timeDenominator := by
  decide

set_option maxRecDepth 4096 in
theorem integralGrid :
    0 < integralDenominator ∧ 0 < integralLow ∧ integralLow ≤ integralHigh ∧
    10^15 * integralLow / integralDenominator = 3105278152134588 ∧
    ceilDiv (10^15 * integralHigh) integralDenominator = 3167239020416240 := by
  decide

set_option maxRecDepth 4096 in
theorem ordinaryDerivativeGrid :
    0 < coefficientDenominator ∧ 0 < coefficientLow ∧ coefficientLow ≤ coefficientHigh ∧
    10^12 * (2 * coefficientLow) / coefficientDenominator = 1875281302837 ∧
    ceilDiv (10^12 * (2 * coefficientHigh)) coefficientDenominator = 1912699547550 := by
  decide

set_option maxRecDepth 4096 in
theorem quadraticCoefficientGrid :
    10^13 * coefficientLow / coefficientDenominator = 9376406514186 ∧
    ceilDiv (10^13 * coefficientHigh) coefficientDenominator = 9563497737749 := by
  decide

#print axioms inputSigns
#print axioms fourierBudgetIsCeiling
#print axioms timeBudgetIsCeiling
#print axioms integralGrid
#print axioms ordinaryDerivativeGrid
#print axioms quadraticCoefficientGrid

end BSD433DerivativeBudget
