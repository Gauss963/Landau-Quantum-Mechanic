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


edit(225,(r'mixed components $\psi_{\lambda\mu}',r'mixed components $\psi_\lambda{}^\mu'))
line(246,r'''\newcommand{\spinindices}[2]{\tfrac{11\ldots}{#1}\,\tfrac{22\ldots}{#2}}
\[\psi\spinindices{s+\sigma}{s-\sigma},\]''')
line(250,r'\[\sum_{\sigma=-s}^s|\psi(\sigma)|^2=\sum_{\lambda,\mu,\dots=1}^2|\psi^{\lambda\mu\dots}|^2\tag{57.1}\]')
line(254,r'\[\psi(\sigma)=\sqrt{\frac{(2s)!}{(s+\sigma)!(s-\sigma)!}}\,\psi\spinindices{s+\sigma}{s-\sigma}.\tag{57.2}\]')
edit(228,('rank 2s','rank $2s$'),('the 2s+1','the $2s+1$'),('belongs to a\n\nstate','belongs to a state'))
line(262,lambda s:s.replace('f_',r'\hat s_'))
line(264,r'''\[\left.\begin{aligned}
(\hat s_x\psi)\spinindices{s+\sigma}{s-\sigma}
 &=\tfrac12(s+\sigma)\psi\spinindices{s+\sigma-1}{s-\sigma+1}
 +\tfrac12(s-\sigma)\psi\spinindices{s+\sigma+1}{s-\sigma-1},\\[5pt]
(\hat s_y\psi)\spinindices{s+\sigma}{s-\sigma}
 &=-\tfrac12\ii(s+\sigma)\psi\spinindices{s+\sigma-1}{s-\sigma+1}
 +\tfrac12\ii(s-\sigma)\psi\spinindices{s+\sigma+1}{s-\sigma-1},\\[5pt]
(\hat s_z\psi)\spinindices{s+\sigma}{s-\sigma}
 &=\sigma\psi\spinindices{s+\sigma}{s-\sigma}.
\end{aligned}\right\}\tag{57.5}\]''')
line(276,r'\[\psi_{jm}=\sqrt{\frac{(2j)!}{(j+m)!(j-m)!}}\,\psi\spinindices{j+m}{j-m}.\tag{57.6}\]')
edit(230,(r'\delta_{\sigma\sigma}^s',r'\delta^\sigma{}_{\sigma_0}'),(r'\delta_{\sigma\sigma}',r'\delta_{\sigma\sigma_0}'),('operator $s_z$',r'operator $\hat s_z$'),('where $n$ is',r'where $\mathbf n$ is'),('Y_{1,+1}',r'Y_{1,\pm1}'),(r'n_z \pm in_y',r'n_x \pm \ii n_y'),(r'i \sqrt',r'\ii \sqrt'),('ia_z',r'\ii a_z'))
line(289,r'\[a_z=\ii\sqrt2\psi^{12},\quad a_x=\frac{\ii}{\sqrt2}(\psi^{22}-\psi^{11}),\quad a_y=\frac1{\sqrt2}(\psi^{11}+\psi^{22}).\tag{57.10}\]')
for n in (230,231):
 pages[n]=pages[n].replace('(a_z + ia_y)',r'(a_x+\ii a_y)').replace('(a_z - ia_y)',r'(a_x-\ii a_y)')
line(292,lambda s:s.replace(r'between $\psi_{\mu}^{\lambda}$ and $\psi_{\mu}^{\lambda}',r'between $\psi^\lambda{}_\mu$ and $\psi_\mu{}^\lambda'))
line(293,r'\[\psi^\lambda_\nu\phi^{\mu\nu}+\psi^\mu_\nu\phi^{\lambda\nu}\qquad\text{and}\qquad\sqrt2\,\mathbf a\times\mathbf b.\tag{57.12}\]')
edit(231,*[(r'\psi_{'+i+'}^2',r'\psi^{'+i+'}') for i in ['11','22','12']],(r'\mathbf{a}.\mathbf',r'\mathbf{a}\cdot\mathbf'),(r'$\theta$',r'$\hat{\bm\sigma}$'),(r'\sigma^{',r'\bm\sigma^{'))
line(315,r'\[\hat s_z\psi_x=-\ii\psi_y,\qquad\hat s_z\psi_y=\ii\psi_x,\qquad\hat s_z\psi_z=0.\]')
line(317,r'\[\hat s_i\psi_k=-\ii e_{ikl}\psi_l.\]')
edit(232,(r'\psi_z \pm',r'\psi_x \pm'),(r'\hat{\mathbf{s}}_z',r'\hat s_z'),(r'\hat{\mathbf{s}}^{',r'\hat s^{'),(r'vector function $\psi$',r'vector function $\bm\psi$'),(r'vector $\psi$',r'vector $\bm\psi$'),(r'$\psi = \e',r'$\bm\psi = \e'),(r'\delta\phi \cdot',r'\delta\phi\,'))


