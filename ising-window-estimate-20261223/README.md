# Mollified zeta samples on perturbed lattices and zeros of ordered Ising transfers

Jongmin Choi · Reproducibility materials · 23 December 2026

[Published preprint, version 1.0](https://doi.org/10.5281/zenodo.25559774) · [Original materials cited in the paper](https://github.com/serabing-hash/theta-weighted-certificate/tree/2baa15887195adf35a4cfc4a4301308df522f11f/ising-window-estimate-20261223)

The post-publication update adds the DOI to this guide and refreshes the manifest. The code and test data are unchanged.

## Run from this directory

Save the files together or check out this repository and enter
`ising-window-estimate-20261223`. Use Python 3.10 or later. The script needs no
third-party modules, data downloads, random seeds or credentials.

```sh
python3 -B verify.py
```

On Windows use `py -3 -B verify.py`. The script reads `expected.json` beside
itself. A successful execution returns status 0 and ends with
`PASS (finite identities only)`. An optional integrity check on GNU systems is
`sha256sum -c SHA256SUMS`. See `example.txt` for one run. Floating-point
residuals can vary across platforms. The maximum scaled error for each test
must be below 1e-9. The scale is the maximum of one and both absolute values.
The energy is compared after rounding to eight decimal places. If the
energy alone disagrees, compare the arithmetic library and Python version
before interpreting the difference. Do not regenerate the reference to fix a failure.

## What the checks cover

| Key | Independent comparison |
|---|---|
| divisor_sum | Möbius divisor sums against the indicator of 1 |
| reduced_ratios | Double sum over k,d against coprime p,q with the common multiplier summed first |
| ordered_flow | Real diagonal contractions after free rotations against the lifted angle update |
| exit_root | Real part of the matrix output at 32 roots located by angle bisection |
| window_multiplicity | Row sum against a triangular endpoint count with a flat interior |
| fourier_trace | Sum of energies in the normalized Fourier basis against the entrywise energy |
| complex_projection | Bilinear sample sum against its projected term plus residual |

At T=512 we use X=N=9 and P=4096 to exercise nontrivial divisors and
overlapping windows. These are deliberately finite test parameters.
The 163 points give 155 complete windows. The reported scalar is
the sum of squared moduli of the finite centered polynomial in all windows,
divided by 155 times 9, at the common shift 0.27. The transfer test uses
six finite masses for which the ordered update is exactly computable.

None of these tests establishes an asymptotic bound, a zero of the Riemann
zeta function, the existence of an infinite measure or the validity of an
unrestricted exclusion claim. The proofs in the paper must be checked separately.

## Building the paper

The standalone TeX source is distributed with the preprint. With a full
TeX Live installation, put the source in a clean folder and run the
following command three times there.

```sh
pdflatex -interaction=nonstopmode -halt-on-error MollifiedZeta.tex
```

The bibliography is embedded. No external plot, BibTeX run or shell escape
is needed. Different TeX releases may change line breaks and PDF metadata.

## Reuse

The files in this directory are licensed under CC BY-NC 4.0. See LICENSE.md.
