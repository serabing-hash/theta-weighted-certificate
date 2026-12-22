# A prime-weighted Green function bound for layered Ising chains

Jongmin Choi · 23 December 2026 · v1.0.0 · Preprint without independent peer review

[Zenodo DOI 10.5281/zenodo.25539627](https://doi.org/10.5281/zenodo.25539627) · [Exact archived commit](https://github.com/serabing-hash/theta-weighted-certificate/commit/00700629782a160e422783727ac6c24e99a36e5c)

[Article](green.pdf) · [TeX](green.tex) · [Bibliography](references.bib) · [Prior results and scope](PRIOR_ART.md) · [License](LICENSE.md)

Theorem 1 bounds a prime-weighted average for each fixed observation cut. Equation (2) takes the supremum after averaging. Equation (3) permits arbitrary finite added measures with bounded total mass per group. Theorem 2 excludes the normalized xi function only for limits satisfying its grid, total mass and time-slope hypotheses. There is no assertion of unrestricted nonapproximation or a proof of the Riemann hypothesis.

## Start with the files in this directory

Use this directory by itself. Download all twelve files from the archive or use a Git checkout of the folder. Preserve LF line endings for checksum verification. The commands below run from the folder containing this README. No account, data downloads or private research notes are required for the tests. Installing dependencies may require network access.

### Finite checks

On Linux or macOS with Python 3.12 and venv, run

~~~sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python replay.py
~~~

On Windows use the following commands from PowerShell.

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe replay.py
~~~

If the pinned NumPy and mpmath versions are already installed, run only `python replay.py`. Leave assertions enabled. The expected console output is

~~~text
PASS  SHA256SUMS
PASS  local 4 finite test groups
PASS  transfer 6 finite test groups
Finite tests only. No asymptotic conclusion is certified by this program.
~~~

The runner checks the archived scientific files before testing. This README is excluded from the checksums so an archive link can be added later. The full reference output is in [example.json](example.json). To inspect either calculation independently, run `python check_local.py` or `python check_transfer.py` in the same environment. A failed assertion or a difference from the reference stops the runner. Floating values in the output are compared with relative tolerance 1e-8 and absolute tolerance 2e-8. Integers and strings must match exactly. Platform-dependent arithmetic can affect the last digits. The scripts contain the numerical tolerances for the underlying identities.

| Script | What is checked |
|---|---|
| check_local.py | Balanced subdivisions with 2–129 cells, disjoint covering and counting, 68 comparisons of the diagonal by two constructions, 612 truncated Poisson integral checks, exponent bookkeeping |
| check_transfer.py | Forced jumps, determinant and inverse formulas, positive matrix real parts, trace norm bounds, repeated phases, exact binomial weights for a sampling example, rational exponents and scaled matrix powers for equation (5) |

For 24 repeated blocks the computation gives approximately 0.693147180559945 per junction and 15.9423851528787 in total. Neither the asymptotic prime comparison nor the limiting exclusion is certified by a finite test. The proof is in the article.

### Rebuild the article separately

Use a complete TeX Live installation with pdfLaTeX, BibTeX, Latin Modern, amsmath, amssymb, amsthm, mathtools, microtype, geometry, xcolor, enumitem and hyperref. On a Unix shell run

~~~sh
mkdir -p build
cp green.tex references.bib build/
cd build
pdflatex -interaction=nonstopmode -halt-on-error green.tex
bibtex green
pdflatex -interaction=nonstopmode -halt-on-error green.tex
pdflatex -interaction=nonstopmode -halt-on-error green.tex
~~~

On Windows copy the two source files into a fresh folder and run the same four TeX commands there. The output is build/green.pdf. TeX distributions, fonts, timestamps and metadata can change binary checksums. Compare the equations and references against the supplied PDF. Do not overwrite the archival PDF before replay.

### Proof map

1. Equation (5) tests the proposed pointwise bound. It does not address a moving maximum under an integral.
2. In Section 3.1 the minimum node size is chosen over the entire tree. Equations (8) and (9) are separate consequences. The latter holds at every cut. The covering argument then fixes one cut.
3. Section 3.2 needs polynomial regularity on the full torus and the generator condition. Section 4 uses a single sample on both lines, fixed before averaging. The time-dependent intermediate chain never enters the prime comparison.
4. Section 5 compares exponents 0.36 and 0.45 with 0.48 on the same window. The zero restriction is deduced only under hypothetical equality.

Original materials are available under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [LICENSE.md](LICENSE.md).
