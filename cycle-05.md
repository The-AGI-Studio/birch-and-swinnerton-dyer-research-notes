# Cycle 5 · Recomputing the 11-adic regulator

We recalculated a measure of how two rational points on 389.a1 pair with each other in 11-adic arithmetic. Computing it directly from the points reproduced the first three base-11 digits in the published table and gave the same value used in Cycle 4. This checks one input to the formula for this curve and leaves the link to the complex L-function open.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem statement](README.md) · [Cycle 4](cycle-04.md) · [Replay](compute_regulator_11.py)

## A separate calculation

Cycle 4 used the regulator table of Mazur, Stein and Tate (MST), §4.3. This replay follows their alternate **integrality** method in Algorithm 3.3 and obtains the determinant from rational point coordinates and formal series. The table digits enter only after the determinant has been computed. The Mordell–Weil basis is $`P=(0,0), Q=(1,0)`$ on the minimal model of 389.a1. [MST, §§3.3–3.4 and 4.3](https://wstein.org/papers/pheight/pheight.pdf) · [LMFDB basis and model](https://www.lmfdb.org/EllipticCurve/Q/389a1/)

The replay expands the invariant differential and solves the sigma differential equation by coefficient recurrence over the rationals. Here $`t=-x/y`$, $`\omega=dx/(2y+1)`$ and $`c=(4-E_2(E,\omega))/12`$. In this model $`\sigma(t)=t+O(t^3)`$ fixes the initial conditions.

```math
\frac{d}{\omega}\left(\frac{d\log\sigma}{\omega}\right)=-(x+c).
```

The ordinary Eisenstein value is 11-integral, so the search ranges over integral residues for its parameter. Exactly one of the 121 candidate residues for $`c`$ gives integral coefficients of $`\sigma/t`$ through degree 22. It is 54. To see why a representative modulo 121 suffices, put $`z=\int\omega`$ with zero constant term. Shifting $`c`$ by $`121u`$ multiplies the sigma series by $`\exp(-121u z^2/2)`$. Through degree 22, integrating the integral differential gives at most one factor of 11 in the denominator of each coefficient of $`z`$. Two such denominators can first meet in degree 22. The exponent is therefore divisible by 11 up to degree 21 and integral at degree 22. Its exponential and inverse are integral through degree 22 as well. Thus the check cannot discard the canonical residue because of its representative. [MST, §3.1, Algorithm 3.3](https://wstein.org/papers/pheight/pheight.pdf)

## Heights, determinant and units

For each of $`P,Q,P+Q`$, four exact rational doublings give the multiple by 16. The denominator $`d^2`$ of its x-coordinate and the corresponding y-coordinate denominator give the unit $`\sigma(t)/d`$. Since $`t`$ is divisible by 11, coefficients through degree three in $`\sigma/t`$ suffice modulo $`11^4`$. Replacing the chosen representative of the sigma parameter by its exact value changes the unit by a factor congruent to 1 modulo 11^4, since the formal logarithm of the curve has valuation at least one at the input. The logarithm of the unit is calculated modulo $`11^4`$ by taking its tenth power and expanding the ordinary logarithm around 1. Dividing by 11 and by $`16^2`$ gives the MST quadratic height modulo $`11^3`$. [MST, formula (1.1) and Algorithm 3.4](https://wstein.org/papers/pheight/pheight.pdf)

| Calculation | Value modulo 1331 |
| --- | ---: |
| MST height of P | 922 |
| MST height of Q | 1147 |
| MST height of P + Q | 500 |
| MST pairing matrix | [[818, 238], [238, 368]] |
| MST regulator determinant | 807 |
| Stein–Wuthrich regulator for cyclotomic generator 12 | 851 |

The matrix entry is $`h(A)+h(B)-h(A+B)`$ in MST's convention, with $`h`$ using $`\log_{11}/11`$. The determinant 807 has digits $`4+7\cdot11+6\cdot11^2`$, matching the first three entries in the published table. Multiply by $`(11/\log_{11}(12))^2`$ to pass to Cycle 4's convention. The resulting 851 times the local Euler multiplier 918 is 1252 modulo 1331, exactly the residue of the separately computed coefficient. The finite-precision agreement is in the 11-adic identity. [MST, §4.3](https://wstein.org/papers/pheight/pheight.pdf) · [Stein and Wuthrich, §§4–5](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)

## Replay and failed control

Run `python compute_regulator_11.py` with Python 3.8 or newer. Adding `--wrong-c` replaces the fitted residue by 55. The coefficient of $`t^{13}`$ in sigma fails integrality and the replay exits 1.
