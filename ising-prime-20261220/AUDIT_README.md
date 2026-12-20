# Audit and replay

Use an untouched extracted directory. The input data are deterministic and embedded in the two scripts. The reference environment used Python 3.12.16 and mpmath 1.3.0. Install that dependency separately if needed. The replay itself is offline.

    set -eu
    sha256sum -c MANIFEST.sha256
    sh run.sh > ../replayed.log
    diff -u RUN.log ../replayed.log

The manifest covers every file in the distribution except itself. The enclosing ZIP is outside its scope. To typeset in a separate copy, use XeLaTeX, Latin Modern fonts and the packages declared in the preamble, then run sh build.sh. PDF timestamps, IDs and font subsets can change on recompilation. The archive manifest authenticates the supplied byte sequence relative to this manifest only.

## Acceptance rules

- PASS for finite replay requires a successful manifest check, both programs returning zero with all assertions active, and an empty difference from RUN.log.
- HOLD when an input, tool or dependency is missing, or evidence cannot be compared. The unrestricted theorem remains on hold regardless of the replay outcome.
- FAIL for the affected test on a hash mismatch, assertion failure or inconsistent reference log. Record the first difference before changing the environment or source.
- External mathematical review is pending. Do not interpret a matching run as review of the proof.

## Coverage

The first program computes exact rational probabilities by full enumeration and a separate two-state recursion. It checks second moments, even moments through order ten and monotonicity of the transform ratio at log 2. The second uses 65 decimal digits to check disk contraction, signed flips, diagonalization, curvature, real-axis projection, integrals and the linear response of a compressed group. The floating-point part is a diagnostic without interval certification. It does not simulate the full infinite density.
