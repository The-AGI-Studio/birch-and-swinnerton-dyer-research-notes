import Init

namespace BSDExponentialInput

abbrev Band := Int × Int

def scale : Int := 10^12

def piScale : Int := 10^16

def rateScale : Int := 10^15

def factorial : Nat → Int
  | 0 => 1
  | n + 1 => (Int.ofNat (n + 1)) * factorial n

def ceilDiv (n d : Int) : Int := -((-n) / d)

def roundBand (lo hi denominator grid : Int) : Band :=
  (grid * lo / denominator, ceilDiv (grid * hi) denominator)

def atanDenominator (n : Int) : Int := factorial 33 * n^33

def atanLower (n : Int) : Int :=
  (List.range 16).foldl (fun acc k =>
    let power := 2*k + 1
    let term := (-1 : Int)^k * (factorial 33 / Int.ofNat power) * n^(33 - power)
    acc + term) 0

def atanUpper (n : Int) : Int := atanLower n + factorial 33 / 33

def piBand : Band :=
  let d5 := atanDenominator 5
  let d239 := atanDenominator 239
  roundBand (16*atanLower 5*d239 - 4*atanUpper 239*d5)
    (16*atanUpper 5*d239 - 4*atanLower 239*d5) (d5*d239) piScale

def rootLower : Int := 19723082923316

def rate : Band :=
  (2*piBand.1*scale*rateScale / (piScale*(rootLower+1)),
   ceilDiv (2*piBand.2*scale*rateScale) (piScale*rootLower))

def expDenominator (d : Int) : Int := factorial 21 * d^21

/-- The first `terms` Taylor terms of exp(-n/d), at denominator 21! times d^21. -/
def expNumerator (n d : Int) (terms : Nat) : Int :=
  (List.range terms).foldl (fun acc k =>
    acc + (-n)^k * d^(21-k) * (factorial 21 / factorial k)) 0

def expBand (numerators : Band) (d : Int) : Band :=
  roundBand (expNumerator numerators.2 d 22) (expNumerator numerators.1 d 21)
    (expDenominator d) scale

def qOne : Band := expBand rate rateScale

def qStep : Band := expBand rate (64*rateScale)

def multiplyPositive (first second : Band) : Band :=
  roundBand (first.1*second.1) (first.2*second.2) (scale*scale) scale

def qLeft : Band := multiplyPositive qOne qStep

def qRight : Band := multiplyPositive qLeft qStep

def qCell : Band := (qRight.1, qLeft.2)

theorem denominatorDivisionsExact :
    (List.range 17).all (fun k => factorial 33 % Int.ofNat (2*k+1) == 0) = true ∧
    (List.range 22).all (fun k => factorial 21 % factorial k == 0) = true := by
  decide

set_option maxRecDepth 4096 in
theorem constantsReplay :
    piBand = (31415926535897932, 31415926535897933) ∧
    0 < rootLower ∧
    rootLower^2 < 389*scale^2 ∧ 389*scale^2 < (rootLower+1)^2 ∧
    rate = (318570140966729, 318570140966746) ∧
    0 < rate.1 ∧ rate.1 ≤ rate.2 ∧ 3*rate.2 < rateScale := by
  decide

set_option maxRecDepth 4096 in
theorem qOneCoversRationalInputs :
    qOne.1 * expDenominator rateScale ≤ scale * expNumerator rate.2 rateScale 22 ∧
    scale * expNumerator rate.1 rateScale 21 ≤ qOne.2 * expDenominator rateScale := by
  decide

set_option maxRecDepth 4096 in
theorem endpointReplay :
    qOne = (727188070492, 727188070493) ∧ qStep = (995034709559, 995034709560) ∧
    qLeft = (723577370516, 723577370519) ∧ qRight = (719984598714, 719984598719) ∧
    qCell = (719984598714, 723577370519) := by
  decide

set_option maxRecDepth 4096 in
theorem floorAtOneExcludesLower :
    (scale * expNumerator rate.1 rateScale 21 / expDenominator rateScale)
      * expDenominator rateScale < scale * expNumerator rate.2 rateScale 22 := by
  decide

theorem controlsReplay :
    expBand (0, 0) 1 = (scale, scale) ∧
    expBand (1, 1) 4 = (778800783071, 778800783072) := by
  decide

#print axioms denominatorDivisionsExact
#print axioms constantsReplay
#print axioms qOneCoversRationalInputs
#print axioms endpointReplay
#print axioms floorAtOneExcludesLower
#print axioms controlsReplay

end BSDExponentialInput
