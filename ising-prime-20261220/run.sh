#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I -c 'import sys,mpmath; assert sys.flags.optimize == 0 and mpmath.__version__ == "1.3.0"'
python3 -I exact_checks.py
python3 -I transfer_checks.py
