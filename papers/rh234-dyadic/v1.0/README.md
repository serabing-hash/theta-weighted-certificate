# RH234: dyadic prime intervals

Jongmin Choi · Expanded research article v1.0

This paper consolidates selected results from the RH234 research notes on odd Möbius inversion, sparse-window detection at square arguments, gcd reductions and quantitative obstructions for factorial covers. It neither claims a proof nor a counterexample to the Riemann hypothesis.

이 논문은 홀수 뫼비우스 환원, 제곱수 희소 창 판정, 최대공약수 항등식, 팩토리얼 덮개의 비용 하한을 정리합니다. 미해결인 한쪽 위반 밀도 상계와 방법의 한계를 별도로 명시했습니다.

The six-page v0.1 is preserved in the parent directory. Version 1.0 includes the localization cutoffs, clipped density test, top divisor block and worked integer example.

- [Paper (PDF)](rh234.pdf)
- [LaTeX source](rh234.tex)
- [SHA-256](SHA256SUMS)

## Reproduce

- Compile: run `pdflatex rh234.tex` twice with a standard TeX Live installation.
- Check the finite arithmetic: `python3 replay.py` (Python 3, standard library only).
- Expected: `PASS: inversion=320, gcd=497, shift=3320`.
- The replay uses exact integers and fractions, not floating-point zeta evaluations. Finite checks do not certify asymptotic results.

For a Zenodo deposit, use only `rh234.tex` and `rh234.pdf`. Keep this README, the replay script, and the checksum manifest in the GitHub companion materials.
