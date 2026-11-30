# The Selmer group of 433.a1 at 11

We asked whether a published result can bound the extra arithmetic classes at the prime 11 for 433.a1. The theorem applies and leaves no such classes, so the 11-Selmer group has dimension two, entirely accounted for by rational points. This settles the arithmetic bound at one prime for this curve, while the exact complex leading-term formula and the general conjecture remain separate questions.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## 1. The theorem and every hypothesis

**1. Cited theorem.** Stein and Wuthrich's Theorem 1.1 applies to non-CM elliptic curves over the rationals of Mordell–Weil rank at least two and conductor at most 30,000, at good ordinary primes $`5\leq p<1000`$ with surjective mod-$`p`$ representation. It gives $`\mathrm{Sha}(E/\mathbb Q)[p]=0`$ for each covered pair. Section 12.4 describes the computation for optimal curves, using the ordinary $`p`$-adic L-series and regulator and the unconditional bound in Algorithm 11.1. The nearby Theorem 12.3 is for the different curve 389.a1. [Theorem 1.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=2) · [§12.4](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=31) · [Algorithm 11.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=27)

**2. Application to the curve.** Use $`E:y^2+xy=x^3+1`$ over $`\mathbb Q`$. Its discriminant is $`-433`$ and $`c_4=1`$. This integral equation is minimal, and its only bad prime is the split multiplicative prime 433 with discriminant valuation and conductor exponent both one. The conductor is therefore 433. Its $`j=-1/433`$ is not an algebraic integer, so the curve has no complex multiplication. Cremona verifies its Mordell–Weil rank two by two-descent. The LMFDB records it as the $`\Gamma_0(433)`$-optimal curve and the only member of its isogeny class. [Curve and local data](https://www.lmfdb.org/EllipticCurve/Q/433/a/1) · [Cremona's rank calculation, Chapter IV, p. 107](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4) · [Silverman, *Advanced Topics*, II.6, integrality of CM j-invariants](https://link.springer.com/book/10.1007/978-1-4612-0851-8)

At 11 the reduction is good since 11 does not divide 433. Direct enumeration gives 15 affine points and the point at infinity, so $`a_{11}=12-16=-4`$. This is nonzero modulo 11, so the reduction is ordinary. Also $`5\leq11<1000`$. [Point-count convention, Gross, (2.1)](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14) · [Stein–Wuthrich, §3, good ordinary reduction](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=6)

**3. Surjectivity at 11.** The curve record gives a maximal 11-adic image. There is also a short check of the residual image. At the good prime 5 the point count is 10, including infinity, so $`a_5=-4`$. Frobenius at 5 has characteristic polynomial $`X^2+4X+5`$ on $`E[11]`$. Its discriminant is $`-4\equiv7\pmod{11}`$, a nonsquare, so the image preserves no line. At the split multiplicative prime 433 the Tate parameter has valuation 1. Since 433 differs from 11 and 11 does not divide 1, inertia contains a nontrivial transvection on $`E[11]`$. Conjugating that element by an element moving its fixed line gives a second transvection with a different fixed line. In a basis of these two lines their powers give all upper and lower elementary unipotent matrices over the prime field, generating $`\mathrm{SL}_2(\mathbb F_{11})`$. The determinant is the mod-11 cyclotomic character by the Weil pairing, and it surjects over $`\mathbb Q`$. Hence the mod-11 image is $`\mathrm{GL}_2(\mathbb F_{11})`$. [LMFDB, Galois representations](https://www.lmfdb.org/EllipticCurve/Q/433/a/1#galois-representations) · [Serre, IV §3.2, Tate-curve inertia and transvections](https://www.math.mcgill.ca/darmon/courses/18-19/gs/serre-mcgill.pdf#page=166) · [Cyclotomic determinant from the Weil pairing](https://www.ms.uky.edu/~sohum/ma561/notes/workspace/books/serre_galois_theory.pdf#page=63)

## 2. What follows and what still needs checking

**4. Deduction from the cited theorem.** Apply Statement 1 at 11 to get $`\mathrm{Sha}(E/\mathbb Q)[11]=0`$. A nonzero element of order a power of 11 would have a multiple of order 11, so this also bounds the entire 11-primary group by order one. The finite and full Kummer exact sequences identify the Selmer groups with the rational-point terms. The Mordell–Weil rank is two and rational torsion is trivial, as recorded by Cremona and the LMFDB. Thus
```math
\mathrm{Sha}(E/\mathbb Q)[11^\infty]=0,\qquad
\mathrm{Sel}_{11}(E/\mathbb Q)\simeq(\mathbb F_{11})^2,\qquad
\mathrm{Sel}_{11^\infty}(E/\mathbb Q)\simeq(\mathbb Q_{11}/\mathbb Z_{11})^2.
```
The finite dimension and full corank are both two. The 11-primary bound cannot be improved. [Kummer exact sequences](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=3) · [Rank and torsion](https://www.lmfdb.org/EllipticCurve/Q/433/a/1)

Every hypothesis of this application at 11 is accounted for. A separate reproduction of the original computation would first need a normalized cyclotomic series and regulator for this curve. Extending the vanishing to all primes requires additional results. For example, already at the bad prime 433 this theorem's good-ordinary condition fails. Even the exact arithmetic result at 11 does not give a valuation for the normalized complex Taylor coefficient. [The rank-two leading-term comparison](what-is-known-in-rank-two.md#3-the-conjectural-identity-and-what-a-real-enclosure-can-tell-us)

## Replay

Run `python -B -m computations.check_selmer_433_at_11` from the repository root. The [script](../computations/check_selmer_433_at_11.py) checks the finite-field inputs, including the nonsquare at 5 and the point count at 11. Add `--supersingular-control` to substitute 89 on the same curve. That prime lies in the same range and has good reduction, but the point count is 90, giving trace zero. The script rejects the ordinary hypothesis. The published computation and the cited Galois facts supply the implications in the argument.
