# What is known for elliptic curves of rank two

This note asks which parts of the Birch and Swinnerton-Dyer conjecture the two worked examples actually reach. For 389.a1 and 433.a1, the published rank calculations and the bounded derivatives agree on two, and a separate published calculation rules out 11-primary Tate–Shafarevich classes for 389.a1. The examples check the agreement for those curves, while the general rank equality, finiteness assertion and exact leading-term formula still require further arguments.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## 1. Two ranks with different definitions

Let $`E/\mathbb Q`$ be an elliptic curve with the ordinary Hasse–Weil L-function, including all finite Euler factors. Its **Mordell–Weil rank** is $`r=\mathrm{rank}E(\mathbb Q)`$, the rank of the group of rational points modulo torsion. Its **analytic rank** is $`r_{\rm an}=\mathrm{ord}_{s=1}L(E,s)`$. Modularity gives the cusp form and the analytic continuation used to define that order. In this normalization the factor completing the L-function is holomorphic and nonzero at 1. A positive sign in the completed functional equation forces even analytic order, with order zero allowed. It gives no upper bound. [Wiles, Clay description, pp. 1–2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=1) · [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [Cremona, equations (2.8.5)–(2.8.6) and the parity deduction](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23)

**1. Cited theorem (where the low-rank argument stops).** The implication of Gross–Zagier and Kolyvagin stated by Wiles gives $`r=r_{\rm an}`$ when $`r_{\rm an}`$ is 0 or 1. Its contrapositive gives $`r_{\rm an}\geq2`$ once two independent rational points are established. It does not give $`r_{\rm an}\leq2`$ from $`r=2`$, or $`r=2`$ from $`r_{\rm an}=2`$. The worked note explains why the omitted factors in Wiles's formulation preserve the order for 389.a1. [Wiles, theorem on page 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) · [The Euler factors and the two-point argument for 389.a1](../double-zero-of-389a1.md#2-the-two-ways-to-obtain-the-lower-zeros)

**2. Published examples and computations.** Cremona's tables record analytic order two for 389A and 433A by computing the first nonzero derivative. In both cases he separately verified the Mordell–Weil rank using his two-descent program. The LMFDB records both ranks as two for 389.a1 and 433.a1. The derivative computations here recover the same orders using exact central-symbol relations and the functional equation to obtain the two lower zeros, then rational bounds for the positive second derivative. The displayed intervals use the ordinary derivative at 1, without division by the factorial, real period or regulator. [Cremona, Chapter IV, p. 107 (PDF page 4)](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4) · [LMFDB, 389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) · [LMFDB, 433.a1](https://www.lmfdb.org/EllipticCurve/Q/433/a/1)

| Curve | Ordinary second derivative at 1 | How to reproduce the bounds |
| --- | --- | --- |
| 389.a1 | [1.504711705263, 1.532493386416] | [The double-zero note](../double-zero-of-389a1.md#3-the-quadratic-term) |
| 433.a1 | [1.875281302837, 1.912699547550] | [The rational enclosure](second-derivative-of-433a1.md) and [the Lean arithmetic](rounding-certificate-for-433a1.md) |

For either curve, positivity rules out analytic order greater than two once the two lower coefficients vanish. The curve-specific upper bound on the rational-point rank comes from a different calculation.

## 2. What a prime-specific result supplies

**3. Cited theorem (389.a1 at 11).** Stein and Wuthrich's Theorem 12.3 gives $`\mathrm{Sha}(E/\mathbb Q)[p]=0`$ for 389.a1 at 2 and the specified good ordinary primes below 48,859, except 16,231. Here # What is known for elliptic curves of rank two

This note asks which parts of the Birch and Swinnerton-Dyer conjecture the two worked examples actually reach. For 389.a1 and 433.a1, the published rank calculations and the bounded derivatives agree on two, and a separate published calculation rules out 11-primary Tate–Shafarevich classes for 389.a1. The examples check the agreement for those curves, while the general rank equality, finiteness assertion and exact leading-term formula still require further arguments.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## 1. Two ranks with different definitions

Let $`E/\mathbb Q`$ be an elliptic curve with the ordinary Hasse–Weil L-function, including all finite Euler factors. Its **Mordell–Weil rank** is $`r=\mathrm{rank}E(\mathbb Q)`$, the rank of the group of rational points modulo torsion. Its **analytic rank** is $`r_{\rm an}=\mathrm{ord}_{s=1}L(E,s)`$. Modularity gives the cusp form and the analytic continuation used to define that order. In this normalization the factor completing the L-function is holomorphic and nonzero at 1. A positive sign in the completed functional equation forces even analytic order, with order zero allowed. It gives no upper bound. [Wiles, Clay description, pp. 1–2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=1) · [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [Cremona, equations (2.8.5)–(2.8.6) and the parity deduction](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23)

**1. Cited theorem (where the low-rank argument stops).** The implication of Gross–Zagier and Kolyvagin stated by Wiles gives $`r=r_{\rm an}`$ when $`r_{\rm an}`$ is 0 or 1. Its contrapositive gives $`r_{\rm an}\geq2`$ once two independent rational points are established. It does not give $`r_{\rm an}\leq2`$ from $`r=2`$, or $`r=2`$ from $`r_{\rm an}=2`$. The worked note explains why the omitted factors in Wiles's formulation preserve the order for 389.a1. [Wiles, theorem on page 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) · [The Euler factors and the two-point argument for 389.a1](../double-zero-of-389a1.md#2-the-two-ways-to-obtain-the-lower-zeros)

**2. Published examples and computations.** Cremona's tables record analytic order two for 389A and 433A by computing the first nonzero derivative. In both cases he separately verified the Mordell–Weil rank using his two-descent program. The LMFDB records both ranks as two for 389.a1 and 433.a1. The derivative computations here recover the same orders using exact central-symbol relations and the functional equation to obtain the two lower zeros, then rational bounds for the positive second derivative. The displayed intervals use the ordinary derivative at 1, without division by the factorial, real period or regulator. [Cremona, Chapter IV, p. 107 (PDF page 4)](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4) · [LMFDB, 389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) · [LMFDB, 433.a1](https://www.lmfdb.org/EllipticCurve/Q/433/a/1)

| Curve | Ordinary second derivative at 1 | How to reproduce the bounds |
| --- | --- | --- |
| 389.a1 | [1.504711705263, 1.532493386416] | [The double-zero note](../double-zero-of-389a1.md#3-the-quadratic-term) |
| 433.a1 | [1.875281302837, 1.912699547550] | [The rational enclosure](second-derivative-of-433a1.md) and [the Lean arithmetic](rounding-certificate-for-433a1.md) |

For either curve, positivity rules out analytic order greater than two once the two lower coefficients vanish. The curve-specific upper bound on the rational-point rank comes from a different calculation.

## 2. What a prime-specific result supplies

**3. Cited theorem (389.a1 at 11).** Stein and Wuthrich's Theorem 12.3 gives $`\mathrm{Sha}(E/\mathbb Q)[p]=0`$ for 389.a1 at 2 and the specified good ordinary primes below 48,859, except 16,231. \mathrm{Sha}`$ denotes the Tate–Shafarevich group. The theorem covers 11. The prime 11 does not divide the conductor, and the good-prime trace is $`a_{11}=11+1-16=-4`$, a unit modulo 11. Any nonzero element of the 11-primary group would have a nonzero multiple of order 11, so $`\mathrm{Sha}(E/\mathbb Q)[11^\infty]=0`$. Their Kummer exact sequence consequently identifies the finite 11-Selmer group with $`E(\mathbb Q)/11E(\mathbb Q)`$, of dimension two over $`\mathbb F_{11}`$ for this curve of rank two and trivial rational torsion. This is a statement about one prime in the arithmetic group. [Stein–Wuthrich, Theorem 12.3](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=32) · [Kummer exact sequences](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=3) · [Point counts and the hypotheses at 11](../cycle-02.md)

Burungale, Castella and Skinner's cyclotomic main conjecture identifies characteristic ideals under the hypotheses in their Theorem 1.1.2. Their Corollary 1.3.1, which adds the anticyclotomic input in rank one, gives a **complex** leading-term comparison at good ordinary primes $`p>3`$ with the stated hypotheses and analytic rank 0 or 1. Neither the corollary nor the 11-primary vanishing supplies the complex leading-term comparison in rank two. [Burungale–Castella–Skinner, Theorem 1.1.2](https://web.math.ucsb.edu/~castella/BCS-print.pdf#page=2) · [Corollary 1.3.1 and its argument](https://web.math.ucsb.edu/~castella/BCS-print.pdf#page=4)

**4. Preprint (claimed scope).** OpenAI's 7 October 2026 manuscript concerns curves whose full $`p`$-power Selmer group has corank at most one at some prime. For a curve of Mordell–Weil rank two, the Kummer injection of $`E(\mathbb Q)\otimes (\mathbb Q_p/\mathbb Z_p)`$ gives corank at least two for every prime. Neither example meets the manuscript's hypothesis. This restriction follows from the exact sequence regardless of the status of the preprint. [Manuscript abstract and date](https://aixiv.online/abs/2610.00532) · [Kummer sequence](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=3)

## 3. The conjectural identity and what a real enclosure can tell us

**5. Conjecture (classical leading term).** In rank two, with $`\Omega_E=\int_{E(\mathbb R)}|\omega_E|`$ for a Néron differential, $`R_E`$ the Néron–Tate regulator on a basis of the free quotient of $`E(\mathbb Q)`$, and $`c_p`$ the local Tamagawa number at each finite prime, the formula asserts
```math
\frac{L''(E,1)}{2!\,\Omega_E R_E}
=\frac{\#\mathrm{Sha}(E/\mathbb Q)}{\#E(\mathbb Q)_{\rm tors}^{\,2}}\prod_{p\ {\rm finite}} c_p.
```
Here the order on the right must be finite. This is an exact equality. The separate rank conjecture identifies the orders on the analytic and rational-point sides. [Jetchev–Skinner–Wan, Conjecture 1.1.1 and equation (1.1.a)](https://arxiv.org/pdf/1512.06894#page=1) · [Clay Mathematics Institute, current problem status](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)

**6. Computation (389.a1, real interval model).** Trivial rational torsion and Tamagawa product one make the left side the candidate order of $`\mathrm{Sha}`$ for 389.a1. The [earlier real-period and regulator estimate](../cycle-07.md) put the quotient in [0.99998051651, 1.00005239627] under its stated numerical model. If integrality were supplied separately, 1 would be the only possibility. The same interval contains $`109999/110000`$ and its reciprocal, of 11-adic valuations $`-1`$ and $`+1`$ respectively. Thus even assuming rationality, this interval alone cannot imply the quotient is an 11-adic unit. The examples are rational numbers in the interval, with no claim that either is a value attained by a curve. [LMFDB, 389.a1, torsion and Tamagawa product](https://www.lmfdb.org/EllipticCurve/Q/389/a/1)

From the repository root run `python -B -m computations.check_rank_two_quotient_scope`. It checks the integer count and both rational witnesses using exact fractions. Add `--assume-unit` to test the false assertion that every rational in the interval has valuation zero. The [script](../computations/check_rank_two_quotient_scope.py) rejects that assertion. Its inputs are the two published decimal endpoints, and it makes no analytic estimate of the quotient.

**7. Open in this account.** The two examples leave the exact leading-term comparison unresolved. A proof for a particular curve would need arithmetic information beyond the approximate quotient, such as all-prime control of $`\mathrm{Sha}`$ and a justified exact comparison with the normalized complex leading coefficient. A general result equating the ranks when either is two requires an argument that applies to the class of curves, beyond separate computations on 389.a1 and 433.a1.
