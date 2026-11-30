# Cycle 16 · Lean checks the signed multiplication and rounding step

We tested a model of the rule that keeps intermediate values inside their bounds when a polynomial has signed coefficients. Lean accepted the general rule on its integer grid and rejected a variant that left out the corner giving −15. This checks one arithmetic step in the model, while the integral and the connection to the elliptic curve still rely on earlier computations and cited results.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 15 polynomial replay](cycle-15.md) · [Lean file](CheckSignedHorner.lean)

## What Lean checks

The theorem `fourCornersContain` covers all signed integers in two intervals, including singleton intervals. It bounds the product by the minimum and maximum of the four corner products. The argument checks separately whether the multiplying integer is nonnegative or nonpositive since a negative factor reverses inequalities. It applies the bound with one factor fixed and then with the other fixed. [Lean 4.8.0 integer order lemmas](https://github.com/leanprover/lean4/blob/v4.8.0/src/Init/Data/Int/Order.lean#L377-L399)

For `signedHornerStep`, let $`S>0`$ be an integer scale, $`X\in[\ell,u]`$ the scaled integer input to the step, $`Y\in[c,d]`$ the scaled integer polynomial variable and $`a`$ the signed integer coefficient. Shift the first interval by $`aS`$. Write $`m`$ and $`M`$ for the minimum and maximum of the four products of the shifted endpoints with $`c`$ and $`d`$. Lean checks

```math
S\left\lfloor\frac{m}{S}\right\rfloor
  \leq (X+aS)Y
  \leq S\left\lceil\frac{M}{S}\right\rceil.
```

Here the raw product is at scale $`S^2`$ and the outward endpoints stored by the algorithm are at scale $`S`$. The lower endpoint uses integer division by the positive scale. The upper endpoint negates the result of dividing the negative numerator. [Cycle 14 rounding check](cycle-14.md) · [Lean 4.8.0 integer division lemmas](https://github.com/leanprover/lean4/blob/v4.8.0/src/Init/Data/Int/DivModLemmas.lean#L419-L436)

The control uses integer intervals from −2 to 3 and from −5 to 7. The four corners give bounds −15 and 21. Pairing just the two left endpoints and the two right endpoints gives bounds 10 and 21 and excludes the admissible product of 3 and −5.

## Replay, axiom lists and rejected variant

Run `lean CheckSignedHorner.lean` with Lean 4.8.0. The file imports only `Init`. Its exact printed dependencies are below. `propext` is Lean's built-in axiom of propositional extensionality. The file adds no axioms.

| Lean declaration in `BSDSignedHorner` | Axiom list |
| --- | --- |
| `scaleWithin` | `[propext]` |
| `pairWithin` | `[propext]` |
| `fourCornersContain` | `[propext]` |
| `signedHornerStep` | `[propext]` |
| `mixedSignControl` | `[]` |

In a disposable copy, replace `cornerLower (-2) 3 (-5) 7` in the control statement with `min ((-2 : Int) * (-5)) (3 * 7)` and rerun the command on that copy. Lean's `decide` rejects the resulting assertion with exit status 1. An initial implementation also failed to compile when it supplied the numerator as a named argument to the division lemma. The replay file uses the target inequality to infer the numerator.

The Lean statement covers one step for grid inputs. Cycle 15 separately gives an argument for real values inside the band and a rational computation of the rounding budget across all 48 steps. Lean has yet to check that real-valued recurrence or the rounding budget across the full recurrence. The input bounds for the exponential and logarithm, the Fourier coefficients, integration and tail estimates, and the analytic relation to the L-function also remain outside this check. [Cycle 11 derivative certificate](cycle-11.md) · [Cycle 15 rounding budget](cycle-15.md)
