# Review notes for version 1.0.0

These notes document the internal checks on the manuscript. External peer review is pending. The analytic arguments are written proofs. The accompanying programs check finite identities and sampled values.

## Proof dependencies

| Claim | Points to check |
| --- | --- |
| Theorem 1.1, upper bound | Lemma 3.1 and Proposition 4.1 keep the period visible. With derivative order `jm+j+4` the remaining power of `m+abs(t)` is `-j/2-3`. Lemma 2.1 absorbs the extra derivative orders. |
| Theorem 1.1, converse | Lemmas 5.1–5.2 treat the two frequency directions separately. Proposition 5.4 uses the first **nonzero grouped** coefficient in each direction. Lemma 6.1 subtracts the pole on the correct side of 1. Section 6 divides by the multiplier only for large frequencies. |
| Corollaries 1.2 and 7.2 | The weight sequence has quotients `a_n`. No extra factorial occurs. The box product has zeros on the imaginary axis. Applying the differential operator introduces the zero at 1. The divergent case uses the Denjoy–Carleman theorem. |
| Theorem 8.1 | The periodic array for each cofactor depends only on the product. Only that symmetry permits the logarithm on one coordinate to be averaged. The constant in the cutoff changes with the desired inverse power. |
| Theorem 9.1 | The coefficient of the mixed difference is `(-mu(d))^k`. The free variable is a real scale. The squarefree index is selected after prescribing the divisor-sum argument. All corners must be available with a uniform constant. |
| Theorem 10.1 | The moving weight has integral one in logarithmic coordinates. The finite convolution supplies bounds up to order N. Convergence at each fixed order gives no replacement in the growing-order argument. |
| Sections 11–12 | The common-divisor and near-pair deletions are charged to an absolute divisor majorant. The level classes partition individual divisor terms. Equation (12.2) includes a size threshold. |

## Checks that could falsify an implementation

- For the parity example, the first grouped coefficient is zero and the second is two. Replacing the first nonzero index by one would invalidate the multiplier argument.
- In degree two the multiplier for the constant array has no simple-pole term. The residue still involves three moments because the test transform is multiplied by a scale factor.
- The two odd-degree corner tests give opposite prefactors. Taking an absolute value before computing a mixed difference loses this test.
- With equal cutoffs alone, the corner data are missing. Theorem 9.1 gives no converse in that setting.
- Equation (11.5) imposes divisibility by 13. The corresponding von Mangoldt sum vanishes termwise. Dropping that restriction removes the reason for the bound.
- A walk with positive terminal height has only nonnegative net upward crossings. The level decomposition by itself cannot force cancellation between those nonzero net contributions.

## Reproduction record

| Test in the release | Observed result |
| --- | --- |
| Equation (8.2), degrees 2–4, sharp and general short factors | 24,576 equalities |
| Equation (9.2), all corners for each of two squarefree choices | 24,576 equalities |
| Direct and grouped coefficients before and after deletions | 8,192 equalities, 527 and 493 nonzero sites |
| Example 5.3 | 256 grouped dual coefficients |
| Product of four degree-ten Taylor polynomials, orders 2–5 | 4 rational polynomial checks |
| Congruence for the powers of 13 at d = 9239 | 1,000 exponents |
| All length-eight words over −1, 0, 1 | 52,488 steps and endpoint checks for each word |
| Equation (3.5) and its differentiated form | 12 comparisons at 80 decimal digits |

For the last row, each of three arrays is tested at both signs of the imaginary part. The code compares the values of the Dirichlet series and its negative derivative divided by the degree. The allowed difference is 10 to the power −52 times the largest of 1 and the two moduli. Both paths evaluate Hurwitz zeta with mpmath. See [README.md](README.md) for commands.

The finite checks cannot validate an estimate as the scale tends to infinity. In particular they supply no bound for the contribution of all classes below the threshold in (12.2). No claim of priority, resolution of the unrestricted bound, or external certification is made.
