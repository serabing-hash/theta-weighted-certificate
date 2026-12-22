"""Run in a clean directory with Python 3.12. No network calls or downloads."""
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
    raise SystemExit("Run without Python optimization. The tests use assertions.")
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1")
for row in (root/"SHA256SUMS").read_text(encoding="utf8").splitlines():
    sha, name = row.split("  ",1)
    if Path(name).name != name or hashlib.sha256((root/name).read_bytes()).hexdigest()!=sha:
        raise SystemExit("Checksum failure: "+name)
print("PASS  SHA256SUMS")
def compare(got, ref, key):
    if type(got) != type(ref):
        raise ValueError(key)
    if isinstance(got,dict):
        if got.keys()!=ref.keys():
            raise ValueError(key)
        for k in got:
            compare(got[k],ref[k],key+"."+k)
    elif isinstance(got,list):
        if len(got)!=len(ref):
            raise ValueError(key)
        for i,(x,y) in enumerate(zip(got,ref)):
            compare(x,y,key+"["+str(i)+"]")
    elif isinstance(got,float):
        if not math.isclose(got,ref,rel_tol=1e-8,abs_tol=2e-8):
            raise ValueError(key)
    elif got!=ref:
        raise ValueError(key)
ref=json.loads((root/"example.json").read_text())
for name in ("local","transfer"):
    data=json.loads(subprocess.check_output([sys.executable,str(root/("check_"+name+".py"))],env=env,cwd=root))
    compare(data,ref[name],name)
    print("PASS ",name, len(data),"finite test groups")
print("Finite tests only. No asymptotic conclusion is certified by this program.")
