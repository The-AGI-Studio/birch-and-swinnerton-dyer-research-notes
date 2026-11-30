# Cycle 37 · A second route to the first-derivative zero

We checked the sign in the symmetry of the L-function for 389.a1 and ran the same test on a curve with the opposite sign. The calculation returned plus one for 389.a1 and minus one for 37.a1, and the positive sign combines with the earlier central zero to give a zero first derivative for 389.a1. This gives a second route to this step for one curve, using the published functional equation and the earlier exact modular-symbol calculation.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Research summary](research-summary.md) · [Cycle 34, low-rank route](cycle-34.md) · [Cycle 35, central modular symbol](cycle-35.md) · [Sign replay](check_functional_equation_sign.py)

## Calculate the sign from the equations

Use the integral models $`y^2+y=x^3+ax^2+bx+c`$ with triples $`(1,-2,0)`$ and $`(0,-1,0)`$. The usual Weierstrass invariant formulas give discriminants 389 and 37. The script verifies both are prime. The models are minimal because their discriminant valuations are below 12. Every other finite prime has good reduction, and at the bad prime the nonzero residue of the invariant $`c_4`$ gives multiplicative reduction. [Silverman, Chapter VII §1, minimal models](https://ebooks.karbust.me/Mathematics/Joseph%20H.%20Silverman%20-%20The%20Arithmetic%20of%20Elliptic%20Curves%20%281986%29%20%5B978-1-4757-1920-8%5D.pdf#page=184) · [Silverman, Proposition VII.5.1, reduction type](https://ebooks.karbust.me/Mathematics/Joseph%20H.%20Silverman%20-%20The%20Arithmetic%20of%20Elliptic%20Curves%20%281986%29%20%5B978-1-4757-1920-8%5D.pdf#page=192)

At the bad prime p, the partial derivative in y fixes the only possible singular ordinate to $`(p-1)/2`$ modulo p. The script checks the curve equation and the partial derivative in x to find its singular abscissa $`x_0`$. The point at infinity is smooth because the partial derivative in the homogenizing coordinate is nonzero there. Translating the unique node to the origin gives $`v^2-(3x_0+a)u^2`$ as the degree-two part. Its coefficient $`3x_0+a`$ is nonzero at both primes, so the tangents are distinct over an algebraic closure. They are both defined over the prime field exactly when that coefficient is a square there. [Cowland Kellock and Dokchitser, tangent criterion, PDF page 6](https://arxiv.org/pdf/2303.07883#page=6)

| Curve | Bad prime | c₄ | Node | Tangent coefficient mod p | Slopes mod p | Local sign | Global sign |
| --- | ---: | ---: | --- | ---: | --- | ---: | ---: |
| 389.a1 | 389 | 112 | (299, 194) | 120 | 148, 241 | −1 | +1 |
| 37.a1 | 37 | 48 | (5, 18) | 15 | none | +1 | −1 |

The local root-number formula gives −1 for the split node and +1 for the nonsplit node. The real place contributes −1 and all good finite places contribute +1, giving opposite global signs. The values in the table are computed from the curve equations and the published rules. The published curve records agree with the two local types and signs. [Cowland Kellock and Dokchitser, Definition 2.1 and Theorem 2.3](https://arxiv.org/pdf/2303.07883#page=4) · [Local cases on PDF page 5](https://arxiv.org/pdf/2303.07883#page=5) · [LMFDB 389.a1 local data](https://www.lmfdb.org/EllipticCurve/Q/389/a/1#local-data) · [LMFDB 37.a1 local data](https://www.lmfdb.org/EllipticCurve/Q/37/a/1#local-data)

## Transfer the zero from the completed function

Modularity identifies the Hasse–Weil L-function with that of a weight-two cusp form. In arithmetic normalization, for 389.a1 the completed function is $`\Lambda(s)=C(s)L(E,s)`$ with $`C(s)=(\sqrt{389}/(2\pi))^s\Gamma(s)`$. Its positive sign gives $`\Lambda(s)=\Lambda(2-s)`$. Differentiating at the centre gives $`\Lambda'(1)=-\Lambda'(1)=0`$. To recover the ordinary derivative, use the exact $`L(E,1)=0`$ from Cycle 35, in the same arithmetic normalization. Since $`C(1)=\sqrt{389}/(2\pi)>0`$, the product rule gives

```math
0=\Lambda'(1)=C'(1)L(E,1)+C(1)L'(E,1)=C(1)L'(E,1).
```

Thus the ordinary first derivative vanishes for this curve under the cited analytic facts. This route uses the modular-symbol result and the sign, without the low-rank implication from Cycle 34. The second derivative and its numerical enclosure are separate inputs. [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [Cremona, equations (2.8.5)–(2.8.6)](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23) · [LMFDB arithmetic functional equation](https://www.lmfdb.org/L/2/389/1.1/c1/0/29) · [Cycle 25 derivative enclosure](cycle-25.md)

## Replay and controls

Run `python -B check_functional_equation_sign.py`. Add `--wrong-control-sign` to declare the nonsplit node at 37 split. The program rejects the resulting false global sign and exits 1. It also checks a finite coefficient counterexample to dropping the central zero: take completion factor $`1+t`$ and ordinary series $`1-t`$ through degree one. Their product has linear coefficient zero, while the ordinary linear coefficient is −1 and its constant coefficient is 1. This is a check of the product-rule model, with the real functional equation and differentiability supplied by the cited sources.
