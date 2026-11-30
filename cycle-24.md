# Cycle 24 · Lean checks the mesh coverage and subtotals

We tested a model that checks the labels and adds the subtotals for the derivative calculation. Lean accepted the entire sequence and the addition of all 47 subtotals, and rejected a relabelling that kept their count and values. This checks the assembly of the supplied numbers, while the calculation of each block and the analytic link to the derivative remain separate.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Research summary](research-summary.md) · [Cycle 23 block replay](cycle-23.md) · [Lean file](CheckMeshCoverage.lean)

## The exact part

The checker starts at a supplied label, takes only that label next, and advances by one. The scan returns the label it would need next when the list ends. A complete check requires that return value to equal the specified stop. Lean checks both directions of this specification for any starting label, stop and input list. It also checks that a successful exact cover has length equal to the stop minus the start.

The finite replay takes the 47 block records from Cycle 23. Each record supplies a starting label, a count and two subtotal numerators. Lean checks 64 entries per block and ordered lower and upper subtotals. It expands the records into the complete sequence of 3,008 labels starting at 64 and stopping before 3072. Adding the supplied lower and upper subtotals separately returns the same finite integral interval as Cycle 23.

```math
\left[\frac{151387912534730}{64000000000000},
      \frac{153695805100515}{64000000000000}\right].
```

The small control checks a valid sequence, a gap, an inserted duplicate and a missing final label. The full-size control repeats the first label in place of the second. Lean checks that the length is unchanged and the altered sequence is rejected.

## Replay, axiom lists and rejected variant

Run `lean CheckMeshCoverage.lean` with Lean 4.8.0. The file imports only `Init`. These are the exact axiom lists it prints.

| Declaration in `BSDMeshCoverage` | Axiom list |
| --- | --- |
| `consumeSound` | `[propext]` |
| `consumeComplete` | `[propext]` |
| `exactCoverCount` | `[propext]` |
| `smallControls` | `[]` |
| `suppliedMeshCoversRange` | `[]` |
| `suppliedMeshHasExactCover` | `[propext]` |
| `suppliedMeshHasExactCount` | `[propext]` |
| `repeatFirstLabelPreservesCount` | `[]` |
| `sameCountRelabellingRejected` | `[]` |
| `subtotalReplay` | `[]` |

`propext` is Lean's built-in propositional extensionality axiom. No axioms are added. In a disposable copy, replace the body of `observedLabels` with `64 :: 64 :: (blockLabels blocks).drop 2`. Rerunning the command exits 1 because the full mesh coverage assertion becomes false. The subtotal values stay the same.

The first compilation failed on a reserved identifier and a list API unavailable in Lean 4.8.0. The corrected implementation uses explicit recursion for the block expansion. An attempt to compare the two full list lengths by evaluation then hit the recursion-depth limit. A short structural argument establishes that the relabelling preserves length for any list.

The block subtotals are inputs to Lean. The Python replay computes each cell, and the earlier Lean work checks the arithmetic of one example cell. The real-function enclosures, summing the real integrals, omitted tails and the link to the L-function still rely on the earlier analysis. [Cycle 11 analytic input](cycle-11.md) · [Cycle 22 example cell](cycle-22.md) · [Cycle 23 computed block subtotals](cycle-23.md)
