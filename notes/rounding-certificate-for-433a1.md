# Checking the quadratic coefficient for 433.a1 in Lean

We asked Lean to redo the exact fraction arithmetic that turns an integral estimate into an estimate for the quadratic coefficient of 433.a1. In this arithmetic model it checked both allowances for the omitted parts and found that the whole coefficient interval lies between 0.9376406514186 and 0.9563497737749. The estimate explains part of a known result for one curve using separately justified inputs.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## Inputs and comparison

The [rational enclosure for 433.a1](second-derivative-of-433a1.md#2-the-computation-and-the-two-error-allowances) supplies the following inputs. The rate and exponential bounds are in the normalization $`\lambda=2\pi/\sqrt{433}`$, with $`q`$ an upper bound on $`e^{-\lambda}`$.

| Input | Value used |
| --- | --- |
| Rate interval | [301950616170765, 301950616170780] / 10¹⁵ |
| Exponential upper bound | 739374577136 / 10¹² |
| Finite integral | [199307367341174, 202133731702079] / 64000000000000 |
| Fourier allowance | 10913971297 / 10¹⁵ |
| Time allowance | 8888548599958 / 10¹⁵ |

The file evaluates the two rational majorants in the enclosure note by clearing positive denominators. For each majorant $`N/D`$, the integer allowance $`B`$ satisfies
```math
(B-1)D < 10^{15}N \leq BD.
```
The left inequality tests the least upward rounding; the right one tests that the budget is sufficient. Subtracting the sum of the allowances from the finite lower endpoint and adding it to the upper endpoint gives a positive integral. The [Mellin identity in the enclosure note](second-derivative-of-433a1.md#1-the-function-being-differentiated) identifies the ordinary second derivative as $`2\lambda J`$, making the quadratic coefficient $`\lambda J`$. The integer model recovers all three outward-rounded intervals.

| Quantity | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| Whole integral | 3.105278152134588 | 3.167239020416240 |
| Ordinary second derivative | 1.875281302837 | 1.912699547550 |
| Quadratic coefficient | 0.9376406514186 | 0.9563497737749 |

## Replay and failing controls

From the repository root, run with Lean 4.8.0:

```sh
lean formal-proofs/DerivativeBudget433.lean
```

The [Lean file](../formal-proofs/DerivativeBudget433.lean) reports an empty axiom list for each of its six theorems. In a scratch copy, replace the value of `fourierBudget` with 0 and run Lean on the copy. The Fourier ceiling theorem is rejected. Repeating this with `timeBudget` instead rejects the time ceiling theorem. These controls exercise the required inequalities even if the narrower interval would still be positive.

The [input computation](../computations/enclose_second_derivative_433a1.py) can be rerun with `python -B -m computations.enclose_second_derivative_433a1`. The Lean file takes the finite mesh, rate and exponential bounds as inputs. The analytic identity, exact lower vanishings, real-variable justification of the absolute majorants and the cell bounds stay with the cited results and the separate rational computation. The file checks the arithmetic transfer and does not formalize the L-function.
