#!/usr/bin/env python3
"""Verify this distribution and replay its exact checks with Python 3.10+."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
FILES = {"README.md", "REVIEW.md", "CITATION.cff", "paper.tex", "paper.pdf",
         "expected.json", "replay.py", "reflection.py", "requirements.txt", "verify.py"}


def main():
    seen = set()
    for line in (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([a-zA-Z0-9_.]+)", line)
        if match is None:
            raise SystemExit("Invalid manifest line")
        digest, name = match.groups()
        if name not in FILES or name in seen:
            raise SystemExit("Unexpected or duplicate file in manifest: " + name)
        seen.add(name)
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            raise SystemExit("Expected a regular file: " + name)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit("SHA-256 mismatch: " + name)
    if seen != FILES:
        raise SystemExit("Incomplete manifest")
    print(f"PASS: {len(seen)} SHA-256 entries", flush=True)
    data = subprocess.check_output(
        [sys.executable, "-I", "-B", str(ROOT / "replay.py")], cwd=ROOT
    )
    expected = json.loads((ROOT / "expected.json").read_bytes())
    if json.loads(data) != expected or expected.get("status") != "PASS":
        raise SystemExit("Exact check output disagrees with expected.json")
    print("PASS: exact replay agrees with expected.json")


if __name__ == "__main__":
    main()