edit(228,(r'\tfrac{11\ldots}{#1}\,\tfrac{22\ldots}{#2}',r'{}^{\underbrace{11\ldots}_{#1}\,\underbrace{22\ldots}_{#2}}'))
edit(230,(r'\psi\spinindices{j+m}{j-m}',r'\psi_{\underbrace{11\ldots}_{j+m}\,\underbrace{22\ldots}_{j-m}}'))
edit(232,(r'\hat{\mathcal{U}}',r'\hat U'))
edit(233,(r'i \sin',r'\ii \sin'))
line(363,r"\[\psi_{jm}=\sum_{m'}D^{(j)}_{m'm}(\alpha,\beta,\gamma)\psi_{jm'}.\tag{58.7}\]")
edit(234,(r'\mathcal{U}',r'\hat U'),('and $\\psi_{jm}$','and $\\psi_{jm\'}$'),("j_z'","j_{z'}"),(r'D^{(j)} m \cdot m',"D^{(j)}_{m'm}"),(r'matrix} $D',r'matrix} $\hat D'))
line(372,r'''\[d^{(1/2)}_{m'm}=
\begin{array}{c|cc}
m'\backslash m & \tfrac12 &-\tfrac12\\\hline
\tfrac12 &\cos\tfrac12\beta&\sin\tfrac12\beta\\
-\tfrac12&-\sin\tfrac12\beta&\cos\tfrac12\beta
\end{array}\tag{58.8}\]''')
edit(235,(r'\gamma_j m',r'\frac12,m'),(r'{im_z}',r'{\ii m\alpha}'),(r"{im'\gamma}",r"{\ii m'\gamma}"),('P_{j-m}',"P_{j-m'}"))
pages[235]=movenote(movenote(pages[235],r'\hat{U}$.','Note that the matrix'),'being given by','The calculations are')
line(387,lambda s:s.replace("= d_{m'm}","= d_{mm'}"))
line(389,lambda s:s.replace('{-m, -m}',"{-m,-m'}"))
line(394,lambda s:s.replace("{m'm'}","{m'm''}").replace("{m''m''}","{m''m}").replace("{-m'm'}","{-m',m}"))
line(396,lambda s:s.replace("{m', -m'}","{m,-m'}"))
line(400,lambda s:s.replace("{m'm'}","{mm'}",1).replace("{m'm'}","{m'm}"))
line(406,r"\[\int D^{(j_1)*}_{m'_1m_1}(\alpha,\beta,\gamma)D^{(j_2)}_{m'_2m_2}(\alpha,\beta,\gamma)\frac{\dd\omega}{8\pi^2}=\frac1{2j_1+1}\delta_{j_1j_2}\delta_{m_1m_2}\delta_{m'_1m'_2},\tag{58.20}\]")
line(410,r"\[\int_0^\pi d_{m'm}^{(j_1)}(\beta)d_{m'm}^{(j_2)}(\beta)\cdot\tfrac12\sin\beta\,\dd\beta=\frac1{2j_1+1}\delta_{j_1j_2}.\tag{58.21}\]")
line(412,r'''\[d^{(1)}_{m'm}(\beta)=
\begin{array}{c|ccc}
m'\backslash m &1&0&-1\\\hline
1&\tfrac12(1+\cos\beta)&\tfrac1{\sqrt2}\sin\beta&\tfrac12(1-\cos\beta)\\[4pt]
0&-\tfrac1{\sqrt2}\sin\beta&\cos\beta&\tfrac1{\sqrt2}\sin\beta\\[4pt]
-1&\tfrac12(1-\cos\beta)&-\tfrac1{\sqrt2}\sin\beta&\tfrac12(1+\cos\beta)
\end{array}\tag{58.22}\]''')
edit(237,("m_z+m'",r"m\alpha+m'"))


edit(238,(r'spinor $\rho^\lambda$',r'spinor $\rho^\lambda{}_\mu$'))
for i in [448,449]:line(i,lambda s:s.replace(r'\psi^{1*} \bar{s}',r'\psi^{\lambda*}\hat s'))
for i in [450,451]:line(i,lambda s:s.replace(r'\bar{s}',r'\hat s'))
edit(239,(r'\pm is_y',r'\pm \ii s_y'),(r'\hat{\sigma}^\lambda_\mu \cdot \bar{s}',r'\hat{\bm\sigma}^\lambda{}_\mu \cdot \bar{\mathbf s}'),(r'vector $\bar{s}$',r'vector $\bar{\mathbf s}$'))
pages[240]=movenote(pages[240],r'which is therefore $4s(s+1)$.','When these quantities')
edit(240,(r'\dots\rho\sigma\dots}',r'\dots}{}_{\rho\sigma\dots}'),(r'\dots\lambda\mu\dots}',r'\dots}{}_{\lambda\mu\dots}'))
for n in (241,242):pages[n]=pages[n].replace('^{rev}',r'^{\mathrm{rev}}')
edit(242,(r'g_{\beta\mu\dots}',r'g_{\beta\mu}\dots'),(r'g^{\mu\beta\dots}',r'g^{\mu\beta}\dots'))
line(520,r'\[\psi^{\lambda\mu *}=\psi_{\lambda\mu}\]')


i=pages[234].index(r'\begin{figure}')
j=pages[234].index('complete transformation')
a=pages[234][i:j]
pages[234]=pages[234].replace(a,'')
pages[233]=pages[233].replace('It is evident that the angles',a+'It is evident that the angles')
for i in [235,237]:pages[i]=pages[i].replace(r'\begin{array}{c|',r'\renewcommand{\arraystretch}{1.55}\begin{array}{c|')
edit(228,(r'{}^{\underbrace{11\ldots}_{#1}\,\underbrace{22\ldots}_{#2}}',r'{}^{\underline{11\cdots}\;\underline{22\cdots}}_{\scriptstyle #1\,\;\scriptstyle #2}'))


edit(228,(r'{}^{\underline{11\cdots}\;\underline{22\cdots}}_{\scriptstyle #1\,\;\scriptstyle #2}',r'\genfrac{}{}{.35pt}{1}{11\cdots}{#1}\,\genfrac{}{}{.35pt}{1}{22\cdots}{#2}'))

save()
