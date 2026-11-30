# Cycle 4 · The second cyclotomic coefficient at 11

We tested a second-order coefficient for the elliptic curve 389.a1 using arithmetic at the prime 11. The calculation gives 1252 modulo 1331, matching the product of the local Euler multiplier and the published regulator after conversion to the stated cyclotomic coordinate. This checks the 11-adic calculation for one curve and leaves its connection to the complex derivative unresolved.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem statement](README.md) · [Selmer result](cycle-02.md) · [Complex derivative](cycle-03.md) · [Replay](compute_cyclotomic_11.py)

Use Stein–Wuthrich's ordinary measure at §3. Fix the cyclotomic character of the topological generator at $`\kappa(\gamma)=12`$ and expand in $`T=12^{s-1}-1`$. The real modular symbol uses the total minimal Néron period over both real components. LMFDB displays it as 4.980425. The tight interval used by this script is independently reproduced by the interval calculation in [Cycle 7](cycle-07.md). The unit root $`\alpha`$ of $`X^2+4X+11`$ is 7 modulo 11 and 271 modulo 1331. [Stein and Wuthrich, §§3 and 5](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf) · [LMFDB curve record](https://www.lmfdb.org/EllipticCurve/Q/389a1/)

```math
\mu_\alpha(a+11^n\mathbb{Z}_{11})
=\alpha^{-n}[a/11^n]^+-\alpha^{-n-1}[a/11^{n-1}]^+,\qquad
e_{11}=(1-\alpha^{-1})^2.
```

For each unit residue $`a`$, take the exponent $`j`$ in $`a=\omega(a)12^j`$ modulo $`11^n`$, where $`\omega`$ is the Teichmüller character. Sum the masses weighted by $`\binom{j}{2}`$. Every mass is 11-integral. For degree two a change of exponent lift by a multiple of $`11^{n-1}`$ preserves that binomial coefficient modulo $`11^{n-1}`$. This yields the stated precision for the infinite series, as in Proposition 3.5. [Stein and Wuthrich, §3](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)

## Computation and control

There are two rational cusps at this prime level. Their difference is torsion in the Jacobian, and the curve has trivial rational torsion, so the parametrization sends them to the same point. With Manin constant one, twice the real part of a cusp integral lies in the real period lattice, whose least positive period is half the total period. Thus $`4[r]^+`$ is integral. The replay recovers these integers by enclosing each reflected Fourier sum, including the geometric bound on discarded coefficients. It uses the period enclosure reproduced in Cycle 7 and mpmath interval arithmetic. It builds 390 Manin-symbol entries with endpoint denominators at most 19, then reconstructs symbols by continued fractions. Reversal, triangle, direct-cusp and Hecke distribution checks test the reconstruction. [Stein and Wuthrich, Lemma 3.6](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf) · [Wuthrich, numerical modular symbols, §§4 and 6](https://www.maths.nottingham.ac.uk/plp/pmzcw/download/modsym.pdf)

| Modulus | Constant | Linear coefficient | Second coefficient |
| --- | ---: | ---: | ---: |
| 11 | 0 | 0 | 9 |
| 121 | 0 | 0 | 42 |
| 1331 | 0 | 0 | 1252 |

Run `python compute_cyclotomic_11.py` with Python and mpmath 1.3.0. Adding `--omit-reflection` deliberately drops the reflected Fourier term and exits 1 at the lattice check for 1/7.

## Comparison with the published regulator

Mazur–Stein–Tate's regulator is the determinant of the pairing $`h(P)+h(Q)-h(P+Q)`$ with $`h=(1/11)\log_{11}(\sigma/d)`$. The polarization of Stein–Wuthrich's height $`2\log_{11}(d/\sigma)`$ gives 11 times that pairing. Dividing each entry by $`\log_{11}(12)`$ changes to the generator coordinate. At rank two the scale is squared. [Mazur, Stein and Tate, §§1 and 4.3](https://wstein.org/papers/pheight/pheight.pdf) · [Stein and Wuthrich, §§4–6](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)

```math
R_\gamma=\left(\frac{11}{\log_{11}(12)}\right)^2 R_{\mathrm{MST}},\qquad
R_{\mathrm{MST}}\equiv4+7\cdot11+6\cdot11^2\pmod{1331}.
```

Modulo 1331 the Euler multiplier is 918 and the normalized regulator is 851. Their product is 1252, so the ratio of the computed coefficient to that product is 1 modulo 1331. The finite Tamagawa product and the rational torsion order are both one. The ratio's valuation zero is consistent with the known trivial 11-primary Tate–Shafarevich group. The residue gives a finite-precision check of the conjectural 11-adic identity in these units. The complex quotient of Cycle 2 remains unresolved. Cycle 5 will recompute the regulator used in this comparison. [Stein and Wuthrich, Conjecture 5.1, Theorems 6.1 and 12.3](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)
