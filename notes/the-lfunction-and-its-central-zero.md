# The L-function of an elliptic curve and its central zero

We checked what a first-time reader of the 389.a1 example needs to know about the function and its zero. A point count gives one factor of the function, and a small polynomial model shows how to read the order of a zero from its derivatives. The pilot uses the full function and exact vanishings, and the conjecture asks whether that order equals the rational-point rank for every elliptic curve.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## From point counts to a function

Reduce the curve's equation modulo each prime of good reduction. Include the point at infinity, and write $`a_p=p+1-\#E(\mathbb F_p)`$. The L-function is the product of local factors, one for each prime. At a good prime the factor is
```math
\frac{1}{1-a_p p^{-s}+p^{1-2s}}.
```
There are reduction-specific factors at bad primes. The product converges absolutely for $`\mathrm{Re}(s)>3/2`$. Modularity identifies it with a weight-two cusp form's L-function and supplies the analytic continuation that makes evaluation at $`s=1`$ meaningful. Its completed functional equation reflects $`s`$ to $`2-s`$, so the centre is 1. [Gross, Lecture 2, equations (2.1)–(2.3)](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14) · [Modularity, Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [Cremona, equations (2.8.5)–(2.8.6)](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23)

## A pencil-and-paper check

For $`389.a1:\ y^2+y=x^3+x^2-2x`$, both sides vanish for every residue of their respective variables modulo 2. There are four affine points and one at infinity. Thus $`a_2=3-5=-2`$, giving the factor $`(1+2X+2X^2)^{-1}`$ with $`X=2^{-s}`$.

The **order of vanishing** is the first index with a nonzero coefficient in the Taylor expansion in $`t=s-1`$. In the model $`F(1+t)=3t^2+t^3`$, the value and first derivative vanish, and $`F''(1)=6`$. The first nonzero coefficient is $`6/2!=3`$, so the order is two. Add 1 to the model and the second derivative stays 6, but the order becomes zero. This is why the pilot checks the two lower coefficients as well as the sign of the second derivative. [Taylor's formula](https://dlmf.nist.gov/1.10#E1) · [Continue to the worked note on 389.a1](../double-zero-of-389a1.md)

Run `python -B -m computations.check_lfunction_primer` to replay the [point count and Taylor example](../computations/check_lfunction_primer.py). Add `--nonzero-constant` to see the proposed double zero rejected.
