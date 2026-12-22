# Scope and comparison with prior work

Jongmin Choi, 23 December 2026. This comparison accompanies *A prime-weighted Green function bound for layered Ising chains*. It records the scope of the literature check and the author's earlier work. The paper supplies its own proofs. No claim of priority is made.

## Closest statements

The links below are to original articles, preprint texts or archived versions. Theorem numbers for preprints refer to the indicated sources.

| Source | Hypotheses and conclusion | Difference relevant to this paper |
|---|---|---|
| [Lee and Yang (1952), Theorem 3, Section IV and Appendix II](https://doi.org/10.1103/PhysRev.87.410) | Lattice gas with hard exclusion on a site and nonpositive pair energy off site. The grand partition polynomial has roots on the unit circle. | Locates zeros. It supplies no bound for an integral of a diagonal response over a selected time set. |
| [Newman (1975), Proposition 2 and Theorem 3](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf) | A law of Lee–Yang type has a product representation and signed even cumulants. | These are constraints on a law. They contain no spatial cuts or low-rank approximation of propagation slopes. |
| [Newman (1976), Theorems 2 and 3](https://www.jstor.org/stable/2041319) | The classification in Theorem 2 uses real zeros after every positive Gaussian damping. Theorem 3 treats a threshold for deformations of the xi kernel. | Equality at one transform does not grant the entire family of damping hypotheses. |
| [Newman and Wu (2019), Theorem 7](https://doi.org/10.1007/s00220-019-03453-0) | Weak probability limits of Lee–Yang laws remain in that class. | Closure alone gives no strict obstruction to a given target with the required zero location. |
| [Damanik, Fillman, Lukic and Yessen, Theorem 4.1](https://arxiv.org/pdf/1404.7065) | Bounded ferromagnetic couplings and a common field. Transfer hyperbolicity gives a zero-free arc for the finite model. | No prime-weighted statistic for a growing number of inhomogeneous time slopes. |
| [Damanik, Embree and Fillman, Theorem 1.1](https://arxiv.org/pdf/2211.01558) | Ergodic sampling with full support. Limiting zero counts on arcs with endpoints in gaps belong to a countable group. | The present hypotheses are deterministic and the observable is a response at a fixed cut. |
| [Langer, Pruckner and Woracek, Theorem 1.1](https://arxiv.org/pdf/2106.07391) | Bounds on a canonical system's Weyl coefficient in terms of the integrated Hamiltonian. | Related local spectral estimates do not by themselves compare the stopping event against a square of a prime polynomial. |
| [Soundararajan, Theorem 1 and Section 2](https://arxiv.org/pdf/0708.3990) | Dirichlet polynomial resonance produces large values of zeta. | Weighted testing is an established technique. Here the comparison is against Lipschitz functions of a growing list of angles, uniformly in the list. |

## Earlier papers by the author

1. [Zeros of weighted Ising chains and the Riemann xi function, v2.0.0, Theorem C](https://doi.org/10.5281/zenodo.25385918) fixes a common correlation strictly below one. There is no assertion here of a lower bound independent of that correlation.
2. [Weighted Ising chains near perfect correlation and the Riemann xi function, Theorems 3 and 4](https://doi.org/10.5281/zenodo.25436708) treats bounded piecewise monotonicity and counts of intervals of large variation relative to an exponential background. A group of atomic basic layers here can have singular mass N times b, equal to x to the eighth power. The small local discrepancy criterion of Theorem 4 need not hold.
3. [Prime resonance and short layers in weighted Ising chains, v1.0.0, Definition 2.1, Theorems 2.2 and 10.1](https://doi.org/10.5281/zenodo.25520677) is the closest predecessor. Sections 4 and 5 already give the cut and prime lower bound. The earlier argument also uses background diagonalization and spatial grouping. Definition 2.1 requires an inverse power saving relative to the length of every core gap, with a separate alternative for outer side intervals. Its rank condition uses the square root of Y divided by log L. Theorem 10.1 permits arbitrary basic masses but budgets at most a constant times x^(-1/20)/N in each interior gap. The present Theorem 2 fixes the basic masses, retains a slope hypothesis and permits a total x^(-1/20) in the gaps of a group. These criteria have different domains.

## Testing direct applicability

For the specified grid take atomic basic layers and a background constant on each group. In an interior gap near its center place two additional atoms of equal mass x^(-1/20)/2, separated by exp(-(log x)^2). Keep both away from the endpoints. This fits the present hypotheses and violates the earlier per-gap budget on that grid. A single isolated extra atom might simply be promoted to a layer in the older criterion. For the pair with x comparable to L, the separation is smaller than every fixed inverse power of L but greater than exp(-2Y) for every Y at least (log L)^6. On the given grid one cannot promote both as adjacent distinct layers with a polynomial lower gap bound, merge them into one permitted layer, or leave one as a small correction in the original gap. They lie inside the core. The new sampling estimate handles those positions without this step.

This comparison rules out a direct substitution on the displayed decomposition. It is not a claim that all possible alternative representations have been ruled out. The most specific contribution proposed for review is Theorem 1, equations (2) and (3), and its use in Theorem 2. Repeated optical amplification, the flux identity, harmonic positivity, the prime resonator and the signed cut mechanism are not claimed as discoveries.

## Search limits

The comparison used original papers and targeted searches for Ising limits of the xi kernel, transfer matrix zero sets, Szegő cocycles, canonical systems and prime resonance, including an arXiv full-text search. No equivalent statement or direct deduction of Theorem 1 was identified in these sources. This is a bounded search, not an exhaustive survey or an external peer review.
