# Sharp decay criteria for periodic logarithmic divisor sums and truncated Möbius convolutions

**Jongmin Choi** · Independent Researcher, Seoul, Korea  
[0009-0008-7448-514X](https://orcid.org/0009-0008-7448-514X) · 24ping@naver.com  
English preprint · 18 December 2026 · Version 1.0.0

[Read the paper](paper.pdf) · [LaTeX source](paper.tex) · [Review notes](REVIEW.md)

The paper gives a criterion for the decay of a smoothed divisor sum after subtracting its polar term. Its converse applies to each fixed periodic array with a nonzero grouped Dirichlet series. For sharp Möbius truncations, the necessity argument uses all corners of a box of cutoffs. A separate construction allows the weight to vary with the scale. The final applications give estimates for specified portions of a two-variable sum. The unrestricted signed bound and the Riemann hypothesis remain outside the conclusions.

## Reproduce the finite checks

Extract the archive first. Open a terminal in the directory containing this file. Use Python 3.10 or later. On Windows, substitute `py -3` for `python3` if needed. The main check uses only the standard library and runs offline.

```sh
python3 -I -B verify.py
```

A successful run prints

```text
PASS: 10 SHA-256 entries
PASS: exact replay agrees with expected.json
```

The verifier checks the ten files in [SHA256SUMS](SHA256SUMS) and compares newly computed results with [expected.json](expected.json). The manifest excludes itself. Checksums detect changes relative to the supplied manifest. They do not authenticate the author. Use the original archive or a checkout with unchanged line endings. Keep edits and rebuilds in a separate directory.

To inspect the exact output directly, run

```sh
python3 -I -B replay.py
```

[replay.py](replay.py) uses integer prime exponents and rational coefficients for formal logarithms. It checks each index through 4096 in the convolution, mixed difference and grouped divisor tests. No prime tables, remote data or random seeds are required.

## Optional complex checks

Install the pinned dependency in an isolated environment, then run [reflection.py](reflection.py). A network connection is needed only to obtain the package if it is absent locally.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B reflection.py
```

On Windows use `.venv\Scripts\python.exe` in place of `.venv/bin/python`. The expected line is

```text
PASS: 12 complex comparisons at 80 decimal digits, scaled tolerance 1e-52
```

The two formulas share an implementation of the Hurwitz zeta function. This check detects sign and normalization errors at the sampled points. It offers no interval certification or proof of an asymptotic estimate.

## Build the manuscript

Use a current TeX Live installation with pdfLaTeX, AMS classes, Latin Modern, mathtools, microtype, geometry, xcolor, hyperref, booktabs and enumitem. All five bibliography entries are in [paper.tex](paper.tex). The build needs neither BibTeX nor external graphics. These commands leave the distributed PDF untouched.

```sh
mkdir build
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex
```

Inspect `build/paper.log` after the second pass for unresolved references and layout warnings. The supplied PDF has 18 pages. The tested toolchain used pdfTeX 1.40.26, Python 3.12.16 and mpmath 1.3.0. PDF bytes may vary with fonts, dates, file paths and distribution versions. The bundled checksum is for the distributed PDF.

## Citation and deposit

Cite Jongmin Choi, *Sharp decay criteria for periodic logarithmic divisor sums and truncated Möbius convolutions*, preprint, version 1.0.0 (2026). [CITATION.cff](CITATION.cff) carries the title, author, ORCID and keywords.

For a Zenodo deposit, use the publication type **Preprint**, language **English**, the title above and the abstract on page 1. The PDF is the reading copy. The ZIP contains the complete source and verification package, including the same PDF. For a persistent source reference use the GitHub directory at the deposited commit. No DOI has been assigned in these files.

The source repository carries the [CC BY-NC 4.0 license](https://github.com/serabing-hash/theta-weighted-certificate/blob/main/LICENSE). Third-party dependencies are installed separately.
