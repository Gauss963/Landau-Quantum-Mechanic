from base import *

edit(42,(r'i/\hbar',r'\ii/\hbar'),(r'\hat{H}\Psi^*',r'\hat{H}^*\Psi^*'),(r'\tilde{\hat{H}}',r'\tilde{\hat{H}}^*'),(r'\hat{H} = \hat{H}',r'\hat{H}^+ = \hat{H}'))
edit(43,('derivative $f$',r'derivative $\dot f$'),('mean value $f$',r'mean value $\bar f$'),(r'\[f = f.',r'\[\overline{\dot f} = \dot{\bar f}.'),('operator $f$ corresponding to the quantity $f$',r'operator $\widehat{\dot f}$ corresponding to the quantity $\dot f$'))
line(30,r'\[\begin{aligned}\overline{\dot f}=\dot{\bar f}&=\frac{\dd}{\dd t}\int\Psi^*\hat f\Psi\,\dd q\\&=\int\Psi^*\frac{\partial\hat f}{\partial t}\Psi\,\dd q+\int\frac{\partial\Psi^*}{\partial t}\hat f\Psi\,\dd q+\int\Psi^*\hat f\frac{\partial\Psi}{\partial t}\,\dd q.\end{aligned}\]')
for k in (31,32,34,36):
 line(k,lambda s:re.sub(r'(?<![A-Za-z\\])f\b',r'\\hat f',s).replace(r'\[\hat f =',r'\[\overline{\dot f} ='))
line(37,lambda s:s.replace(r'f = \int \Psi^* f',r'\overline{\dot f} = \int \Psi^* \widehat{\dot f}'))
edit(44,(r'operator $\hat{f}$:',r'operator $\widehat{\dot f}$:'),(r'i(\hat{H}f - f\hat{H})',r'\ii(\hat H\hat f-\hat f\hat H)'),(r'i(f\hat{g} - \hat{g}f)',r'\ii(\hat f\hat g-\hat g\hat f)'),('$h$',r'$\hbar$'),('$h[',r'$\hbar['),(r'\[\hat{f} = \frac{\partial f}{\partial t} + \frac{i}{\hbar}(\hat{H}f - f\hat{H})',r'\[\widehat{\dot f} = \frac{\partial\hat f}{\partial t} + \frac{\ii}{\hbar}(\hat H\hat f-\hat f\hat H)'),(r'$\hat{f}$ reduces',r'$\widehat{\dot f}$ reduces'),(r'$\hat{f} = 0$',r'$\widehat{\dot f} = 0$'),(r'$\hat{f} = \hat{f} = 0$, that is, $\hat{f}$',r'$\overline{\dot f} = \dot{\bar f} = 0$, that is, $\bar f$'))
edit(45,(r'e^{-(i/\hbar)E_nt} \Psi_n(q)',r'\e^{-(\ii/\hbar)E_nt} \psi_n(q)'),(r'where $\Psi_n$ is',r'where $\psi_n$ is'),(r'\[f =',r'\[\bar f ='),(r'_n * f ',r'_n^* \hat f '))


edit(46,(r"\Psi'|",r'\Psi|'))
line(105,r'\[\overline{|\Psi|^2} = \sum_n \sum_m a_n a_m^* \overline{\e^{(\ii/\hbar)(E_m-E_n)t}}\,\psi_n \psi_m^* = \sum_n |a_n \psi_n(q)|^2,\]')
edit(47,(r'\int \int',r'\iint'),(r"\psi_{E'}(q)",r"\psi_{E'}^*(q)"),(r'e^{-(i/',r'\e^{-(\ii/'),(r'e^{(i/',r'\e^{(\ii/'),('time.}Thus','time.} Thus'),(r'\[f =',r'\[\bar f ='),(r'\Psi_n^* f',r'\Psi_n^* \hat f'))
line(128,r'\[\overline{\dot f}=\dot{\bar f}=\sum_m\sum_n a_n^*a_m\dot f_{nm}(t).\tag{11.6}\]')
line(136,r'\[(f^*)_{nm} = \int \psi_n^* \hat f^+ \psi_m \dd q = \int \psi_n^* \tilde{\hat f}^* \psi_m \dd q = \int \psi_m \hat f^* \psi_n^* \dd q\]')
edit(48,('operator $f$',r'operator $\hat f$'),(r'\psi_n^* f',r'\psi_n^* \hat f'),(r'derivative $f$',r'derivative $\dot f$'),('elements of $f$\n',r'elements of $\dot f$'+'\n'),(r'\[f_{nm}(t) = \ii',r'\[\dot f_{nm}(t) = \ii'),(r'\[(f)_{nm}',r'\[(\dot f)_{nm}'),(r'(i/\hbar)',r'(\ii/\hbar)'))


