# Research summary

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Source audit](sources.md)

- [Cycle 1](cycle-01.md) Mapped the literature and checked that two rational points on 389.a1 are independent using reduction at 11.
  The reduction at 5 did not certify independence, and the curve is outside the cited low-corank claim.

- [Cycle 2](cycle-02.md) Checked the published hypotheses behind bounds for the 11-Selmer group of 389.a1.
  The calculation gives dimension two and leaves the comparison with the complex derivative open.

- [Cycle 3](cycle-03.md) Enclosed the complex second derivative near 1.518633 and checked a rank-zero control.
  Halving the calculation failed the control.

- [Cycle 4](cycle-04.md) Reproduced the second cyclotomic coefficient as 1252 modulo 1331.
  The comparison with the regulator uses the stated generator and Euler factors.

- [Cycle 5](cycle-05.md) Recomputed the 11-adic regulator directly from the two rational points.
  The three base-11 digits agree in the stated normalization.

- [Cycle 6](cycle-06.md) Checked the arithmetic of the points and the reduction modulo 11 in Lean.
  Replacing the second point with a duplicate failed.

- [Cycle 7](cycle-07.md) Enclosed the classical leading-term quotient in an interval containing 1.
  The interval excludes every other integer and leaves exact equality open.

- [Cycle 8](cycle-08.md) Checked the polynomial identity behind the regulator's cancellation bound in Lean.
  Changing the constant from 389 to 388 failed.

- [Cycle 9](cycle-09.md) Audited the case for a central zero of order two on 389.a1.
  Published inputs exclude orders zero and one, and the second derivative enclosure excludes higher orders.

- [Cycle 10](cycle-10.md) Checked the first-nonzero-coefficient deduction in Lean.
  The elliptic-curve and analytic inputs remain separate.

- [Cycle 11](cycle-11.md) Used rational arithmetic and explicit tails to enclose the second derivative between 1.504711705263 and 1.532493386416.
  The rank-zero control matched its reference and a planted lower bound of 2 failed.

- [Cycle 12](cycle-12.md) Checked the two numerical error-budget comparisons in Lean.
  A planted smaller budget failed.

- [Cycle 13](cycle-13.md) Replayed the arithmetic of one integration cell in Lean and Python.
  Flooring its final upper endpoint excluded a corner product.

- [Cycle 14](cycle-14.md) Checked the outward-rounding rule over signed integers in Lean.
  The false inward-rounding variant failed on the selected corner.

- [Cycle 15](cycle-15.md) Replayed all 48 signed polynomial steps for one cell.
  The widening budget is at most 3.618 × 10⁻¹² per endpoint, and omitting cross corners failed.

- [Cycle 16](cycle-16.md) Checked the four-corner rule and one outward-rounded polynomial step in Lean.
  The result uses grid inputs.

- [Cycle 17](cycle-17.md) Extended the enclosure to rational inputs across all 48 coefficients of the cell.
  A one-unit change to the expected endpoint failed.

- [Cycle 18](cycle-18.md) Checked two exact evaluations at the off-grid midpoint and enclosed the value between adjacent grid marks.
  Shifting the bracket up by one unit failed.

- [Cycle 19](cycle-19.md) Recomputed the cell's exponential input band with exact fractions and explicit Taylor remainder bounds.
  A reciprocal control agreed and flooring the upper endpoint failed.

- [Cycle 20](cycle-20.md) Checked the finite exponential-input arithmetic in Lean with six empty axiom lists.
  The Taylor remainder and real exponential interpretation are justified separately.

- [Cycle 21](cycle-21.md) Matched the two logarithm endpoints with independent series and recovered one cell's signed contribution.
  Rounding the upper logarithm endpoint down failed the direct check.

- [Cycle 22](cycle-22.md) Checked the combined cell calculation in Lean with the computed exponential and polynomial bands.
  The direct logarithm check catches a defect that the final printed interval hides.

- [Cycle 23](cycle-23.md) Replayed all 3,008 integration cells in 47 blocks and recovered the finite integral.
  Ordered coverage rejected four faults, including a substitution that keeps the count and subtotal unchanged.

- [Cycle 24](cycle-24.md) Checked exact coverage and the addition of the 47 supplied subtotals in Lean.
  A full-size relabelling preserves the count and is rejected, while the individual subtotal calculations remain inputs.

- [Cycle 25](cycle-25.md) Replayed the full Cycle 11 derivative certificate and recovered its interval with both tails.
  The replay rejects a certificate that drops either allowance for omitted terms.

- [Cycle 26](cycle-26.md) Checked both tail allowances and the derivative interval in Lean with five empty axiom lists.
  Lean rejected a zero allowance for either tail. The analytic inputs and rank argument remain separate.

- [Cycle 27](cycle-27.md) Recomputed the first 64-cell subtotal in Lean from its interval inputs.
  Each intermediate rounding was checked. Flooring one logarithm upper bound failed even though the second cell's final rounded numbers could hide it.

- [Cycle 28](cycle-28.md) Recomputed a second 64-cell subtotal in Lean, choosing the widest interval among the remaining blocks.
  Lean checked the handoff from the first block and rejected omitting the log-two term. The two replays cover 128 of the 3,008 cells.

- [Cycle 29](cycle-29.md) Recomputed cells 256–319 in Lean from a reproducibly generated input table.
  The check rejected a one-unit error in a checkpoint. Three recomputed blocks cover 192 of the 3,008 cells.

