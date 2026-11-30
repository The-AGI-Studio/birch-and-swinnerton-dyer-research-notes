import Init

namespace BSDAnalyticRank

/-- `n` is the first index with a coefficient different from the designated zero. -/
def FirstNonzero {A : Type u} (zero : A) (coeff : Nat → A) (n : Nat) : Prop :=
  (∀ k, k < n → coeff k = zero) ∧ coeff n ≠ zero

/-- The final step in the audit, with the three coefficient facts as inputs. -/
theorem firstNonzeroTwo {A : Type u} (zero : A) (coeff : Nat → A)
    (h0 : coeff 0 = zero) (h1 : coeff 1 = zero) (h2 : coeff 2 ≠ zero) :
    FirstNonzero zero coeff 2 := by
  refine ⟨?_, h2⟩
  intro k hk
  cases k with
  | zero => exact h0
  | succ k =>
    cases k with
    | zero => exact h1
    | succ k =>
      exact False.elim (Nat.not_lt_zero k
        (Nat.lt_of_succ_lt_succ (Nat.lt_of_succ_lt_succ hk)))

-- The printed decimal endpoints of the unhalved derivative, scaled by 10^11.
def decimalScale : Nat := 100000000000
def lowerNumerator : Nat := 151863297799
def upperNumerator : Nat := 151863302315

theorem decimalEndpoints :
    0 < lowerNumerator ∧ lowerNumerator < upperNumerator ∧
    upperNumerator < 2 * decimalScale := by decide

-- A finite model to exercise the implication, with no analytic interpretation.
def sampleCoefficients (n : Nat) : Nat := if n = 2 then lowerNumerator else 0

theorem sampleFirstNonzero : FirstNonzero 0 sampleCoefficients 2 :=
  firstNonzeroTwo 0 sampleCoefficients (by decide) (by decide) (by decide)

#print axioms firstNonzeroTwo
#print axioms decimalEndpoints
#print axioms sampleFirstNonzero

end BSDAnalyticRank