edit(49,("the 'multiplication rule'",'the '+chr(96)*2+"multiplication rule''"),(r'f\psi',r'\hat f\psi'),(r'f\hat{g}',r'\hat f\hat{g}'),(r'f(\hat',r'\hat f(\hat'),(r'f \sum_k',r'\hat f \sum_k'),(r'$f\Psi =',r'$\hat f\Psi ='))
edit(50,(r'\psi_m \dd q = 1',r'\psi_n \dd q = 1'),('operator $f$',r'operator $\hat f$'),(r'\hat{f} = \sum c_n',r'\bar f = \sum_n\sum_m c_n'),(r'f_{cn}',r'f c_n'),(r'f_{\delta nm}',r'f\delta_{nm}'),(r'equation $f \psi_n',r'equation $\hat f \psi_n'),(r'\psi_n^* f \psi_m',r'\psi_n^* \hat f \psi_m'))
edit(51,(r'$f$ and $\hat',r'$\hat f$ and $\hat'),(r'$f\hat{g} = \hat{g}f',r'$\hat f\hat{g} = \hat{g}\hat f'),('operator $f$',r'operator $\hat f$'),('f_{mn} g_{mn}','f_{mm} g_{mn}'),(r'\dot{H}',r'\hat H'))
line(213,r"\[\int \psi_m^{\prime *}\psi_n'\dd q = \delta_{mn},\]")
line(215,r'\[\int (\hat S\psi_n)\hat S^*\psi_m^* \dd q = \int \psi_m^* \tilde{\hat S}^*\hat S\psi_n\dd q=\delta_{mn}.\]')
line(217,r'\[\tilde{\hat S}^*\equiv \hat S^+=\hat S^{-1},\tag{12.3}\]')
edit(52,(r'\psi_{n_i} *',r'\psi_{n_i}^*'),(r"\psi_{n'}",r"\psi_n'"),('n = i,','n = 1,'),(r'= S \psi_n',r'= \hat S \psi_n'),('operator $S$',r'operator $\hat S$'),('S * S =',r'\tilde{\hat S}^*\hat S ='))
line(226,r'''\[\begin{aligned}
\int\psi_m^{\prime *}\hat f\psi_n'\dd q
&= \int(\hat S^*\psi_m^*)(\hat f\hat S\psi_n)\dd q\\
&= \int\psi_m^*\tilde{\hat S}^*\hat f\hat S\psi_n\dd q\\
&= \int\psi_m^*\hat S^{-1}\hat f\hat S\psi_n\dd q.
\end{aligned}\]''')
line(228,r"\[\hat f' = \hat S^{-1}\hat f\hat S\tag{12.7}\]")
edit(53,(r'\mathcal{S}',r'\hat S'),(r'} * S',r'}^* S'),(r'} * \psi',r'}^* \psi'),('operator $f$',r'operator $\hat f$'),(r'\{f, g\}',r'\{\hat f,\hat g\}'),(r'\dot{\epsilon}',r'\hat c'),('operators $f$ and $g$',r'operators $\hat f$ and $\hat g$'),(r"\{f', g'\}",r"\{\hat f',\hat g'\}"),(r'\text{tr } f',r'\tr\hat f'),(r'\text{sp } f',r'\operatorname{sp}\hat f'),(r'\text{tr}(fg) = \text{tr}(gf)',r'\tr(\hat f\hat g)=\tr(\hat g\hat f)'))


edit(53,(r'\tr\hat f',r'\tr f'),(r'\operatorname{sp}\hat f',r'\operatorname{sp} f'),(r'\tr(\hat f\hat g)=\tr(\hat g\hat f)',r'\tr(fg)=\tr(gf)'))
line(250,r"\[\hat f' = \hat S^{-1}\hat f\hat S = \hat f + \{\hat f,\ii\hat R\} + \tfrac12\{\{\hat f,\ii\hat R\},\ii\hat R\}+\dots\tag{12.14}\]")
line(256,r'\[\bar f(t) = \int \Psi^*(q,t)\hat f\Psi(q,t)\dd q.\tag{13.1}\]')
edit(54,(r'\psi_i^*',r'\psi_l^*'),(r'\delta_{ki}',r'\delta_{kl}'),(r'\[S',r'\[\hat S'),(r'= S^{-1}.',r'= \hat S^{-1}.'))
edit(55,(r'(i/\hbar)',r'(\ii/\hbar)'),(r'-i(\hbar/E_n)t',r'-(\ii/\hbar)E_n t'),(r'\[f(t) = \hat{S}^{-1}f',r'\[\hat f(t) = \hat{S}^{-1}\hat f'),(r'\[f(t) = \int',r'\[\bar f(t) = \int'),(r'0)f(t)',r'0)\hat f(t)'),(r'operators $f$',r'operators $\hat f$'),('operator $f$ corresponding to the physical quantity $f$',r'operator $\widehat{\dot f}$ corresponding to the physical quantity $\dot f$'))
line(279,lambda s:s.replace('f(t)',r'\hat f(t)'))


