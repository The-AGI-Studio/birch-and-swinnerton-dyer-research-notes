# Cycle 9 · Why the central zero has order two

We checked why the L-function of 389.a1 has a double zero at its centre. Published theorems combine with the [Cycle 1 calculation](cycle-01.md) that this curve has at least two independent rational points to rule out orders zero and one, and a numerical enclosure puts the second derivative strictly above zero. This accounts for the rank comparison on one curve and leaves the exact leading-term formula and the general conjecture unresolved.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 1](cycle-01.md) · [Cycle 3](cycle-03.md) · [Replay script](audit_analytic_rank.py)

## The argument and its dependencies

We use the complete Hasse–Weil L-function in arithmetic normalization, with centre $`s=1`$. Analytic rank is the order of vanishing there.

| Step | Evidence on 389.a1 | What can be checked |
| --- | --- | --- |
| 1. Identify the function. | The rational Weierstrass model $`y^2+y=x^3+x^2-2x`$ has discriminant 389 and is nonsingular over the rationals. It is minimal at every prime since all its discriminant valuations are below 12. Its only bad prime is 389, with multiplicative reduction and conductor exponent one. Breuil–Conrad–Diamond–Taylor's modularity theorem applies to every rational elliptic curve, so the curve's L-function is that of its weight-two newform of conductor 389 and trivial character. The coefficients are rational, as they come from the curve's local factors. [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [LMFDB curve record and q-expansion](https://www.lmfdb.org/EllipticCurve/Q/389a1/) | The model, discriminant and node are exact arithmetic. Modularity and the interpretation of reduction and conductor are cited. |
| 2. Establish a rational rank lower bound. | At the good primes 5 and 11 the reduction groups have orders 9 and 16. Prime-to-residue-characteristic torsion injects, so these orders imply trivial rational torsion. Modulo 11 the points $`P=(0,0)`$, $`Q=(1,0)`$ and $`P+Q`$ all survive in the quotient by doubling. A relation could be divided by its common power of two, then reduced in this quotient, giving one of the three excluded combinations. Thus the algebraic rank is at least two. [Cycle 1, reduction argument](cycle-01.md) · [Cycle 6, finite Lean check](cycle-06.md) | Cycle 6 machine-checks the key finite calculation at 11. The reduction and rational group argument remains outside that file. |
| 3. Exclude analytic orders zero and one. | The forward Gross–Zagier–Kolyvagin implication says that a modular rational elliptic curve of analytic rank zero or one has the same algebraic rank. The curve is modular by Step 1 and the hypothetical orders zero and one are exactly the theorem's allowed inputs. Either would contradict Step 2. Consequently $`L(E,1)=L'(E,1)=0`$. This application needs no p-adic or rank-one converse hypothesis. [Wiles's official description, page 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) · [Skinner's statement of the forward implication, page 1](https://arxiv.org/pdf/1405.7294#page=1) · [Kolyvagin's rank-zero paper](https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=im&paperid=1191&option_lang=eng) | The exclusion is a cited mathematical argument. The tiny central-value interval printed by the script is a consistency check and includes zero. |
| 4. Check the sign used in the calculation. | The script finds the singularity $`(299,194)`$ modulo 389 and its distinct tangent slopes 148 and 241. The affine tangent cone is $`v^2=(3\cdot299+1)u^2`$ over that field. This verifies a split node, so the local sign at 389 is minus one. Good primes contribute plus one and the real place contributes minus one. The completed function therefore has sign plus one, making it even around 1. This supplies an independent reason for $`L'(E,1)=0`$ once the exact central zero is known. [Cowland Kellock and Dokchitser, Theorem 2.3](https://arxiv.org/pdf/2303.07883#page=5) · [LMFDB L-function record](https://www.lmfdb.org/L/2/389/1.1/c1/0/29) | The singularity and slopes are exact Python computations. The local sign formula, functional equation and descent from the completed derivative are mathematical inputs. |
| 5. Exclude order three or higher. | The positive interval in the next section excludes zero for $`L''(E,1)`$. The Taylor coefficient of degree two is half this derivative and is nonzero. Together with Step 3 this gives exactly two as the first nonzero index. | The enclosure is numerical. The final implication for a sequence of coefficients and the ordering of the printed decimal endpoints are small exact checks suitable for Lean. |

Step 3 only requires a lower bound on algebraic rank. The LMFDB records its exact value as two. Neither the Selmer computation nor the rank-two leading-term prediction is an input to the analytic-rank argument. [LMFDB 389.a1 data](https://www.lmfdb.org/EllipticCurve/Q/data/389.a1)

## Numerical input and error bound

Write $`\lambda=2\pi/\sqrt{389}`$ and $`\Lambda(s)=\lambda^{-s}\Gamma(s)L(E,s)`$. The completion factor is holomorphic and nonzero near 1. The positive sign makes $`\Lambda'(1)=0`$, and Step 3 supplies the exact vanishing of both lower derivatives of the original function. With those inputs, differentiating the completion twice gives $`L''(E,1)=\lambda\Lambda''(1)`$. [Dokchitser's Mellin-transform method](https://arxiv.org/abs/math/0207280) · [Cycle 3, full expression and error budget](cycle-03.md)

We reran the Cycle 3 integration with its central-value correction in place and then with the exact central zero. The latter interval was contained in the former. Both are contained in the following outward-rounded enclosure. Its midpoint 1.51863300057 has absolute error at most 0.0000000226 under the Cycle 3 arithmetic model, which bounds the Fourier tails, quadrature error and interval operations.

```math
1.51863297799\leq L''(E,1)\leq1.51863302315.
```

## Replay, failed control and limits

Run `python audit_analytic_rank.py` in this directory with Python and mpmath 1.3.0. The reused quadrature and tail bounds come from Cycle 3. The script checks two split nodes by exact arithmetic, checks that the rank-zero curve 11a1 has $`L(1)`$ near 0.25384186085591 against an independent reference, and checks that both target derivative runs fit inside the displayed interval. The rank-zero control shows why an even functional equation alone supplies no central zero. [Control curve record](https://www.lmfdb.org/EllipticCurve/Q/11a1/) · [Control L-function record](https://www.lmfdb.org/L/2/11/1.1/c1/0/0)

Run `python audit_analytic_rank.py --no-target-coefficients` to drop the target's Fourier coefficients while retaining the bounds on the omitted terms. The resulting derivative interval is approximately [−437.039, 437.039], so the positivity check rejects it and exits 1. The rank-zero control still passes in the same run.

This audit uses cited theorems and a bounded numerical evaluation for one curve. It leaves the numerical integration and the cited analytic and elliptic-curve theorems outside Lean. It does not establish exact equality for the classical quotient or say whether the conjecture holds for other curves. [Cycle 7, classical quotient](cycle-07.md)
