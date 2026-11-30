# The 11-adic quadratic coefficient and regulator of 433.a1

We calculated two different quantities at the prime 11 for the elliptic curve 433.a1. After putting them in the same units, the two calculations agreed to three base-11 digits and were consistent with the published result at 11. They leave the exact complex leading coefficient and the general Birch–Swinnerton-Dyer conjecture open.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## 1. The coefficient from modular symbols

**1. Convention.** Take the minimal model $`E:y^2+xy=x^3+1`$ and its real Néron period over all real points. At 11 there are 16 points, so the ordinary unit root $`\alpha`$ solves $`X^2+4X+11=0`$ and is 271 modulo 1331. Choose the topological generator with cyclotomic character 12 and put $`T=12^{s-1}-1`$. This fixes the sign, period, variable and ordinary multiplier in Stein–Wuthrich's convention. The normalized real symbol $`[r]^+`$ integrates from infinity to the cusp, takes the real part and divides by the period. In particular $`[0]^+=L(E,1)/\Omega_E`$ in this orientation. [Curve data and generators](https://www.lmfdb.org/EllipticCurve/Q/433/a/1) · [Stein–Wuthrich, §3, real modular symbols and the measure](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=6) · [§3.1, ordinary multiplier](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=9)

**2. Computation.** For each unit residue $`a\bmod 11^n`$, the two-symbol mass is
```math
\mu_\alpha(a+11^n\mathbb Z_{11})
=\alpha^{-n}[a/11^n]^+-\alpha^{-n-1}[a/11^{n-1}]^+ .
```
Write $`a=\omega(a)12^j`$ modulo $`11^n`$ with $`\omega(a)`$ the Teichmüller part. The quadratic coefficient is the sum of the masses weighted by $`\binom{j}{2}`$. With 11-integral masses, changing the lift of $`j`$ by a multiple of $`11^{n-1}`$ changes the quadratic weight by a multiple of the same power. Level four therefore supplies precision modulo 1331. [Stein–Wuthrich, Proposition 3.5 and Lemma 3.6](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=8)

