"""Structural checks for this plain LaTeX source, not a general TeX parser."""
from pathlib import Path
import re,collections
src=Path(__file__).with_name('Ising_Xi_Integrated.tex').read_text(encoding='utf-8')
def need(cond,msg):
    if not cond: raise ValueError(msg)
def find(pattern):return re.findall(pattern,src)
labels=find(r'\\label\{([^{}]+)\}')
refs=find(r'\\(?:eqref|ref)\{([^{}]+)\}')
bib=find(r'\\bibitem\{([^{}]+)\}')
cites=find(r'\\cite(?:\[[^\]]*\])?\{([^{}]+)\}')
for name,ls in [('labels',labels),('bibitems',bib)]:
    need(len(set(ls))==len(ls),'duplicate '+name)
need(set(refs)<=set(labels),'unknown reference')
need(set(cites)==set(bib) and len(bib)==6,'citation mismatch')
need(find(r'\\label\{thm:(\w+)\}')==list('ABC'),'main theorem order')
stack=[]
for action,name in find(r'\\(begin|end)\{([^{}]+)\}'):
    if action=='begin':stack.append(name)
    else:need(stack and stack.pop()==name,'environment mismatch')
need(not stack,'open environment')
need(not any(x in src for x in ['??','FIXME','TODO','\ufffd']),'unresolved text')
print('PASS source structure',dict(labels=len(labels),equations=sum(x.startswith('eq:') for x in labels),references=len(refs),sources=len(bib)))
