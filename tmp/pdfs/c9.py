from base import *

line(132,lambda s:s.replace(' + [J',r'\\ &{}+ [J').replace(r' - \\ -',' -').replace('aligned} (','aligned} &('))
line(348,lambda s:s.replace(r'\[H',r'\[\begin{gathered}\hat H').replace(r' + \frac{1}{2} \iint',r'\\ {}+ \frac{1}{2} \iint').replace(r"\hat{\psi}^+(\xi') \psi^+",r"\hat{\psi}^+(\xi) \hat{\psi}^+").replace(r'\tag',r'\end{gathered}\tag'))

save()
