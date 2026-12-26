from pair import *
from config import starts
for c in range(14,20):
 for i in range(starts[c],starts[c+1],6):
  if i<460: continue
  pairs(c,i,min(i+5,starts[c+1]-1),360,2,str(i)+'pair.png')
