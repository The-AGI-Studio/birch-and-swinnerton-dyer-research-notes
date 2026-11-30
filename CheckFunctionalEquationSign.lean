import Lean

namespace FunctionalEquationSign

set_option maxRecDepth 8192
set_option maxHeartbeats 1500000

def discriminant (a b c : Int) : Int :=
  let b2 := 4*a
  let b4 := 2*b
  let b6 := 4*c+1
  let b8 := a * b6 - b * b
  (- (b2 * b2)) * b8 - 8 * b4 * b4 * b4 - 27 * b6 * b6 + 9 * b2 * b4 * b6

def invariantC4 (a b : Int) : Int := 16*a*a - 48*b

def primeByTrial (p : Nat) : Bool :=
  p > 3 && (List.range (p-2)).all (fun k => p % (k+2) != 0)

def nodeAbscissae (p : Nat) (a b c : Int) : List Nat :=
  let y : Int := ((p-1)/2 : Nat)
  (List.range p).filter fun z =>
    let x : Int := z
    (3*x*x+2*a*x+b) % p == 0 &&
      (y*y+y-x*x*x-a*x*x-b*x-c) % p == 0

def tangentSlopes (p : Nat) (a : Int) (x : Nat) : List Nat :=
  (List.range p).filter fun k =>
    let m : Int := k
    (m*m-(3*(x : Int)+a)) % p == 0

-- The model includes the local sign rule for a node and the sign at infinity.
def globalSignModel (slopes : List Nat) : Int :=
  let localSign : Int := if slopes.isEmpty then 1 else -1
  (-1 : Int) * localSign

theorem curveInvariants :
    discriminant 1 (-2) 0 = 389 ∧ invariantC4 1 (-2) = 112 ∧
    discriminant 0 (-1) 0 = 37 ∧ invariantC4 0 (-1) = 48 := by
  decide

theorem badPrimeInputs :
    primeByTrial 389 = true ∧ primeByTrial 37 = true ∧
    invariantC4 1 (-2) % 389 ≠ 0 ∧ invariantC4 0 (-1) % 37 ≠ 0 := by
  decide

theorem distinctTangentInputs :
    nodeAbscissae 389 1 (-2) 0 = [299] ∧ nodeAbscissae 37 0 (-1) 0 = [5] ∧
    (3*299+1 : Int) % 389 = 120 ∧ (3*5 : Int) % 37 = 15 := by
  decide

theorem slopeLists :
    tangentSlopes 389 1 299 = [148, 241] ∧ tangentSlopes 37 0 5 = [] := by
  decide

theorem oppositeSigns :
    globalSignModel (tangentSlopes 389 1 299) = 1 ∧
    globalSignModel (tangentSlopes 37 0 5) = -1 := by
  rw [slopeLists.1, slopeLists.2]
  decide

def completedLinear (factor0 factor1 central ordinaryLinear : Int) : Int :=
  factor0*ordinaryLinear + factor1*central

theorem ordinaryLinearZero (factor0 factor1 central ordinaryLinear : Int)
    (nonzeroFactor : factor0 ≠ 0) (zeroCentral : central = 0)
    (reflection : completedLinear factor0 factor1 central ordinaryLinear =
      -completedLinear factor0 factor1 central ordinaryLinear) :
    ordinaryLinear = 0 := by
  let value := completedLinear factor0 factor1 central ordinaryLinear
  have pairZero : value + value = 0 := calc
    value + value = value + (-value) := congrArg (fun x : Int => value + x) reflection
    _ = 0 := Int.add_right_neg value
  have doubleZero : (2 : Int) * value = 0 := calc
    (2 : Int) * value = (1 + 1) * value := rfl
    _ = value + value := by rw [Int.add_mul, Int.one_mul]
    _ = 0 := pairZero
  have completedZero : value = 0 := (Int.mul_eq_zero.mp doubleZero).resolve_left (by decide)
  have productZero : factor0 * ordinaryLinear = 0 := by
    simpa [completedLinear, zeroCentral] using (show completedLinear factor0 factor1 central ordinaryLinear = 0 from completedZero)
  exact (Int.mul_eq_zero.mp productZero).resolve_left nonzeroFactor

theorem evenCompletionCounterexample :
    completedLinear 1 1 1 (-1) = 0 ∧ (-1 : Int) ≠ 0 := by
  decide

#print axioms curveInvariants
#print axioms badPrimeInputs
#print axioms distinctTangentInputs
#print axioms slopeLists
#print axioms oppositeSigns
#print axioms ordinaryLinearZero
#print axioms evenCompletionCounterexample

end FunctionalEquationSign
