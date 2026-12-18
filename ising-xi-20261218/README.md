# Zeros of weighted Ising chains and the Riemann xi function

**Jongmin Choi** · Independent Researcher, Seoul, Korea · [ORCID](https://orcid.org/0009-0008-7448-514X)  
Preprint for review · 18 December 2026 · Version 2.0.0

[Read the 30-page paper](Ising_Xi_Three_Stage/Ising_Xi_Integrated.pdf) · [LaTeX source](Ising_Xi_Three_Stage/Ising_Xi_Integrated.tex) · [Complete archive](Ising_Xi_Three_Stage.zip) · [Zenodo 2.0.0](https://zenodo.org/records/25385918) · [DOI 10.5281/zenodo.25385918](https://doi.org/10.5281/zenodo.25385918) · [All versions on Zenodo](https://doi.org/10.5281/zenodo.25385137)

For a symmetric nearest-neighbour Ising path at fixed correlation in (0,1), the manuscript studies nonnegative square-summable spin weights in arbitrary order. It gives an obstruction to uniform approximation of the normalized Riemann xi function on the real interval [0,1]. The argument concerns fixed-coupling paths. The Riemann hypothesis and the approximation question for general graphs remain outside its conclusions.

## What changed in version 2.0.0

Sections 4–6 expand the geometric comparison. Remark 11.2 gives the error relative to the weighted mass. Section 13 adds a real-axis proof with a moving cutoff and compares the full average with the integral over the neighbourhood of zeta zeros at the same height. Remark 2.4 checks the limiting argument by a direct coupling. See the [source changes](Ising_Xi_Three_Stage/revision.diff).

This preprint has undergone internal review. External peer review and formal verification remain open. The [Korean review notes](Ising_Xi_Three_Stage/Ising_Xi_Three_Stage_KO.md) and the enclosed guide record the state at the end of that review, before publication of this version. The archive preserves the reviewed files byte for byte.

## Reproduction

See the [reproduction guide](Ising_Xi_Three_Stage/README.md) and [formula sources](Ising_Xi_Three_Stage/SOURCES.md). Extract the ZIP into a clean directory. Use Python 3.10 or later in a fresh environment and pdfLaTeX for the build.

```sh
cd Ising_Xi_Three_Stage
python3 -m pip install sympy==1.14.0 mpmath==1.3.0
python3 -B replay.py
sh build.sh
```

The scripts check file integrity, finite examples and algebraic identities. The asymptotic estimates require mathematical review.

Archive SHA-256  
`87099aef2144aea59753caeaeabaf9c8aa8f6cd0d5957f2c531fc22ae43dd9e9`

## Earlier version

[Version 1.0.0 on Zenodo](https://doi.org/10.5281/zenodo.25385138) · [25-page paper](Ising_Xi_Review/Ising_Xi.pdf) · [Original reproduction package](Ising_Xi_Review.zip)

© 2026 Jongmin Choi. The author's original work is available under [CC BY-NC 4.0](../LICENSE). Third-party materials retain their own terms.
