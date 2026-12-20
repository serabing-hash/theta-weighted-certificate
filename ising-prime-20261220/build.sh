#!/bin/sh
set -eu
cd "$(dirname "$0")"
for pass in 1 2
do
  xelatex -halt-on-error -interaction=nonstopmode Ising_Prime_Selection.tex
done
if grep -E 'Overfull|undefined references|Missing character|LaTeX Warning' Ising_Prime_Selection.log; then exit 1; fi
