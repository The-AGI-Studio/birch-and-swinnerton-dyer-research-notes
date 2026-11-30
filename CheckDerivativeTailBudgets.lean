import Init

namespace BSDDerivativeTailBudgets

def cutoff : Nat := 48
def firstOmittedRateNumerator : Nat := 3 * (cutoff + 1)

/-- Numerator of the Fourier-tail majorant at rate 3/10 and exponential 3/4. -/
def fourierNumerator : Nat :=
  let k := firstOmittedRateNumerator
  80 * (k^2 + 20*k + 200) * 3^(cutoff + 1)

def fourierDenominator : Nat :=
  3 * firstOmittedRateNumerator^2 * 4^(cutoff + 1)

/-- Numerator of the time-tail majorant, with the same rate and exponential. -/
def timeNumerator : Nat :=
  20 * (9*cutoff^2 + 60*cutoff + 200) * 3^cutoff

def timeDenominator : Nat := 27 * (4^cutoff - 3^cutoff)

/-- The Fourier majorant is below 1/40000 after cross multiplication. -/
theorem fourierBudget :
    0 < fourierDenominator ∧ 40000 * fourierNumerator < fourierDenominator := by
  decide

/-- The time majorant is below 1/50 after cross multiplication. -/
theorem timeBudget :
    0 < timeDenominator ∧ 50 * timeNumerator < timeDenominator := by
  decide

#print axioms fourierBudget
#print axioms timeBudget

end BSDDerivativeTailBudgets
