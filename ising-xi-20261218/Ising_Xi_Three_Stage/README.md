# Zeros of weighted Ising chains and the Riemann xi function

Jongmin Choi · Integrated review draft · 18 December 2026

The PDF has 30 pages. The complete bibliography is in the TeX source. No external figures, bibliography database or private input data are needed. This release concerns homogeneous paths with free ends, a fixed correlation in (0,1) and nonnegative spin weights.

The earlier six-page note is incorporated into Sections 11 and 13. Start with (13.1), (13.2) and (13.6). The lower and upper estimates apply to different domains with the same measure. The internal review is a mathematical reading by one assistant. It carries no external referee endorsement or proof-assistant certification. No public record has been updated.

## Reading the release

| File | Use |
| --- | --- |
| Ising_Xi_Integrated.pdf | Typeset preprint with Theorems A–C on page 2 |
| Ising_Xi_Integrated.tex | Standalone pdfLaTeX source |
| Ising_Xi_Three_Stage_KO.md | Korean internal audit of proof dependencies, key estimates and limitations of checks |
| SOURCES.md | Source links with exact roles in the manuscript |
| MANIFEST.sha256 | SHA-256 of every enclosed file except the manifest |
| replay.py | Verify the distribution and run the diagnostics |
| source_check.py | Check references, citations, theorem order and environments |
| checks.py, checks.json | Transfer, disk, phase, arithmetic and scale checks |
| crosscheck.py, crosscheck.json | Separate spin, mixing, integral and frequency computations |
| trace_test.py, trace_data.json | Exact rational matrix traces and divisor comparisons |
| analytic.py, analytic.json | High-precision special-function checks |
| exact_review.py | Symbolic identities, exact exponent comparisons and finite dyadic tests |
| revision.diff | Changes from the original 25-page source |
| build.sh | Rebuild in a separate folder and compare extracted text if possible |

## Quick start

Extract Ising_Xi_Three_Stage.zip into an empty folder. From a terminal run the following commands. Use Python 3.10 or later. Install sympy 1.14.0 and mpmath 1.3.0 before the full replay. The manifest-only option needs just the standard library. The tests run locally.

~~~sh
cd Ising_Xi_Three_Stage
python3 -m pip install sympy==1.14.0 mpmath==1.3.0
python3 -B replay.py --manifest-only
python3 -B replay.py
~~~

The second command inside the folder checks both the file list and the byte hashes before it runs the scripts. Run it on the unmodified extraction. Hidden files introduced by an archive manager can also trigger the file list check. The manifest detects changes relative to the supplied list. It is not a digital signature.

The tests report 75 transfer matrices and 9,000 comparisons, 5,152 disk cases, 84 seven-spin comparisons, 504 exact spin-product checks, 162 even-moment bounds, 192 mixing checks, 18 trace cases and 5,000 divisor comparisons. The expected result includes a PASS line for each group. A nonzero exit code indicates a mismatch or execution error. Counts denote finite test cases and give no statistical confidence level for the theorems.

## Rebuild the manuscript

Use a POSIX shell and pdfLaTeX with Latin Modern, AMS packages, mathtools, microtype, geometry, booktabs, enumitem, fancyhdr, xcolor, hyperref and bookmark. A full TeX Live installation includes these packages. Poppler is optional for the layout comparison.

~~~sh
sh build.sh
~~~

The default output folder is Ising_Xi_Integrated_build beside the extracted directory. To use another empty location, pass it as the first argument. The script copies only the TeX source, disables shell escape, sets the source date and performs three passes. A notice that epstopdf cannot use shell escape is harmless because no EPS images are used. When pdftotext is available, the script compares the extracted layout text of the two PDFs. Exit code 2 means the texts differ. Inspect the two text files before interpreting differences. TeX and font versions can change line breaks, metadata, page counts and PDF bytes. On other systems copy Ising_Xi_Integrated.tex to a clean folder and run pdfLaTeX three times there.

## Recomputing expected data

Work in a disposable copy. The following commands overwrite its four expected-output files. Run the original replay before regenerating anything. Compare the new JSON with the original distribution. Replacing the expectations cannot serve as an independent test.

~~~sh
python3 -B checks.py --write
python3 -B crosscheck.py --write
python3 -B trace_test.py --write
python3 -B analytic.py --write
~~~

The recorded environment used CPython 3.12.16, mpmath 1.3.0, sympy 1.14.0, and pdfTeX 1.40.26 with TeX Live 2025/dev on Debian. All examples use fixed inputs. No random seed, zeta zero table, RH assumption or previous manuscript is required.
