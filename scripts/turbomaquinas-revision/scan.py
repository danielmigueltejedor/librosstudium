import re,pathlib
from pathlib import Path
p=Path('original/problemas-resueltos.tex').read_text()
m=Path('original/turbomaquinas-ule-2026.tex').read_text()
sim=Path('original/simulacros-originales.tex').read_text()
blocks=dict(re.findall(r'\\begin\{studiumworked\}\{[^}]*?(C\d\d-\d\d-[RP])\}(.*?)\\end\{studiumworked\}',p,re.S))
def items(b):return re.findall(r'\\item \$(.*?)\$ — (.*)',b)
