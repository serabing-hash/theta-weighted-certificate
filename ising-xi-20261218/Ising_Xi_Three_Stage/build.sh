#!/bin/sh
set -eu
cd "$(dirname "$0")"
src=$PWD
out=${1:-"$src/../Ising_Xi_Integrated_build"}
mkdir -p "$out"
out=$(cd "$out" && pwd)
case "$out/" in "$src/"*) echo 'Choose an output folder outside the release.' >&2; exit 1;; esac
cp Ising_Xi_Integrated.tex "$out/"
cd "$out"
export SOURCE_DATE_EPOCH=1797552000
export FORCE_SOURCE_DATE=1
for i in 1 2 3; do
  pdflatex -no-shell-escape -file-line-error -halt-on-error -interaction=nonstopmode Ising_Xi_Integrated.tex >"pass$i.log" || { tail -45 "pass$i.log"; exit 1; }
done
if grep -E 'undefined|multiply defined|Overfull|Underfull|Missing character|Rerun to get' pass3.log; then
  echo 'Inspect pass3.log for typesetting issues.' >&2
  exit 1
fi
grep 'Output written' pass3.log
if command -v pdftotext >/dev/null 2>&1; then
  pdftotext -layout "$src/Ising_Xi_Integrated.pdf" original.txt
  pdftotext -layout Ising_Xi_Integrated.pdf rebuilt.txt
  if cmp -s original.txt rebuilt.txt; then
    echo 'Extracted layout text agrees.'
  else
    echo 'Different typesetting or content. Review original.txt and rebuilt.txt.'
    exit 2
  fi
fi
