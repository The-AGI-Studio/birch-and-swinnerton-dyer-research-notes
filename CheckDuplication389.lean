import Init

/- Exact integer polynomial certificate used in the Cycle 7 regulator bound.
   Coefficients are stored in increasing degree order. -/
namespace BSDDuplication389

def addCoefficients : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a+b) :: addCoefficients p q

def scaleCoefficients (k : Int) : List Int → List Int
  | [] => []
  | a :: p => (k*a) :: scaleCoefficients k p

def multiplyCoefficients : List Int → List Int → List Int
  | [], _ => []
  | a :: p, q => addCoefficients (scaleCoefficients a q) (0 :: multiplyCoefficients p q)

def evalPolynomial (x : Int) : List Int → Int
  | [] => 0
  | a :: p => a+x*evalPolynomial x p

theorem evalAdd (x : Int) (p q : List Int) :
    evalPolynomial x (addCoefficients p q) = evalPolynomial x p + evalPolynomial x q := by
  induction p generalizing q with
  | nil => rw [addCoefficients, evalPolynomial, Int.zero_add]
  | cons a p ih =>
    cases q with
    | nil => exact (Int.add_zero (evalPolynomial x (a :: p))).symm
    | cons b q =>
      change a+b+x*evalPolynomial x (addCoefficients p q) =
        (a+x*evalPolynomial x p)+(b+x*evalPolynomial x q)
      rw [ih, Int.mul_add]
      let u := x*evalPolynomial x p
      let v := x*evalPolynomial x q
      change (a+b)+(u+v) = (a+u)+(b+v)
      rw [Int.add_assoc a b (u+v), ← Int.add_assoc b u v, Int.add_comm b u,
        Int.add_assoc u b v, ← Int.add_assoc a u (b+v)]

theorem evalScale (x k : Int) (p : List Int) :
    evalPolynomial x (scaleCoefficients k p) = k * evalPolynomial x p := by
  induction p with
  | nil => exact (Int.mul_zero k).symm
  | cons a p ih =>
    change k*a+x*evalPolynomial x (scaleCoefficients k p) = k*(a+x*evalPolynomial x p)
    rw [ih, Int.mul_add, Int.mul_left_comm x k]

theorem evalMultiply (x : Int) (p q : List Int) :
    evalPolynomial x (multiplyCoefficients p q) = evalPolynomial x p * evalPolynomial x q := by
  induction p with
  | nil => exact (Int.zero_mul (evalPolynomial x q)).symm
  | cons a p ih =>
    change evalPolynomial x (addCoefficients (scaleCoefficients a q)
      (0 :: multiplyCoefficients p q)) = (a+x*evalPolynomial x p)*evalPolynomial x q
    rw [evalAdd, evalScale]
    change a*evalPolynomial x q+(0+x*evalPolynomial x (multiplyCoefficients p q)) =
      (a+x*evalPolynomial x p)*evalPolynomial x q
    rw [Int.zero_add, ih, Int.add_mul, Int.mul_assoc]

def F : List Int := [3, -2, 4, 0, 1]
def G : List Int := [1, -8, 4, 4]
def A : List Int := [144, -32, -48]
def B : List Int := [-43, 40, -4, 12]

theorem certificateCoefficients :
    addCoefficients (multiplyCoefficients A F) (multiplyCoefficients B G)
      = [389, 0, 0, 0, 0, 0, 0] := by
  decide

theorem duplicationBezout (x : Int) :
    evalPolynomial x A * evalPolynomial x F + evalPolynomial x B * evalPolynomial x G
      = 389 := by
  rw [← evalMultiply, ← evalMultiply, ← evalAdd, certificateCoefficients]
  simp only [evalPolynomial, Int.mul_zero, Int.zero_add, Int.add_zero]

theorem affineCommonDivisor (x d : Int)
    (hf : d ∣ evalPolynomial x F) (hg : d ∣ evalPolynomial x G) : d ∣ (389 : Int) := by
  obtain ⟨u, hu⟩ := hf
  obtain ⟨v, hv⟩ := hg
  refine ⟨evalPolynomial x A * u + evalPolynomial x B * v, ?_⟩
  calc
    389 = evalPolynomial x A * evalPolynomial x F + evalPolynomial x B * evalPolynomial x G :=
      (duplicationBezout x).symm
    _ = d * (evalPolynomial x A * u + evalPolynomial x B * v) := by
      rw [hu, hv, Int.mul_add, Int.mul_left_comm (evalPolynomial x A) d,
        Int.mul_left_comm (evalPolynomial x B) d]

#print axioms certificateCoefficients
#print axioms duplicationBezout
#print axioms affineCommonDivisor

end BSDDuplication389
