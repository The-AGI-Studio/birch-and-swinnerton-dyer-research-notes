import Init

namespace BSDIntegrationCell

abbrev Band := Int × Int

def scale : Int := 1000000000000

def rawProduct (left right : Band) : Band :=
  let a := left.1 * right.1
  let b := left.1 * right.2
  let c := left.2 * right.1
  let d := left.2 * right.2
  (min (min a b) (min c d), max (max a b) (max c d))

def roundOutward (corners : Band) : Band :=
  (corners.1 / scale, -((-corners.2) / scale))

def multiply (left right : Band) : Band :=
  roundOutward (rawProduct left right)

def coefficients : List Int :=
  [1, -2, -2, 2, -3, 4, -5, 0, 1, 6, -4, -4, -3, 10, 6, -4,
   -6, -2, 5, -6, 10, 8, -4, 0, 4, 6, 4, -10, -6, -12, 4, 8,
   8, 12, 15, 2, -8, -10, 6, 0, -3, -20, 12, -8, -3, 8, -2, 8]

def horner (coeff : List Int) (q : Band) : Band :=
  coeff.reverse.foldl (fun acc a =>
    multiply (acc.1 + a*scale, acc.2 + a*scale) q) (0, 0)

def qInitial : Band := (727188070492, 727188070493)
def step : Band := (995034709559, 995034709560)
def qLeft : Band := multiply qInitial step
def qRight : Band := multiply qLeft step
def qCell : Band := (qRight.1, qLeft.2)
def logAtLeft : Band := (15504186535, 15504186536)
def logAtRight : Band := (30771658666, 30771658667)
def logCell : Band := (logAtLeft.1, logAtRight.2)
def polynomial : Band := horner coefficients qCell
def logSquared : Band := multiply logCell logCell
def corners : Band := rawProduct logSquared polynomial

-- The contribution interval is given by its two numerators and a common denominator.
def widthDenominator : Int := 64
def contribution : Band × Int :=
  (roundOutward corners, widthDenominator * scale)

set_option maxRecDepth 4096 in
theorem replayIntegrationCell :
    qLeft = (723577370516, 723577370519) ∧
    qRight = (719984598714, 719984598719) ∧
    qCell = (719984598714, 723577370519) ∧
    polynomial = (-909162462452, -883871288703) ∧
    logSquared = (240379800, 946894978) ∧
    corners = (-860881369881912366056, -212464803604169399400) ∧
    contribution = ((-860881370, -212464803), 64000000000000) := by
  decide

#print axioms replayIntegrationCell

end BSDIntegrationCell
