"""Exact small-rational tests of Lemma 8.2 and Appendix B."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import prod,comb
from pathlib import Path
import json, sys

def check(ok):
    if not ok: raise ArithmeticError('trace or divisor comparison')

def divisor(n,p=2):
    a=2;res=1
    while a*a<=n:
        j=0
        while n%a==0:
            j+=1;n//=a
        res*=comb(p+j-1,j)
        a+=1
    return res*(p if n>1 else 1)

def check_trace(m,Y,k):
    # For nodes log(i), a/b=j/i. S_ij=sqrt(j/i) times rational matrix M_ij.
    # Diagonal similarity preserves the trace of every power.
    M=[[sum((Q(divisor(a)*divisor(b),a)
         for a,b in product(range(1,Y+1),repeat=2) if a*i==b*j),Q(0))
         for j in range(1,m+1)] for i in range(1,m+1)]
    A=M
    for _ in range(k-1):
        A=[[sum(A[i][l]*M[l][j] for l in range(m)) for j in range(m)] for i in range(m)]
    tr=sum(A[i][i] for i in range(m))
    c=Counter()
    for x in product(range(1,Y+1),repeat=k):
        c[prod(x)]+=prod(divisor(a) for a in x)
    b1=m*sum(Q(w*w,n) for n,w in c.items())
    b2=m*sum(Q(divisor(n,2*k)**2,n) for n in c)
    check(0<tr<=b1<=b2)
    return [m,Y,k,str(tr),str(b1)]

cases=[check_trace(m,y,k) for m in (4,8,12) for y in (3,5) for k in (2,4,6)]
for n in range(1,5001): check(divisor(n)**8<=divisor(n,256))
data=dict(columns=['nodes','label_bound','power','trace','unrestricted_label_bound'],rows=cases,
          divisor_max=5000)
out=Path(__file__).with_name('trace_data.json')
if '--write' in sys.argv:out.write_text(json.dumps(data,indent=2)+'\n')
else:check(json.loads(out.read_text())==data)
print('PASS exact finite tests: %d trace cases and 5000 divisor comparisons'%len(cases))
