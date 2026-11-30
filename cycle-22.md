# Cycle 22 · Lean connects the bounds for one integration cell

We tested a model that brings the exponential, logarithm and polynomial calculations together for one slice. Lean recovered the slice's contribution and caught a bad logarithm bound that left the final printed interval unchanged. This checks the arithmetic of one slice, while the analytic link to the full derivative remains in the earlier notes.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 21 calculation](cycle-21.md) · [Lean file](CheckLogarithmCell.lean) · [Replay command script](replay_rational_horner.py)

## What Lean checks

For $`z=n/d`$ with $`0\leq n<d`$, the code expresses the ten-term logarithm sum and the geometric remainder bound over the common denominator $`21!\,d^{21}(d^2-n^2)`$. Lean checks that all the required odd divisors divide $`21!`$ exactly. For the two inputs $`1/129`$ and $`1/65`$ it checks the positive denominators, the remainder budgets from Cycle 21 and the grid endpoints, including the zero-input control. It also checks by cross multiplication that the rounded right endpoint interval includes both rational bounds used there.

The file imports the exponential computation from Cycle 20 and passes its computed band to all 48 signed Horner steps from Cycle 17. Its conditional theorem says that any rational input in that computed band gives a polynomial value in the resulting band. The finite replay combines this band with the squared logarithm, rounds the signed product outward and uses the width 1/64. The contribution agrees with Cycle 13's interval, where the exponential and logarithm endpoints were supplied as starting data.

```math
\left[\frac{-860881370}{64000000000000},\frac{-212464803}{64000000000000}\right].
```

## Replay, axiom lists and rejected variant

Run `python -B replay_rational_horner.py --cell` with Lean 4.8.0 on the path. The script builds the needed modules in a temporary directory. These are the exact axiom lists printed for the declarations of the new file.

| Lean declaration in `BSDLogarithmCell` | Axiom list |
| --- | --- |
| `logDivisionsExact` | `[]` |
| `logGridReplay` | `[]` |
| `logRightCoversRationalBounds` | `[]` |
| `floorAtRightDropsPartial` | `[]` |
| `rationalPolynomialCoveredFromInputs` | `[propext]` |
| `connectedCellReplay` | `[]` |
| `downstreamRoundingMasksDefect` | `[]` |

`propext` is Lean's built-in propositional extensionality axiom. The file adds no axioms.

In a disposable copy, replace `def logAtRight : Band := logRounded 1 65` with `def logAtRight : Band := ((logRounded 1 65).1, floorUpperAtRight)` and rerun. Lean exits 1 because the logarithm endpoint replay and the rational cover assertion become false. The bad upper endpoint is below even the positive partial sum. The final contribution still has the same grid endpoints because the squared logarithm rounds to the same interval in both cases. The file checks this equality separately. The initial Lean implementation also failed to compile because it used a reserved word for the local series sum. The replay uses a valid identifier.

The logarithm and exponential series are justified in the cited analysis. Their real-function interpretations, monotonicity, the Fourier-coefficient justification, the real integration step, the other cells, the tails and the Mellin representation remain outside the Lean check. [Cycle 11 analytic derivation](cycle-11.md) · [Cycle 19 exponential estimates](cycle-19.md) · [Cycle 21 logarithm estimates](cycle-21.md)
