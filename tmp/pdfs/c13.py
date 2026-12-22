from base import *

line(374,lambda s:s.replace('{ll}','{lll}').replace(r'B_3^{(\ell)}',r'B_3^{(\xi)}').replace(r'B_1^{(\ell)}',r'B_1^{(\zeta)}').replace(r'A_\xi : & A \leftrightarrow B_1',r'A_\zeta : & A \leftrightarrow B_1'))


line(438,r'\[\begin{vmatrix}\langle0+|H|0+\rangle-E&\langle0+|H|2+\rangle\\\langle2+|H|0+\rangle&\langle2+|H|2+\rangle-E\end{vmatrix}=0.\tag{6}\]')

save()
