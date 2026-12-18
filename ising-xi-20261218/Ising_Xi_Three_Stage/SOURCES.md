# References and formula provenance

The numbering follows the embedded bibliography in Ising_Xi_Integrated.tex. Links point to the source records or equations. Background works motivate the choice of problem. The estimates for arbitrary weighted paths are argued in the manuscript.

## Background and special cases

1. D. Damanik, M. Embree and J. Fillman, [Gap Labels for Zeros of the Partition Function of the 1D Ising Model via the Schwartzman Homomorphism](https://arxiv.org/abs/2211.01558). Section 1 uses this preprint as context for transfer matrices and zero distributions.
2. T. D. Lee and C. N. Yang, [Statistical Theory of Equations of State and Phase Transitions. II. Lattice Gas and Ising Model](https://doi.org/10.1103/PhysRev.87.410), Physical Review 87 (1952), 410–419. Section 1 gives the historical motivation. Lemma 2.2 proves the path case directly.
3. X. Li and M. Radziwiłł, [The Riemann Zeta Function on Vertical Arithmetic Progressions](https://doi.org/10.1093/imrn/rnt197), IMRN 2015, issue 2, 325–354. See the [open preprint](https://arxiv.org/abs/1208.2684). For a single positive weight take progression step $\pi/a_0$ and offset $\pi/(2a_0)$. The proof for general paths does not invoke the progression result.
4. C. M. Newman, [Riemann Hypothesis and Statistical Mechanics](https://www.carmin.tv/en/video/riemann-hypothesis-and-statistical-mechanics). The description of the IHP minicourse, published 20 April 2015, formulates the broader approximation question for nonnegative weighted spin sums in ferromagnetic Ising models. The present manuscript restricts the interaction graph and strength.
5. NIST, [Digital Library of Mathematical Functions](https://dlmf.nist.gov/). The formula map below identifies the relevant equations.
6. D. Ruelle, [Characterization of Lee-Yang polynomials](https://doi.org/10.4007/annals.2010.171.589), Annals of Mathematics 171 (2010), 589–603. Section 1 cites the multivariate context.

## Formula map for reference 5

| Manuscript | Source | Check |
| --- | --- | --- |
| (1.3) | [25.4.4](https://dlmf.nist.gov/25.4.E4) | The factor is one half, with $s(s-1)$ and $\Gamma(s/2)$. |
| (2.4) and Section 9 | [5.11.1](https://dlmf.nist.gov/5.11.E1) | Apply the logarithmic gamma expansion in a sector away from the negative real axis. |
| (9.1) | [25.4.2](https://dlmf.nist.gov/25.4.E2) | $2^s\pi^{s-1}=2(2\pi)^{s-1}$. |
| (9.2), (10.2) | [5.11.2](https://dlmf.nist.gov/5.11.E2) | Differentiate in the complex variable first. Differentiation in height introduces a factor of $i$, giving the negative sign in (10.2). |
| Contour shift for (9.4) | [25.2.10](https://dlmf.nist.gov/25.2.E10) | Take enough Euler–Maclaurin terms on the fixed strip. The Gaussian factor controls the horizontal contours. |
| (A.1) | [25.9.3](https://dlmf.nist.gov/25.9.E3) | Use the complex two-sum formula with floor cutoff and error of order $t^{-1/4}$. |

The error-function representation (9.3) is derived by differentiating in $\log x$. Formula (9.4) is derived in Lemma 9.1. The complex $Z(t)$ used throughout is $\zeta(1/2+it)$. A real-valued Hardy function would change the phases in the local average.
