# Cycle 8 · A Lean check of the regulator's cancellation bound

We asked Lean to check the integer identity used to limit how much can cancel when a point is doubled in the regulator calculation. Lean accepted the identity's coefficients and rejected a version with the wrong constant. This checks one exact input for one curve and leaves the period, regulator, and L-function calculations as numerical enclosures.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem statement](README.md) · [Numerical enclosure](cycle-07.md) · [Lean file](CheckDuplication389.lean)

## The exact ingredient

The two affine polynomials $`F=x^4+4x^2-2x+3`$ and $`G=4x^3+4x^2-8x+1`$ are the numerator and denominator in the x-coordinate duplication formula for 389.a1. Cycle 7 uses this identity to bound the common factor in the projective doubling calculation.

```math
(144-32x-48x^2)F+(-43+40x-4x^2+12x^3)G=389.
```

Lean represents each polynomial by its integer coefficients in increasing degree order. The theorem `certificateCoefficients` checks that multiplying and adding the four coefficient lists produces exactly `[389, 0, 0, 0, 0, 0, 0]`. Lean reported zero axiom dependencies for this theorem. The file also checks that evaluation preserves the list operations, that the identity holds at every integer input, and that any common divisor of the evaluated polynomials divides 389. The last two statements use Lean's standard propositional extensionality axiom through the integer algebra lemmas. The file introduces no axioms.

The argument that applies this identity to a reduced rational projective pair is written out in Cycle 7. The formal file does not check that projective argument, the elliptic-curve duplication formula, the infinite height limit, the analytic error bounds, or floating-point interval propagation. The enclosure continues to rely on those calculations and on the interval model. An independent reviewer replayed the file and confirmed that Lean rejects a second false variant with constant 390.

## Replay and failing control

Run `lean CheckDuplication389.lean` using Lean 4.8.0. On the recorded clean run the command exited 0, and `#print axioms` displayed the dependencies described above. In a disposable copy, changing 389 to 388 in the expected coefficient list made `decide` reject the claim and Lean exit 1.