- [Cycle 30](cycle-30.md) Maps the exact scope and first unresolved step of each of the 29 preceding results.
  It ranks the three remaining obstacles and explains which require new mathematics.

- [Cycle 31](cycle-31.md) Isolated the logarithm remainder bound and checked four rational cases.
  The Lean 4.8.0 probe found integer and fraction support. Its active import path lacked the real logarithm and integration library.

- [Cycle 32](cycle-32.md) Checked the rational denominator inequality in Lean for all integer pairs satisfying the stated assumptions.
  A too-small allowance failed at the sample nodes. The real logarithm integral and its relation to the derivative remain cited.

- [Cycle 33](cycle-33.md) Checked the general finite geometric bound in the logarithm-tail model and rejected a cap of 727 for a value of 728.
  The Cauchy limit of the real series and its identification with the logarithm remain cited analysis.

- [Cycle 34](cycle-34.md) Traced the argument from cited theorems and checked arithmetic to the recorded double zero for the single curve 389.a1.
  The independent AI reviewer found no flaw in the cited argument for this one curve. No human mathematician has read it.

- [Cycle 35](cycle-35.md) Computed an exact zero central modular symbol at level 389 using 325 relation rows.
  The same code found a nonzero central symbol at level 11 and rejected a planted change to the target certificate.

- [Cycle 36](cycle-36.md) Lean reassembled all 325 modular-symbol rows and rejected a one-unit multiplier error.
  It checked the nonzero level-11 functional on all 48 relations. The analytic pairing remains cited.

- [Cycle 37](cycle-37.md) Computed sign +1 on 389.a1 and −1 on 37.a1 from their tangent data.
  The exact central zero and the cited symmetry give the first-derivative zero without the low-rank theorem.

- [Cycle 38](cycle-38.md) Lean checked the discrete sign inputs and a general deduction in an integer coefficient model.
  The false control sign was rejected. The analytic link to the L-function remains cited.

- [The double zero of the L-function of 389.a1](double-zero-of-389a1.md) Gives two routes to the lower zeros and a rational enclosure of the second derivative for a previously documented result.
  Includes hand calculations, exact references, and an appendix for replaying the computations.

- [Cycle 40](cycle-40.md) Computed sign +1 and a zero central modular symbol for the documented rank-two curve 433.a1.
  Reusing the old eigenvalue or changing a certificate multiplier was rejected. The second derivative was outside this calculation.

- [Cycle 41](https://github.com/The-AGI-Studio/birch-and-swinnerton-dyer-research-notes/pull/3) Prepared a front-page reading guide with citations and a [mathematical topic index](notes/README.md).
  The front page is in a pull request awaiting independent reading.

- [A rational enclosure of the second derivative for 433.a1](notes/second-derivative-of-433a1.md) Used exact fractions to enclose the positive ordinary derivative with both tails.
  Omitting either allowance failed. The general conjecture and the exact leading-term identity remain open.

- [Rounding both allowances for 433.a1 in Lean](notes/rounding-certificate-for-433a1.md) Checked both rounded allowances and enclosed the quadratic coefficient in [0.9376406514186, 0.9563497737749].
  Either zero budget was rejected. The analytic identity and finite mesh inputs come from the companion note.

- [What is known for elliptic curves of rank two](notes/what-is-known-in-rank-two.md) Compares the two documented examples, low-rank theorems, prime-specific results and the conjectural exact identity.
  Exact witnesses of 11-adic valuations −1 and +1 fit the earlier real quotient interval, which contains just one integer.

- [The Selmer group of 433.a1 at 11](notes/selmer-group-of-433a1-at-11.md) Applied the published bound to get dimension and corank two, with no 11-primary Tate–Shafarevich classes.
  The same ordinary-reduction test rejects 89. The conclusion at 11 leaves the exact complex leading term open.

- [The L-function of an elliptic curve and its central zero](notes/the-lfunction-and-its-central-zero.md) Introduces the point counts, Euler factors, analytic continuation and Taylor order needed for the pilot.
  Five points modulo 2 give the local trace −2. Adding a constant to the Taylor model preserves its second derivative but changes its order to zero.

- [The 11-adic quadratic coefficient and regulator of 433.a1](notes/the-11-adic-coefficient-and-regulator-of-433a1.md) Recomputes 985 for the coefficient and 307 for the generator-normalized regulator modulo 1331; the Euler-adjusted quotient is 1.
  Omitting the reflected sum or changing the sigma parameter is rejected. The finite comparison agrees with the published Selmer result at 11.

- [Two rank-two elliptic curves side by side](notes/two-rank-two-elliptic-curves-compared.md) Compares the documented ranks, independent computations, and what remains open for 389.a1 and 433.a1.
  Their different regulators both give quotient 1 modulo 1331 with the common Euler multiplier; interchanging the regulators fails.

- [The real regulator and classical quotient of 433.a1](notes/real-regulator-and-quotient-of-433a1.md) Uses exact duplication and bounded rational logarithms to enclose the regulator and get a quotient interval [0.990090312459, 1.009865287279].
  Both planted errors fail. The only integer in the interval is 1, while the interval supplies no integrality or 11-adic valuation.

- [The ordinary cyclotomic leading term in rank two](notes/the-ordinary-cyclotomic-leading-term-in-rank-two.md) Derives the ordinary valuation formula from two published theorems and gives its hypotheses.
  The one-digit check fails at 13 for 433.a1, where the quadratic coefficient has valuation one. At 89 the good ordinary hypothesis fails. The complex comparison remains open.
