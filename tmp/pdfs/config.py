from pathlib import Path
import re,json,fitz
root=Path('tmp/pdfs')
fitz.TOOLS.mupdf_display_errors(False)
source='Quantum-Mechanic-Non-Relativistic-Theory.pdf'
starts=[0, 18, 42, 67, 99, 119, 150, 181, 216, 244, 268, 317, 373, 415, 450, 472, 491, 521, 612, 668, 688]
titles=['', 'The Basic Concepts of Quantum Mechanics', 'Energy and Momentum', "Schrödinger's Equation", 'Angular Momentum', 'Motion in a Centrally Symmetric Field', 'Perturbation Theory', 'The Quasi-Classical Case', 'Spin', 'Identity of Particles', 'The Atom', 'The Diatomic Molecule', 'The Theory of Symmetry', 'Polyatomic Molecules', 'Addition of Angular Momenta', 'Motion in a Magnetic Field', 'Nuclear Structure', 'Elastic Collisions', 'Inelastic Collisions', 'Mathematical Appendices']
def texfile(i):return f'chapter{i}.tex' if i!=19 else 'appendix.tex'
sp=[];sections=[]
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §(\d+|[a-f])\. (.*)',l).groups()
 sp.append(int(p));sections.append(t)
figpages=[81,83,89,90,93,95,96,97,127,139,144,145,196,199,199,200,203,205,209,234,253,255,282,290,311,311,321,323,327,362,366,374,375,382,383,384,385,386,386,387,419,420,421,447,462,551,551,554,593,637,641,669,669,671,673,677,678]
def final(s):
 s=re.sub(r"('+)(_(?:\{[^{}]+\}|[a-zA-Z0-9]))(?= *\^)",r'\2\1',s)
 s=re.sub(r"(\\mathcal\{E\}|[pv])_(\d)'_\{(\\m(?:ax|in))\}",r"\1'_{\2\,\3}",s)
 s=re.sub(r'\\(?:text|mathrm|operatorname)\{(\\nabla[^{}]*)\}',r'\1 ',s)
 return s
_clean=final
def final(s):
 s=_clean(s)
 s=re.sub(r"('+)\s*\^(\{[^{}]+\}|\\[A-Za-z]+|[0-9A-Za-z*])",lambda m:"^{"+(r"\prime "*len(m[1]))+m[2].strip('{}')+"}",s)
 s=re.sub(r'(?<![a-zA-Z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)(?![A-Za-z]))',r'\\dd ',s)
 return s
def movenote(t,anchor,key):
 off=t.index('\\fn{'+key);start=off+3
 level=0
 for i in range(start,len(t)):
  level+=(t[i]=='{')-(t[i]=='}')
  if not level:break
 note=t[off:i+1]
 return (t[:off]+t[i+1:]).replace(anchor,anchor+note,1)
_base=final
def final(s):
 h={'THE BORN CASE':'The Born case','LONDON CASE':'London case','PIPPARD CASE':'Pippard case'}
 s=re.sub(r'^(?:[A-Z -]{5,})$',lambda m:r'\subsection*{'+h.get(m[0],m[0].capitalize())+'}',s,flags=re.M)
 s=re.sub(r'\\S\{\}\\S\{\}(\d+)-(?=\d)',r'\\S{}\\S{}\1--',s)
 return _base(s)
