from base import *

pages[216]=movenote(movenote(pages[216],'about the $z$-axis.','Apart from'),'system is rotated.','In mathematical terms')
edit(216,(r'\lead{In} BOTH',r'\lead{In both}'),('are the \\emph{irreducible representations}',r'are the \emph{irreducible representation}'))
edit(217,(r'denoted by $\sigma$',r'denoted by $s$'))
line(34,r'\[\{\hat s_y,\hat s_z\}=\ii\hat s_x,\quad\{\hat s_z,\hat s_x\}=\ii\hat s_y,\quad\{\hat s_x,\hat s_y\}=\ii\hat s_z,\tag{54.1}\]')
edit(218,*[('f_'+i,r'\hat s_'+i) for i in 'xyz'],('operator $l_z$',r'operator $\hat l_z$'),('....',r'$\ldots$.'))
edit(219,('$hs$',r'$\hbar s$'),(' = l +',r' = \mathbf l +'),('sum_a l_a',r'sum_a \mathbf l_a'),('---(','--('))
line(77,r'\[f_{\sigma_2\sigma_1}=\sum_\sigma\psi_{\sigma_2}^*(\sigma)[\hat f\psi_{\sigma_1}(\sigma)].\tag{55.2}\]')
line(82,r'\[\psi_{\sigma_1}(\sigma)=\delta_{\sigma\sigma_1},\quad\psi_{\sigma_2}(\sigma)=\delta_{\sigma\sigma_2}.\tag{55.3}\]')
edit(220,(r'\vec{s}_{',r'\bar s_{'),(r'\vec{s}',r'\bar{\mathbf s}'),(r'(f \psi',r'(\hat f\psi'),(r'$f\psi',r'$\hat f\psi'),('operator $f$',r'operator $\hat f$'),('operator $f_z$',r'operator $\hat s_z$'),(r'and $\psi_{\sigma_1}',r'and $\psi_{\sigma_2}'))
line(86,r'''\[\begin{aligned}
(\hat f\psi_{\sigma_1})(\sigma)&=\sum_{\sigma'}f_{\sigma\sigma'}\psi_{\sigma_1}(\sigma')\\
&=\sum_{\sigma'}f_{\sigma\sigma'}\delta_{\sigma'\sigma_1}\\
&=f_{\sigma\sigma_1},
\end{aligned}\]''')
line(90,r"\[(\hat{\mathbf s}\psi)(\sigma)=\sum_{\sigma'}\mathbf s_{\sigma\sigma'}\psi(\sigma').\tag{55.4}\]")
line(96,r'\[\hat{\mathbf s}=\tfrac12\hat{\bm\sigma},\tag{55.6}\]')
edit(221,(r'and $\psi_{\sigma}',r'and $\psi_{\sigma_2}'),(r'\mathfrak{s}',r'\hat s'),(r'\mathcal{L}',r'\hat L'),('-i ',r'-\ii '),(r'\\ i &',r'\\ \ii &'))


line(111,r'\[\tr\hat\sigma_i=0,\quad\tr\hat\sigma_i\hat\sigma_k=2\delta_{ik}.\tag{55.11}\]')
edit(222,(r"\psi(\sigma)'",r"\psi'(\sigma)"),(r'$e^{2\pi i',r'$\e^{2\pi\ii '),(r'\hat{\sigma}',r'\hat{\bm\sigma}'),(r'\hat{\bm\sigma}_i',r'\hat\sigma_i'),(r'\delta\phi \cdot',r'\delta\phi\,'))
line(131,r'\solution From the general formula (31.3), which is valid for the addition of any two angular momenta, we find $\mathbf s_1\cdot\mathbf s_2=\tfrac14$ for $S=1$, $\mathbf s_1\cdot\mathbf s_2=-\tfrac34$ for $S=0$.')
edit(223,(r'b \cdot \hat{s}',r'\mathbf b\cdot\hat{\bm\sigma}'),('B = (b/2b)',r'\mathbf B = (\mathbf b/2b)'),(r's_1 \cdot s_2',r'\mathbf s_1\cdot\mathbf s_2'),('S = s_1 + s_2',r'\mathbf S = \mathbf s_1+\mathbf s_2'),(r'\hat{s}$',r'\hat{\mathbf s}$'),(r'\hat{s}\psi',r'\hat{\mathbf s}\psi'),(r'\dd \psi^2',r'd\psi^2'),(r'\hat{\mathcal{O}}',r'\hat U'))
line(158,r"\[\psi^{1\prime}\phi^{2\prime}-\psi^{2\prime}\phi^{1\prime}=(ad-bc)(\psi^1\phi^2-\psi^2\phi^1),\]")
edit(224,(r'\mathcal{U}',r'\hat U'))
edit(225,(r'\mathcal{O}',r'\hat U'))
line(202,r'\[\psi_\lambda{}^\mu=g_{\lambda\nu}\psi^{\nu\mu},\qquad\psi_{\lambda\mu}=g_{\lambda\nu}g_{\mu\rho}\psi^{\nu\rho},\]')
line(203,r'so that $\psi_{12}=-\psi_1{}^1=-\psi^{21}$, $\psi_{11}=\psi_1{}^2=\psi^{22}$, and so on.')
edit(226,(r'\psi^\nu\rho\sigma',r'\psi^{\nu\rho\sigma}'),(r'contraction of the spinor $\psi_{\lambda\mu}\psi^{\nu\rho\sigma}',r'contraction of the spinor $\psi_{\lambda\mu}{}^{\nu\rho\sigma}'),(r'\psi_{\lambda\mu}^{',r'\psi_{\lambda\mu}{}^{'),(r'-\psi_\lambda^\lambda',r'-\psi^\lambda{}_\lambda'),(r'\psi_\lambda^',r'\psi_\lambda{}^'))
edit(227,(r'\psi_{\mu}^\nu',r'\psi_{\mu}{}^\nu'),(r'\psi_{\lambda}^\nu',r'\psi_{\lambda}{}^\nu'),(r'spinors $\psi^1\psi^2',r'spinors $\psi^\lambda\psi^\mu'),(r'product $\psi^1\psi^2',r'product $\psi^1\psi^1'))

save()