edit(56,(r'\[f =',r'\[\bar f ='),(r', x) f \Psi',r', x) \hat f \Psi'),('mean value $f$',r'mean value $\bar f$'),(r'[f \rho',r'[\hat f \rho'),('Here $f$ acts',r'Here $\hat f$ acts'))
edit(57,(r"\Psi'(x, t)\Psi'^*",r"\Psi(x, t)\Psi^*"),(r"Let $\Psi'_n",r"Let $\Psi_n"),(r"\Psi'_n",r"\Psi_n^*"),(r"\Psi'_m",r"\Psi_m"),(r"\e^{i(\hbar x E_n - E_m)t}",r"\e^{(\ii/\hbar)(E_n-E_m)t}"),(r'\[f =',r'\[\bar f ='),(r't) f \Psi_m',r't) \hat f \Psi_m'))
edit(59,(r'(\sum_a \nabla_a)',r'\Bigl(\sum_a \nabla_a\Bigr)'),(r'(i/\hbar)',r'(\ii/\hbar)'))


line(374,lambda s:s.replace(r'\hat{\mathbf{p}}_z',r'\hat p_x'))
line(378,r'\[\hat p_x\hat p_y-\hat p_y\hat p_x=0,\quad \hat p_x\hat p_z-\hat p_z\hat p_x=0,\quad \hat p_y\hat p_z-\hat p_z\hat p_y=0.\tag{15.3}\]')
edit(59,(r'\hat{\mathbf{p}}_',r'\hat p_'))
edit(60,(r'\hat{\mathbf{p}}_z, \hat{\mathbf{p}}_v, \hat{\mathbf{p}}_z',r'\hat p_x,\hat p_y,\hat p_z'),(r'\e^{i/\hbar',r'\e^{(\ii/\hbar)'),(r'\psi^* \cdot \psi \,',r"\psi_{\mathbf{p}'}^*\psi_{\mathbf p}\,"),(r"\psi_{\mathbf{p}'} \cdot \psi",r"\psi_{\mathbf{p}'}^*\psi"))
pages[60]=movenote(pages[60],r"\delta(\mathbf{p}' - \mathbf{p})$.","The three-dimensional")
edit(61,(r'\e^{i(x-a)}',r'\e^{\ii\xi(x-a)}'),(r'\e^{i\epsilon t}',r'\e^{\ii\alpha\xi}'),(r'e^{(i/\hbar)',r'\e^{(\ii/\hbar)'),(r'e^{-(i/\hbar)',r'\e^{-(\ii/\hbar)'))


edit(62,(r'\e^{ik \cdot \mathbf{p}/\hbar}',r'\e^{(\ii/\hbar)\mathbf p\cdot\mathbf r}'),(r'\e^{ik \cdot \hat{\mathbf{p}}}',r'\e^{(\ii/\hbar)\mathbf a\cdot\hat{\mathbf p}}'),(r'\hat{p}_z y',r'\hat{p}_x y'),(r'y \hat{p}_z',r'y \hat{p}_x'),(r'\hat{p}_z z',r'\hat{p}_x z'),(r'z \hat{p}_z',r'z \hat{p}_x'),(r'\int \int',r'\iint'))
edit(63,(r'i(\frac{1}{\hbar})',r'(\ii/\hbar)'),(r'\mathbf{p}_0 \cdot \mathbf{p}',r'\mathbf{p}_0-\mathbf{p}'))
for k in (458,459,462):
 line(k,lambda s:s.replace('p_x','p_TEMP').replace('p_z','p_x').replace('p_TEMP','p_z').replace('p_{0z}','p_{0x}').replace(r'\leq 1',r'\lesssim 1'))
line(465,r'\[\delta x = \sqrt{\overline{(x-\bar x)^2}},\qquad\delta p_x = \sqrt{\overline{(p_x-\bar p_x)^2}},\]')
edit(65,(r'(2\pi)^{1/4}',r'(2\pi)^{1/4}\sqrt{\delta x}'),(r'e^{-(i/\hbar)',r'\e^{-(\ii/\hbar)'),(r'f\hat{g} - \hat{g}f',r'\hat f\hat g-\hat g\hat f'),(r'\hbar c,',r'\hbar\hat c,'),('where $c$ is the operator',r'where $\hat c$ is the operator'),('the operator $c$',r'the operator $\hat c$'))
edit(66,('operator ($g$)',r'operator ($\hat g$)'))

save()
