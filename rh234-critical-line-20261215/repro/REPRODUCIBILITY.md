# Reproducibility

## Build and run

From the directory containing paper.tex:

    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build paper.tex
    python3 repro/audit.py
    sha256sum -c SHA256SUMS

Use Python 3.8 or newer. The audit uses only the standard library.
A typical TeX Live installation needs amscls, amsmath, geometry,
mathtools, booktabs and hyperref. The authoring build used pdfTeX
from TeX Live 2025 and Poppler to inspect the resulting PDF.

## What is being checked

The rational samples exercise all three exponent gaps in the
mollifier proof, the identity for the Mellin weight, the sign of
the real boundary residue and the cancellation at the centered
s=1 pole. The bounded complex-number tests exercise the CRT split
and the Legendre Gauss identity, including zero frequency and
frequencies divisible by the twisting prime. These computations
test normalization, not asymptotic estimates, zeta zeros or
the validity of the imported arithmetic theorem.

## External input

The one-sided inequality is New.eventually_primeRemainder_le_rpow
in the public readable Lean project grh/, commit
72fead102f663d5c7a407964a13dc0cf9d977207.

- Pinned project: https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh
- Input location: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L185-L190
- Upstream analytic criterion, credited but not used as a black box: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean
- Independent public verification of the Lean development: https://math.mit.edu/~drew/shortgrh/

The proof of the arithmetic bound is not reimplemented here. To
replay upstream verification, use the project-pinned Lean toolchain,
dependencies and instructions in the upstream repository. This
release does not claim to have rerun the whole Lean build or to
formally certify the manuscript. The source states the new note's
dependency on the external theorem explicitly.
