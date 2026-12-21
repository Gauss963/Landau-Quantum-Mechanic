import re,fitz,glob
from pathlib import Path
q=Path('tmp/pdfs');(q/'embedded').mkdir(exist_ok=True)
fitz.TOOLS.mupdf_display_errors(False)
d=fitz.open(glob.glob('Quantum*.pdf')[0])
for i,p in enumerate(d,1):
 s=p.get_text()
 (q/'embedded'/f'{i:03}.txt').write_text(s)
 for l in s.splitlines():
  if re.search(r'^\s*(F[ilg1][gl6]?\.?|table)\s*[0-9ivxl]+\.?\s*$',l.replace(' ',''),re.I):print(i,l.strip())
