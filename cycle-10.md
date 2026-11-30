# Cycle 10 · A Lean check of the first nonzero term

We asked Lean to check a simple model of the last step in the rank audit. Lean verified that if the first two coefficients are zero and the next one is nonzero, that next coefficient is the first nonzero term. This checks the deduction for a sequence of coefficients and leaves the elliptic-curve theorems and the numerical calculation outside the formal check.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 9, analytic-rank audit](cycle-09.md) · [Lean file](CheckAnalyticRankStep.lean)

## What Lean checks

The definition `FirstNonzero zero coeff n` says that every coefficient with index less than `n` equals the designated zero and that the coefficient at `n` differs from zero. The theorem `firstNonzeroTwo` works for a sequence in any type. Its inputs are the following three conditions.

```math
c_0=0,\qquad c_1=0,\qquad c_2\ne0.
```

The theorem checks that index 2 meets the definition. The decimal-endpoint theorem separately checks the integer ordering below. Dividing each quantity by 100,000,000,000 gives the positive endpoint ordering used in the preceding audit.

```math
0<151863297799<151863302315<200000000000.
```

A third theorem applies the implication to a sample sequence whose only nonzero entry is at index 2. Its integer value is the lower numerator above, chosen to exercise the implication in the model.

## Replay and limits

Run `lean CheckAnalyticRankStep.lean` with Lean 4.8.0. The file imports only `Init`. The run exited 0 and Lean printed no axiom dependencies for any of the three statements.

For the failing control, in a disposable copy change `if n = 2 then lowerNumerator else 0` to `if n = 3 then lowerNumerator else 0` and run Lean on that copy. The changed sample has zero at index 2. Lean rejected the claim that this entry is nonzero and exited 1.

For the actual L-function of 389.a1, modularity and the Gross–Zagier–Kolyvagin implication are cited in Cycle 9. That audit obtains the exact lower vanishing from the cited theorem and the rank lower bound, and uses a numerical enclosure to obtain the nonzero second derivative. The identification of the quadratic Taylor coefficient as half the second derivative, and the enclosure itself, remain outside this Lean file. [Cycle 9, dependency table and error budget](cycle-09.md)
