import CheckExponentialInput
import CheckRationalHorner

namespace BSDLogarithmCell

abbrev Band := BSDIntegrationCell.Band

def scale : Int := BSDExponentialInput.scale

def seriesFactorial : Int := BSDExponentialInput.factorial 21

/-- For z = n/d, use 21! d^21 (d² - n²) as the common denominator. -/
def logDenominator (n d : Int) : Int := seriesFactorial * d^21 * (d^2 - n^2)

def logPartialNumerator (n d : Int) : Int :=
  let seriesSum := (List.range 10).foldl (fun acc k =>
    let power := 2*k + 1
    acc + 2 * n^power * d^(21-power) * (seriesFactorial / Int.ofNat power)) 0
  seriesSum * (d^2 - n^2)

def logTailNumerator (n d : Int) : Int := 2 * n^21 * d^2 * (seriesFactorial / 21)

def logUpperNumerator (n d : Int) : Int := logPartialNumerator n d + logTailNumerator n d

def logRounded (n d : Int) : Band :=
  BSDExponentialInput.roundBand (logPartialNumerator n d) (logUpperNumerator n d)
    (logDenominator n d) scale

def floorUpperAtRight : Int := scale * logUpperNumerator 1 65 / logDenominator 1 65

def logAtLeft : Band := logRounded 1 129

def logAtRight : Band := logRounded 1 65

def logCell : Band := (logAtLeft.1, logAtRight.2)

def squareBand (bound : Band) : Band := BSDIntegrationCell.multiply bound bound

def logSquared : Band := squareBand logCell

def expCell : Band := BSDExponentialInput.qCell

def polynomial : Band :=
  BSDRationalHorner.gridHorner scale expCell BSDIntegrationCell.coefficients

def contribution : Band × Int :=
  (BSDIntegrationCell.multiply logSquared polynomial, BSDIntegrationCell.widthDenominator * scale)

theorem logDivisionsExact :
    (List.range 11).all (fun k => seriesFactorial % Int.ofNat (2*k+1) == 0) = true := by
  decide

set_option maxRecDepth 4096 in
theorem logGridReplay :
    0 < logDenominator 1 129 ∧ 0 < logDenominator 1 65 ∧
    logTailNumerator 1 129 * 10^46 < 5 * logDenominator 1 129 ∧
    logTailNumerator 1 65 * 10^40 < 9 * logDenominator 1 65 ∧
    logRounded 0 1 = (0, 0) ∧
    logAtLeft = (15504186535, 15504186536) ∧
    logAtRight = (30771658666, 30771658667) := by
  decide

set_option maxRecDepth 4096 in
theorem logRightCoversRationalBounds :
    logAtRight.1 * logDenominator 1 65 ≤ scale * logPartialNumerator 1 65 ∧
    scale * logUpperNumerator 1 65 ≤ logAtRight.2 * logDenominator 1 65 := by
  decide

set_option maxRecDepth 4096 in
theorem floorAtRightDropsPartial :
    floorUpperAtRight * logDenominator 1 65 <
      scale * logPartialNumerator 1 65 := by
  decide

theorem rationalPolynomialCoveredFromInputs {n d : Int}
    (hq : BSDRationalHorner.Covers expCell (n, d)) :
    BSDRationalHorner.Covers polynomial
      (BSDRationalHorner.exactHorner scale (n, d) BSDIntegrationCell.coefficients) :=
  BSDRationalHorner.hornerCovered (by decide : 0 < scale) hq BSDIntegrationCell.coefficients

set_option maxRecDepth 4096 in
theorem connectedCellReplay :
    expCell = (719984598714, 723577370519) ∧
    polynomial = (-909162462452, -883871288703) ∧
    logSquared = (240379800, 946894978) ∧
    contribution = ((-860881370, -212464803), 64000000000000) ∧
    contribution = BSDIntegrationCell.contribution := by
  decide

set_option maxRecDepth 4096 in
theorem downstreamRoundingMasksDefect :
    BSDIntegrationCell.multiply (squareBand (logAtLeft.1, floorUpperAtRight))
      polynomial = contribution.1 := by
  decide

#print axioms logDivisionsExact
#print axioms logGridReplay
#print axioms logRightCoversRationalBounds
#print axioms floorAtRightDropsPartial
#print axioms rationalPolynomialCoveredFromInputs
#print axioms connectedCellReplay
#print axioms downstreamRoundingMasksDefect

end BSDLogarithmCell
