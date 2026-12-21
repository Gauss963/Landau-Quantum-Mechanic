from config import *
for i in range(18,688):
 s=(root/'embedded'/f'{i:03}.txt').read_text()
 for m in re.finditer(r'(?i)\b(?:[fF]\s*[ιiIl1Ιί]\s*[GgΟο6c]\s*[.,]?|t\s*a\s*b\s*l\s*e)\s*\d(?: *\d)?',s):
  print(i,repr(s[max(0,m.start()-14):m.end()+16].replace('\n','|')))
