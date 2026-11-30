# Cycle 27 · Lean replays the first 64 integration cells

We tested the arithmetic model for the first 64 pieces of the integral used in the derivative calculation for 389.a1. Lean recomputed their subtotal, checked the intermediate rounding, and rejected an upper bound rounded in the wrong direction. This checks the arithmetic for one part of the integral, while the connection to the curve’s actual derivative still depends on the real-function bounds and the rest of the calculation.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Research summary](research-summary.md) · [Mesh replay in Python](cycle-23.md) · [Lean file](CheckFirstMeshBlock.lean) · [Replay script](replay_rational_horner.py)

## What Lean recomputes

The 64 cells have left indices 64 through 127 and cover the time range from 1 to 2. Each cell has width 1/64. Lean anchors the first exponential interval and its one-step multiplier to the Cycle 20 computation, and reuses the same list of 48 Fourier coefficients as Cycle 22. Eight groups of eight cells use shared exponential checkpoints. Lean checks that each computed final checkpoint is the next group’s input.

For every logarithm endpoint, Lean checks that the scaling uses the prescribed power of two and that the normalized argument lies between 1 and 2. With $`z=(u-1)/(u+1)`$, it computes the lower partial sum and adds the rational remainder allowance from Cycle 22.

```math
L(u)=2\sum_{j=0}^{9}\frac{z^{2j+1}}{2j+1},
\qquad R(u)=\frac{2z^{21}}{21(1-z^2)}.
```

It checks the outward rounding by cross multiplication against both rational bounds. In each cell it also checks the outward rounding of the exponential update, every one of the 48 polynomial steps, the logarithm square and the final signed product. For products it compares the grid endpoints with the minimum and maximum of the four exact corner products. The second cell repeats the earlier control and gives $`[-860881370,-212464803]/64000000000000`$. Adding the eight recomputed groups gives:

```math
\left[\frac{-4941079466712}{64000000000000},
      \frac{-4587146266949}{64000000000000}\right].
```

This is a match for the first 64-cell subtotal in Cycle 23. The width is 353933199763 divided by 64000000000000. The integer arithmetic is exact, and rounding allowances are included at each step. The real log-series inequality, analytic control of the exponential, interpretation as an integral and Fourier truncation remain justified outside this Lean file. [Cycle 11 analytic setup](cycle-11.md) · [Cycle 20 exponential input](cycle-20.md) · [Cycle 22 logarithm and one-cell replay](cycle-22.md) · [Cycle 25 omitted tails](cycle-25.md)

## Replay and false variant

Run `python -B replay_rational_horner.py --block` with Lean 4.8.0 on the path. The script compiles the imported modules in a temporary directory. These are the exact axiom lists it prints for the new declarations.

| Declaration in `BSDFirstMeshBlock` | Axiom list |
| --- | --- |
| `exponentialInputsMatch`, `priorCellControl`, `secondLogNodeCovered` | `[]` |
| `replay64`, `replay72`, `replay80`, `replay88` | `[]` |
| `replay96`, `replay104`, `replay112`, `replay120` | `[]` |
| `firstBlockReplay` | `[]` |

In a disposable copy, change the line `let grid := roundLogNode bounds` in `checkedLogNode` to the two lines below. Lean exits 1 at the direct intermediate test `secondLogNodeCovered`. The upper endpoint at time 66/64 falls from 30771658667 to 30771658666 on the grid with denominator 10^12. The direct test matters because the final rounded contribution of the second cell can hide this defect.

```lean
  let grid := roundLogNode bounds
  let grid := if k = 66 then (grid.1, scale * bounds.upper / bounds.denominator) else grid
```
