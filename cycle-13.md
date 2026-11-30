# Cycle 13 · One full integration cell in Lean

We checked a model of one small slice of the calculation for 389.a1. Lean and Python produced the same bounds for that slice, and both rejected a change that rounded the upper endpoint inward. The check covers one slice of the finite calculation, while the bounds for the full integral still depend on the other slices and the tail estimates.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 11 rational enclosure](cycle-11.md) · [Python replay](replay_integration_cell.py) · [Lean replay](ReplayIntegrationCell.lean)

## The cell and its inputs

This is the second of the 3,008 time cells used in Cycle 11, from $`65/64`$ to $`66/64`$. It uses all 48 Fourier coefficients, including negative ones. The polynomial is negative throughout its computed range on this cell, so the upper bound must handle a negative number correctly. The interval is one part of the finite integral before reflection, tail errors or multiplication by the rate.

Cycle 11 generates the input enclosures for $`q(1)=e^{-\lambda}`$, the exponential multiplier $`e^{-\lambda/64}`$, and the logarithm at both cell endpoints. Python regenerates these from the same rational series and point-count calculations. The Lean file takes their scaled integer endpoints and the 48 coefficients as its starting data. It performs both exponential updates, takes the cell enclosures, evaluates the signed polynomial by Horner's rule, squares the logarithm, multiplies the intervals and applies the width of the cell.

Let $`S=10^{12}`$. The product of two scaled intervals first takes the minimum and maximum of the four integer corner products. It rounds the minimum down and the maximum up when dividing by $`S`$. Thus every stage table entry represents an interval with denominator $`S`$, apart from the last row, which includes the width $`1/64`$.

| Stage | Lower numerator | Upper numerator | Denominator |
| --- | ---: | ---: | ---: |
| Exponential at 1 | 727188070492 | 727188070493 | 1000000000000 |
| Exponential multiplier | 995034709559 | 995034709560 | 1000000000000 |
| Exponential over the cell | 719984598714 | 723577370519 | 1000000000000 |
| Logarithm over the cell | 15504186535 | 30771658667 | 1000000000000 |
| Signed Fourier polynomial | −909162462452 | −883871288703 | 1000000000000 |
| Squared logarithm | 240379800 | 946894978 | 1000000000000 |
| Contribution of the cell | −860881370 | −212464803 | 64000000000000 |

The included contribution interval is

```math
\left[\frac{-860881370}{64000000000000},\,
      \frac{-212464803}{64000000000000}\right].
```

## Replay and failed controls

Run `python replay_integration_cell.py` using Python's standard library, or `lean ReplayIntegrationCell.lean` using Lean 4.8.0. Lean accepted the finite replay theorem and reported an empty axiom list. An initial run met Lean's default recursion-depth limit while reducing the full Horner computation. A local recursion-depth setting of 4,096 for that theorem let the same statement finish with kernel evaluation.

Run `python replay_integration_cell.py --inward` to floor the last upper endpoint. Its final numerator becomes −212464804. At the raw product scale $`S^2`$, this excludes the largest corner by exactly 395830600600 units, so the control exits 1. In a disposable Lean copy, replace `roundOutward corners` in the definition of `contribution` by `(corners.1 / scale, corners.2 / scale)`. Lean rejects the stated contribution.

The Python and Lean replays agree on the finite arithmetic. The derivation of the logarithm and exponential bounds, the connection to the continuous integrand, the sum over all cells and the omitted tails remain outside the Lean replay. [Cycle 11 error budget](cycle-11.md) · [Cycle 12 tail-budget check](cycle-12.md)
