# Fixed-ratio correlations of prime discrepancies and an odd-grid divisor inequality

Jongmin Choi · Research preprint · 15 December 2026

This release contains the English manuscript and an independently runnable finite arithmetic check. The manuscript cites an intermediate one-sided prime-remainder theorem from the public Lean development at commit 72fead102f663d5c7a407964a13dc0cf9d977207. It distinguishes that input from the fixed-ratio and odd-grid derivations. No independent proof of the Riemann hypothesis, peer review, or Lean formalization of this manuscript is claimed.

- [Paper (PDF)](paper.pdf)
- [LaTeX source, with inline bibliography](paper.tex)
- [Reproduction instructions](repro/REPRODUCIBILITY.md)
- [Python checks](repro/reproduce.py) and [expected output](repro/expected.json)
- [Optional Lean declaration probe](repro/CheckExternalInput.lean)
- [SHA-256 checksums](SHA256SUMS)

## Build and verify

From this directory, on a standard TeX Live installation:

    latexmk -pdf -halt-on-error -interaction=nonstopmode paper.tex
    python3 repro/reproduce.py --compare repro/expected.json
    sha256sum -c SHA256SUMS

The checks generate their prime samples locally and require no credentials or downloaded data. The checksum command checks the distributed files before rebuilding, because a different TeX toolchain can produce a different PDF byte stream. Small-scale numerical results do not certify the analytic inequalities. Suggested reviewer checks are in the paper’s appendices.

This distribution does not vendor the external Lean repository or any external documents. Their original terms and attribution remain unchanged.
