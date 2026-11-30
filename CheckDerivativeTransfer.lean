import CheckExponentialInput
import CheckMeshCoverage

namespace BSDDerivativeTransfer

def rateScale : Int := BSDExponentialInput.rateScale

def rateLow : Int := BSDExponentialInput.rate.1

def rateHigh : Int := BSDExponentialInput.rate.2

def qScale : Int := BSDExponentialInput.scale

def qUpper : Int := BSDExponentialInput.qOne.2

def budgetScale : Int := 10^15

def budgetFourier : Int := 4346674220

def budgetTime : Int := 3767098495066

def omittedRate : Int := 49 * rateLow

/-- The Fourier-tail majorant after multiplying out its denominators. -/
def fourierNumerator : Int :=
  2*rateScale * (omittedRate^2 + 2*rateScale*omittedRate + 2*rateScale^2) * qUpper^49

def fourierDenominator : Int := rateLow * omittedRate^2 * qScale^48 * (qScale-qUpper)

/-- The time-tail majorant after multiplying out its denominators. -/
def timeNumerator : Int :=
  2*rateScale * (48^2*rateLow^2 + 96*rateScale*rateLow + 2*rateScale^2) * qUpper^48

def timeDenominator : Int := rateLow^3 * (qScale^48 - qUpper^48)

def integralDenominator : Int := BSDMeshCoverage.denominator * budgetScale

def integralLowerNumerator : Int :=
  BSDMeshCoverage.lowerTotal * budgetScale - (budgetFourier + budgetTime) * BSDMeshCoverage.denominator

def integralUpperNumerator : Int :=
  BSDMeshCoverage.upperTotal * budgetScale + (budgetFourier + budgetTime) * BSDMeshCoverage.denominator

def derivativeDenominator : Int := rateScale * integralDenominator

def derivativeLowerNumerator : Int := 2 * rateLow * integralLowerNumerator

def derivativeUpperNumerator : Int := 2 * rateHigh * integralUpperNumerator

set_option maxRecDepth 4096 in
theorem arithmeticInputs :
    rateLow = 318570140966729 ∧ rateHigh = 318570140966746 ∧
    0 < rateLow ∧ rateLow ≤ rateHigh ∧
    qUpper = 727188070493 ∧ qScale = 1000000000000 ∧ 0 < qUpper ∧ qUpper < qScale ∧
    BSDMeshCoverage.lowerTotal = 151387912534730 ∧
    BSDMeshCoverage.upperTotal = 153695805100515 ∧
    BSDMeshCoverage.denominator = 64000000000000 := by
  decide

set_option maxRecDepth 4096 in
theorem fourierAllowanceReplay :
    0 < fourierDenominator ∧ 0 < fourierNumerator ∧
    (budgetFourier - 1) * fourierDenominator < budgetScale * fourierNumerator ∧
    budgetScale * fourierNumerator ≤ budgetFourier * fourierDenominator := by
  decide

set_option maxRecDepth 4096 in
theorem timeAllowanceReplay :
    0 < timeDenominator ∧ 0 < timeNumerator ∧
    (budgetTime - 1) * timeDenominator < budgetScale * timeNumerator ∧
    budgetScale * timeNumerator ≤ budgetTime * timeDenominator := by
  decide

set_option maxRecDepth 4096 in
theorem enlargedIntegralPositive :
    0 < integralDenominator ∧ 0 < integralLowerNumerator ∧
    integralLowerNumerator ≤ integralUpperNumerator := by
  decide

set_option maxRecDepth 4096 in
theorem ordinaryDerivativeGridReplay :
    0 < derivativeDenominator ∧ 0 < derivativeLowerNumerator ∧
    derivativeLowerNumerator ≤ derivativeUpperNumerator ∧
    10^12 * derivativeLowerNumerator / derivativeDenominator = 1504711705263 ∧
    BSDExponentialInput.ceilDiv (10^12 * derivativeUpperNumerator) derivativeDenominator =
      1532493386416 := by
  decide

#print axioms arithmeticInputs
#print axioms fourierAllowanceReplay
#print axioms timeAllowanceReplay
#print axioms enlargedIntegralPositive
#print axioms ordinaryDerivativeGridReplay

end BSDDerivativeTransfer
