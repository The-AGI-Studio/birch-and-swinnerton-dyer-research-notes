# Cycle 6 · A Lean check of the finite calculation

We asked Lean to check two points on 389.a1 and what happens when their coordinates are reduced modulo 11. Lean accepted the finite calculation, including the test showing that neither point nor their sum occurs among the doubles. This checks one finite model and leaves the conjecture about the L-function unresolved.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem statement](README.md) · [Original finite calculation](cycle-01.md) · [Lean file](Check389a1.lean)

## What Lean checked

The file defines the integer equation $`y^2+y=x^3+x^2-2x`$ and evaluates it on the coordinate pairs $`P=(0,0)`$, $`Q=(1,0)`$ and $`(-2,-1)`$. It then implements the chord-and-tangent formulas at 11 and enumerates every affine pair, with an extra element for the point at infinity. The curve's discriminant is 389, so 11 is a prime of good reduction. [LMFDB model and discriminant](https://www.lmfdb.org/EllipticCurve/Q/389a1/) · [Original derivation and Python replay](cycle-01.md)

Lean checks that the enumeration gives 16 points and that every double lands back in the enumeration. The distinct outputs of the doubling operation are

```math
O,\quad (3,5),\quad (6,4),\quad (6,6).
```

It also checks that the sum of the reductions is the reduction of $`(-2,-1)`$, and that none of the three reductions is a double. In the elliptic-curve group this is the test for independence in the quotient by doubles. The formal statement checks the finite formulas and their outputs. The relation of this test to the rational rank, explained in Cycle 1, uses additional group and reduction facts outside the Lean file.

## Replay and failing control

Run `lean Check389a1.lean` with Lean 4.8.0. The file uses only Lean's `Init` and the kernel evaluation tactic `decide`. On the recorded run, Lean exited 0 and `#print axioms` reported no axiom dependencies for either statement.

The duplicate-point check returns false because the sum of a point with itself lies in the doubling image. In a disposable copy, asking Lean to accept `true` for that same pair in `finiteWitnessAt11` made `decide` reject it and the run exit 1. This is a **machine-checked finite computation on one curve**. An independent reviewer replayed the file and confirmed that the finite statement rejects a false point count of 17.
