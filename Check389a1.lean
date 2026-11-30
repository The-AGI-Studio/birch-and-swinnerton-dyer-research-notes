import Init

/- A finite calculation for the indicated affine model over the integers
   and its reduction modulo 11. No external libraries are used. -/
namespace BSD389a1

def curveDifference (x y : Int) : Int :=
  y*y + y - (x*x*x + x*x - 2*x)

def onIntegralCurve (point : Int × Int) : Bool :=
  curveDifference point.1 point.2 == 0

def P : Int × Int := (0, 0)
def Q : Int × Int := (1, 0)
def S : Int × Int := (-2, -1)

def mod11 (x : Int) : Nat := (x % 11).toNat

-- The residues 0 through 10 are the affine coordinates. None is infinity.
abbrev Point := Option (Nat × Nat)

def reducePoint (point : Int × Int) : Point :=
  some (mod11 point.1, mod11 point.2)

def residues : List Nat := List.range 11

def affinePoints : List (Nat × Nat) :=
  residues.foldr (fun x rest =>
    (residues.filterMap fun y =>
      if mod11 (curveDifference (Int.ofNat x) (Int.ofNat y)) == 0
      then some (x, y) else none) ++ rest) []

def allPoints : List Point := none :: affinePoints.map some

-- For a nonzero residue d, Fermat's little theorem gives d^9 = d^(-1).
def inverse11 (d : Int) : Int :=
  Int.ofNat ((mod11 d)^9 % 11)

def add (p q : Point) : Point :=
  match p, q with
  | none, q => q
  | p, none => p
  | some (x₀, y₀), some (u₀, v₀) =>
    let x := Int.ofNat x₀
    let y := Int.ofNat y₀
    let u := Int.ofNat u₀
    let v := Int.ofNat v₀
    if x = u ∧ mod11 (y+v+1) = 0 then none
    else
      let slope :=
        if x = u then mod11 ((3*x*x + 2*x - 2) * inverse11 (2*y+1))
        else mod11 ((v-y) * inverse11 (u-x))
      let m := Int.ofNat slope
      let a := Int.ofNat (mod11 (m*m-1-x-u))
      some (mod11 a, mod11 (m*(x-a)-y-1))

def doubles : List Point := allPoints.map fun p => add p p

def doubleImage : List Point :=
  allPoints.filter fun p => doubles.contains p

def separatesNonzeroCombinations (p q : Point) : Bool :=
  !(doubleImage.contains p) &&
  !(doubleImage.contains q) &&
  !(doubleImage.contains (add p q))

theorem finiteWitnessAt11 :
    onIntegralCurve P = true ∧ onIntegralCurve Q = true ∧ onIntegralCurve S = true ∧
    (389 : Nat) % 11 = 4 ∧
    allPoints.length = 16 ∧
    doubles.all (fun p => allPoints.contains p) = true ∧
    doubleImage = [none, some (3, 5), some (6, 4), some (6, 6)] ∧
    add (reducePoint P) (reducePoint Q) = reducePoint S ∧
    separatesNonzeroCombinations (reducePoint P) (reducePoint Q) = true := by
  decide

theorem duplicateControl :
    separatesNonzeroCombinations (reducePoint P) (reducePoint P) = false := by
  decide

#print axioms finiteWitnessAt11
#print axioms duplicateControl

end BSD389a1
