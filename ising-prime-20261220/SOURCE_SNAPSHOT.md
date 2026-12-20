# Source and input record

Prepared 20 December 2026. The manuscript contains the statements, hypotheses and arguments used from the working calculations. No access to a private notebook, external zero table or web service is needed for replay.

- [DLMF 25.2](https://dlmf.nist.gov/25.2) and [25.4](https://dlmf.nist.gov/25.4). The Euler product in Re s > 1, simple pole at 1, and the symmetric completed xi function provide the normalization and the sign of the prime sum. See Sections 1, 7 and 11.
- [DLMF 5.11](https://dlmf.nist.gov/5.11). The first terms of the logarithm of gamma and its derivative in sectors supply the real growth and vertical gamma increments. See Sections 2, 7, 9 and 11.
- [DLMF 27.2](https://dlmf.nist.gov/27.2). The asymptotic pi(x) ~ x/log x gives the mass of fixed logarithmic bands and bounds on dyadic intervals. See Sections 11, 18 and 19.
- [K. Soundararajan, arXiv:0708.3990v2](https://arxiv.org/abs/0708.3990v2). Methodological background on resonance. The specific arithmetic lemma used in this work is proved in Sections 10 and 11.
- exact_checks.py enumerates the four-site rows with weights in {0,1,2} and correlations 1/7, 2/3 and 127/128, plus each unit weight increment. transfer_checks.py contains the five test primes, pulse sizes, shifts of the real part, exact exponent comparisons and quadrature specifications. Both scripts are the complete raw numerical inputs.