The two rational cusps at prime level map to the same point of this torsion-free curve by the cuspidal torsion theorem. Twice the real part of a cusp integral then lies in the real period lattice. This curve has one real component and Manin constant one by optimality and squarefree conductor, so $`2[r]^+`$ is integral. We reconstruct these integers before taking any 11-adic residues. The period enclosure is [4.21471019299848436759065578287827552, 4.21471019299848436759065578287827554]. The appendix describes its computation and the check on the reconstruction. [Stein–Wuthrich, §3 and Lemma 3.6](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=8) · [Česnavičius, Theorem 1.2](https://www.imo.universite-paris-saclay.fr/~kestutis.cesnavicius/Manin-semistable.pdf#page=2)

| Modulus | Constant term | Linear term | Quadratic coefficient |
| --- | ---: | ---: | ---: |
| 11 | 0 | 0 | 6 |
| 121 | 0 | 0 | 17 |
| 1331 | 0 | 0 | 985 |

The displayed zeros for the lower coefficients are the output residues. Their exact vanishing also follows by the cited Selmer characteristic-series lower bound and Kato divisibility for the curve's full 11-adic image. The coefficient 985 is a unit, so those inputs together recover cyclotomic order two. [Stein–Wuthrich, Theorem 6.1 and §§7.1, 10](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=20) · [Kato divisibility as stated in Theorem 7.3](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) · [Checked local hypotheses](selmer-group-of-433a1-at-11.md)

## 2. The regulator from rational points

**3. Computation.** Start from the published basis $`P=(0,1),\ Q=(-1,1)`$. The local parameter is $`t=-x/y`$. Write $`w=-1/y=t^3s(t)`$, so $`s=1+ts+t^6s^3`$. With $`\omega=dx/(2y+x)`$ the canonical sigma equation is
```math
\frac{d}{\omega}\left(\frac{d\log\sigma}{\omega}\right)=-(x+c).
```
The normalization is oddness in the *formal logarithm*, with linear coefficient one. Since that logarithm in the parameter $`t`$ starts $`t+t^2/2`$, the recovered series $`\sigma/t`$ has linear coefficient one half. The exact rational recurrence leaves a unique residue $`c=55\pmod{121}`$ after testing integrality through degree 22 of $`\sigma/t`$. Use four doublings and the denominator $`d^2`$ of the resulting point's x-coordinate. The height is $`h(U)=\log_{11}(\sigma(t(16U))/d)/(11\cdot 16^2)`$. Polarization gives diagonal entries $`-2h`$ and off-diagonal entry $`h(P)+h(Q)-h(P+Q)`$. [Mazur–Stein–Tate, (1.1) and (1.5)](https://wstein.org/papers/pheight/pheight.pdf#page=3) · [Algorithm 3.1](https://wstein.org/papers/pheight/pheight.pdf#page=14) · [Algorithms 3.3 and 3.4](https://wstein.org/papers/pheight/pheight.pdf#page=16) · [Basis in the curve record](https://www.lmfdb.org/EllipticCurve/Q/433/a/1)

| Quantity | Residue modulo 1331 |
| --- | --- |
| Heights of P, Q, P+Q | 550, 1286, 396 |
| Mazur–Stein–Tate pairing matrix | [[231, 109], [109, 90]] |
| Mazur–Stein–Tate determinant | 923 |
| Regulator in the generator-12 coordinate | 307 |

The height in Stein–Wuthrich's convention is $`-22h`$. Its pairing is 11 times the pairing just used. Their regulator in the chosen coordinate divides the resulting determinant by $`\log_{11}(12)^2`$. Thus $`R_\gamma=(11/\log_{11}(12))^2R_{\mathrm{MST}}`$ at the same modulus. [Stein–Wuthrich, (4.1)](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=14) · [§4.4](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=18)

## 3. The comparison at 11

**4. Computation and cited result.** The ordinary multiplier $`(1-\alpha^{-1})^2`$ is 918 modulo 1331. Both the Tamagawa product and torsion order are one. The quadratic coefficient agrees with $`918\cdot307=985\pmod{1331}`$, so their quotient is 1 modulo 1331 and has 11-adic valuation zero. This reproduces the predicted unit comparison at the precision tested. The published unconditional 11-primary Tate–Shafarevich result is stronger on the arithmetic side: the group has order one, so the 11-Selmer dimension and 11-primary Selmer corank are both two. In Stein–Wuthrich's algorithm, the unit valuation comparison enters through Kato's divisibility and the cited formula for the Selmer characteristic series. The exact identity of the normalized 11-adic values and the separate complex leading-term formula do not follow from this finite congruence. [Stein–Wuthrich, Theorem 1.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=2) · [Conjecture 5.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=18) · [Algorithm 11.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=27) · [Hypothesis and Kummer-sequence check](selmer-group-of-433a1-at-11.md)

## Appendix. Replaying the two calculations

The real period follows by writing $`x^3+x^2/4+1=(x-e)((x-e)^2+B(x-e)+C)`$ after completing the square, where $`e`$ is the real root, $`B=3e+1/4`$ and $`C=3e^2+e/2`$. The absolute real period is the integral from $`e`$ to infinity of the reciprocal square root of the cubic. Substitutions $`x-e=\sqrt{C}\,v^2`$ and $`v=\tan\theta`$ give $`2K(k)/C^{1/4}`$ with $`k^2=(2-B/\sqrt C)/4`$. The real root is bracketed by 120 rational bisections. The arithmetic and geometric iterates give upper and lower bounds for their common limit. [NIST DLMF, equation (19.8.5)](https://dlmf.nist.gov/19.8.E5)

Cusp paths give 434 Manin table entries with endpoint denominators at most 20. For a reduced cusp $`a/m`$ the two Fourier sums at height $`1/(m\sqrt{433})`$ have the same sign in the reflected formula, because the Fricke eigenvalue is −1. For each sum put $`q=\exp(-2\pi/(m\sqrt{433}))`$. With truncation at $`85m`$, the estimate $`|a_n|\leq 2n`$ bounds its discarded part by $`2q^{85m+1}/(1-q)`$. Every scaled-symbol interval is enclosed within $`10^{-6}`$ of its candidate integer. All 1,736 reversal, triangle, conjugation and Hecke rows then hold exactly, and the distributions at level 121 agree. [Wuthrich, §§3 and 4.2–4.3](https://www.maths.nottingham.ac.uk/plp/pmzcw/download/modsym.pdf#page=9) · [Manin decomposition, §6](https://www.maths.nottingham.ac.uk/plp/pmzcw/download/modsym.pdf#page=14)

For the height, changing the candidate $`c`$ by $`121u`$ multiplies sigma by $`\exp(-121uz^2/2)`$ with $`z`$ the formal logarithm. Through degree 22 the exponent has integral coefficients, divisible by 11 below degree 22. The exponential and its inverse are both integral to that degree, so the residue search does not depend on the chosen lift. At a point reduced to the formal group, $`z`$ has valuation at least one, making the change invisible modulo $`11^4`$. Coefficients through degree three in $`\sigma/t`$ suffice because $`t`$ is divisible by 11 and $`t/d`$ is a unit. The three terms of the logarithm around $`u^{10}=1+(u^{10}-1)`$ suffice modulo $`11^4`$, which leaves three digits after division by 11.

Run the [replay](../computations/compute_433a1_at_11.py) from the repository root with Python and mpmath 1.3.0.

```sh
python -B -m computations.compute_433a1_at_11
python -B -m computations.compute_433a1_at_11 --fault reflection
python -B -m computations.compute_433a1_at_11 --fault sigma
```

The reflection control omits the second Fourier sum. The scaled cusp value at 1/5 falls near 0.5082 and is rejected by the integer lattice check. The sigma control uses 56 instead of 55 and is rejected by the coefficient at degree 13. Both commands exit 1.
