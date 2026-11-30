# Cycle 31 · What the installed Lean can check about the logarithm

We tested whether the existing proof assistant can describe the error left by the logarithm approximation used in the derivative calculation. The installed toolchain could check integer and fraction expressions, and the rational replay caught an allowance that was too small. This identifies an exact part that can be checked now and leaves the real logarithm and integral argument to the cited analysis.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Research summary](research-summary.md) · [One-cell logarithm bounds](cycle-22.md) · [Gap map](cycle-30.md) · [Rational replay and toolchain probe](check_log_remainder.py)

## The bound used at a grid node

The grid calculation reduces the positive logarithm argument to a number between 1 and 2 and puts $`z=(u-1)/(u+1)`$. Thus $`0\le z\le 1/3`$. Let $`S(z)`$ be the ten terms with exponents 1 through 19, and let $`R(z)`$ be the remaining error. The real logarithm derivative and the finite geometric identity give the integral below. Both antiderivative expressions start at zero, and the integrand is continuous on the interval because its denominator stays positive. [NIST DLMF 4.6.4, logarithm series](https://dlmf.nist.gov/4.6.E4) · [NIST DLMF 4.7.1, logarithm derivative](https://dlmf.nist.gov/4.7.E1)

```math
\begin{aligned}
S(z)&=2\sum_{j=0}^{9}\frac{z^{2j+1}}{2j+1},\\
R(z)&=\log\frac{1+z}{1-z}-S(z)
   =\int_{0}^{z}\frac{2t^{20}}{1-t^2}\,dt .
\end{aligned}
```

For $`0\le t\le z`$, the reciprocals lie between 1 and $`1/(1-z^2)`$. Integrating the corresponding bounds gives the two estimates below.

```math
\frac{2z^{21}}{21}\le R(z)\le \frac{2z^{21}}{21(1-z^2)}.
```

A first step suitable for exact arithmetic is the positivity and order comparison of the denominators in that reciprocal inequality. At rational positions $`t=a/b`$ and $`z=n/d`$, the two squared differences are positive and satisfy the inequality below.

```math
(d^2-n^2)b^2\le (b^2-a^2)d^2.
```

## What ran and what is missing

Run `python -B check_log_remainder.py` to replay the exact fractions at 0, 1/129, 1/65 and 1/3. The allowance agrees with the one used in Cycle 11, and the first two omitted series terms fit below it at all four sample points. The ten ordered pairs of sample points also pass the denominator comparison. The allowance at 1/65 is about $`8.086\times 10^{-40}`$. The `--wrong-tail` control replaces 21 in the upper denominator by 23 and is rejected at 1/129, with exit status 1, because the proposed allowance is smaller than a finite sum of omitted terms.

To reproduce the capability check, run `python -B check_log_remainder.py --lean lean` with the tested Lean 4.8.0 executable on the path. The core control recognized `Lean.Rat` and `Int`. With the same toolchain, `Real`, `Real.log` and `intervalIntegral` were unknown after `import Lean`. Importing the version-matched Mathlib logarithm module reported `unknown package 'Mathlib'`. The real type and logarithm, interval integral, and the calculus lemmas linking them are unavailable on this installation's active import path. The real inequality above remains an analytic derivation from the cited sources. [Mathlib v4.8.0 real logarithm](https://github.com/leanprover-community/mathlib4/blob/v4.8.0/Mathlib/Analysis/SpecialFunctions/Log/Basic.lean) · [Mathlib v4.8.0 interval integral](https://github.com/leanprover-community/mathlib4/blob/v4.8.0/Mathlib/MeasureTheory/Integral/IntervalIntegral.lean)
