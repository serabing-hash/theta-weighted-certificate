"""Recheck the revised chain diagnostics from a clean extraction."""
from pathlib import Path
import hashlib, sys, subprocess
P=Path(__file__).resolve().parent

def integrity():
    known=set()
    for line in (P/'MANIFEST.sha256').read_text().splitlines():
        h,name=line.split('  ',1)
        path=P/name
        if (name in known or not path.is_file() or path.is_symlink() or
            P not in path.resolve().parents or hashlib.sha256(path.read_bytes()).hexdigest()!=h):
            sys.exit('FAIL manifest: '+name)
        known.add(name)
    files={a.relative_to(P).as_posix() for a in P.rglob('*') if a.is_file()
           and a.name!='MANIFEST.sha256' and '__pycache__' not in a.parts}
    if files!=known:sys.exit('FAIL unlisted or missing files')
    print('PASS manifest',len(known),flush=True)

if __name__=='__main__':
    integrity()
    if '--manifest-only' in sys.argv:sys.exit()
    for f in ['source_check.py','exact_review.py','analytic.py','checks.py','crosscheck.py','trace_test.py']:
        subprocess.run([sys.executable,'-B',str(P/f)],check=True,cwd=P)
    print("Diagnostics complete. No formal or numerical validation of the theorems is claimed.")
