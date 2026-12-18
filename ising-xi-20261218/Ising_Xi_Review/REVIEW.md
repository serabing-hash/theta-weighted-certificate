# Guide for referees

**Zeros of weighted Ising chains and the Riemann xi function**  
Jongmin Choi · 18 December 2026 · English preprint

## What is claimed

The Markov path has uniform one-site marginals and fixed correlation $0<r<1$ between consecutive spins. All coefficients are nonnegative and square summable. The path need not have a first or last positive coefficient. A zero weight leaves the site in place. The target is the moment generating function $F(z)=\xi(1/2+z)/\xi(1/2)$, and the complex value of zeta is denoted by $Z(t)$.

| Claim | Logical input | Proof location |
| --- | --- | --- |
| A. Infinitely many chain zeros missed by xi | The angle comparison and both mean estimates | Sections 3–13, especially page 22 |
| A. Stability under finite exhaustion | First part of A, local convergence and imaginary-axis location | Section 2, page 4 |
| B. One common interval and a uniform positive lower bound for the modulus of xi at a chosen zero | A and the buffer argument of Lemma 2.3 | Pages 4–5 |
| C. Strictly positive distance in the uniform norm on the real interval | B, normality and subquadratic logarithmic growth of the target | Page 5 |
| Corollary 2.4. No weak approximation of the target law | C, fourth moment bound and tightness | Page 5 |

The logical order is A, B, C even though the compactness consequences come first. The contradiction for A does not assume B or C. The bounds for B depend on the squared-norm upper bound and the positive maximum lower bound. The one-spin example on page 2 shows why that lower bound matters.

## Points to check by hand

1. **Local limits.** Escaping mass need not disappear in a weak limit. Equation (2.3) only compares moduli. The buffer length goes to infinity after coordinatewise convergence. Lemma 2.2 puts the nearby zeros supplied by Rouché on the correct axis.
2. **Geometry.** Check the return to the initial mark in Lemma 3.1. In (4.4) the same lift integer is used at both comparison points. In Proposition 5.2 the boundary integers on a type II side are ordered by monotonicity. Fatou's lemma is applied to failure indicators for fixed shifts. The proof never intersects all exceptional sets over all lengths.
3. **Fourier replacement.** In Proposition 6.1 the derivative bounds apply to every consecutive subcomposition along the actual trajectory. The Taylor argument controls perturbed trajectories. Only the boundary inputs are frozen. Recurrence costs depend on $|\mathcal I|$, while the Fourier dimension uses $|\mathcal D|$.
4. **Choice of height.** A collision between two subset sums of the integer vectors would leave a nonzero rational logarithm. Its lower bound has exponent 208 in $R$, below 210. Clustering keeps original representatives, so the same dichotomy covers their differences plus logarithms of ratios.
5. **Mean square.** In (9.5) coefficients through $X$ vanish after subtracting one. In (10.3) use the representatives of $A$ for the first part and of $AP$ for the dual part. The frequency replacement error is controlled by (9.7) before freezing the moving coefficients. A pointwise bound for the entire Dirichlet sum would be too expensive.
6. **Small fractions.** For a closed walk in Lemma 8.2 the product identity is exact because $2pY^{2p}<TU$. No rational independence is assumed. In (10.6) the lower bound on the common divisor comes from $ku,kv>X$ and the smaller threshold for the first sum.
7. **Weighted estimate.** The exponent $p=R^{53}$ in (8.4) for the short average is distinct from $l=\lfloor\sqrt N\rfloor$ in Lemma 12.1. The derivative bound must retain $M$. The indicator used in the proof of (12.3) is common to the whole dual polynomial at each fixed integration parameter.
8. **Contradiction.** Compare (13.1) and (13.2) after division by $hM$. The remaining factor has logarithm at most $-\nu N^{11/20}+O(\sqrt N\log N)$, tending to minus infinity. The estimate of the exceptional contribution is uniform for each shift and then integrated over a fixed interval.

## Alternate derivations

Appendix A checks the sign and cutoff change in the short mean with the unsmoothed approximate functional equation. It shares the summation estimates with the main proof. Appendix B checks the small fractions by a triangular kernel, the common divisors by a higher moment, and the weighted bound by a matrix estimate on a square root of the recurrence weight. These arguments have shared hypotheses and do not constitute separate external reviews.

## Reading the calculations

- The spin law and grouped matrix traces include exact rational comparisons. The phase and frequency tests include floating-point quadrature. The small trace examples use exact labels at nodes $\log j$. They do not test the full near-coincidence theorem.
- The two local expansions in crosscheck.py compare 21,609 and 99,225 ordered pairs. The positive-kernel comparison examines 10,368 pairs, of which 296 meet its finite near-frequency threshold.
- analytic.py compares the Mellin integral with the error function at five arguments. It records the residuals of (A.1) at four heights. No bound on an asymptotic constant is inferred from those samples.
- The source check counts 100 labels including 59 numbered equations, 164 reference commands and six bibliography keys. Successful compilation resolves the cross-references. Neither check can certify the reasoning.

The paper gives no numerical lower bound for the approximation error. It leaves open the problem for arbitrary graphs, variable interactions or signed weights. It gives no proof or disproof of the Riemann hypothesis. This is an internal review record. External peer review and formal verification remain outstanding.
