from base import *

line(192,lambda s:s.replace(r'\begin',r'\left.\begin',1).replace(r'\quad \left. \begin{array}{l} ',''))

save()
