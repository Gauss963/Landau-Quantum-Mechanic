from base import *
edit(24,(r'\e^{ix}',r'\e^{\ii x}'))
edit(27,('mean value} $f$',r'mean value} $\bar f$'),('define $f$ as',r'define $\bar f$ as'),('write $f$',r'write $\bar f$'),('mean value $f$',r'mean value $\bar f$'),(r'\[f =',r'\[\bar f ='),('by $f$ and define',r'by $\hat f$ and define'),('operator $f$',r'operator $\hat f$'),('define $f$ in',r'define $\hat f$ in'),('that $f$ is an integral',r'that $\hat f$ is an integral'),(r'f\Psi',r'\hat f\Psi'),(r'f(',r'\hat f('))
edit(28,(r'f^*\Psi',r'\hat f\Psi'),(r'operator $f$',r'operator $\hat f$'),(r'\Psi^*(f\Psi)',r'\Psi^*(\hat f\Psi)'),(r'\Psi(\hat f\Psi^*)',r'\Psi(\hat f^*\Psi^*)'),(r'where $f^*$',r'where $\hat f^*$'),(r'conjugate of $f$. This',r'conjugate of $\hat f$. This'),(r'f^\dagger',r'\tilde{\hat f}'),(r'\Phi(f\Psi)',r'\Phi(\hat f\Psi)'),(r'\[f = f^*.',r'\[\tilde{\hat f} = \hat f^*.'),(r'$f^+$',r'$\hat f^+$'),(r'$f\psi',r'$\hat f\psi'),(r'operator $f^*$',r'operator $\hat f^*$'),(r'$f^*\psi',r'$\hat f^*\psi'))
pages[28]=movenote(pages[28],r'conjugate of $\hat f$.','By definition')
pages[28]=movenote(pages[28],r'\emph{Hermitian}.','For a linear').rstrip()+'\n'
edit(29,('operator $f^*$',r'operator $\hat f^*$'),(r'\Psi^* f + \Psi',r'\Psi^* \hat f^+ \Psi'),(r'\Psi^* f \Psi',r'\Psi^* \hat f \Psi'),(r'\Psi^* f^* \Psi^*',r'\Psi \hat f^* \Psi^*'),(r'\tilde{f}',r'\tilde{\hat f}'),(r'f^-',r'\hat f^+'),(r'$f^+$',r'$\hat f^+$'),(r'same as $f^*$',r'same as $\hat f^*$'),(r'\[f =',r'\[\hat f ='),(r'\[f\Psi',r'\[\hat f\Psi'),(r'\quad f\Psi',r'\quad \hat f\Psi'),(r'second by $\Psi_n^*',r'second by $\Psi_n'),(r'\Psi_m^* f \Psi_n - \Psi_n^* f^*',r'\Psi_m^* \hat f \Psi_n - \Psi_n \hat f^*'),(r'Since $f^*',r'Since $\hat f^*'))

edit(30,(r'$f, \hat',r'$\hat f, \hat'),(r'\[f\Psi',r'\[\hat f\Psi'),(r'$f$ and $\hat',r'$\hat f$ and $\hat'),(r'$f+\hat',r'$\hat f+\hat'),(r'= \overline{f+g}',r'= \bar f+\bar g'),(r'= f+\hat{g}',r'= \bar f+\bar g'))
line(209,r'\[\hat f\hat g\Psi_n = \hat f(\hat g\Psi_n) = \hat f g_n\Psi_n = g_n\hat f\Psi_n = g_nf_n\Psi_n\]')
line(216,lambda l:l.replace('$f',r'$\hat f').replace(r'\phi(f)',r'\phi(\hat f)').replace(r'same function $\phi(\hat f)',r'same function $\phi(f)'))
line(218,lambda l:l.replace('ff',r'f\hat f').replace('$f',r'$\hat f').replace('}f =',r'}\hat f =').replace('= f',r'= \hat f'))
edit(31,(r'$f$ and $\hat',r'$\hat f$ and $\hat'),(r'operator $f$ on',r'operator $\hat f$ on'),(r'f\hat{g}',r'\hat f\hat{g}'),(r'\hat{g}f',r'\hat{g}\hat f'),(r'\Psi f',r'\Psi \hat f'),(r'(f\Psi)',r'(\tilde{\hat f}\Psi)'),(r'operator $f$ acts',r'operator $\tilde{\hat f}$ acts'),(r'$f\Psi$',r'$\tilde{\hat f}\Psi$'))
line(228,r'\[\widetilde{\hat f\hat g}=\tilde{\hat g}\tilde{\hat f},\tag{4.4}\]')
p,q=pages[32].split(r'\section{')
p=p.replace(r'\hat{g}^f',r'\hat{g}\hat f').replace(r'\hat{g}^T',r'\tilde{\hat g}\tilde{\hat f}').replace(r'\hat{f}^T',r'\tilde{\hat f}').replace(r'$i$',r'$\ii$').replace(r'\[i(',r'\[\ii(')
p=re.sub(r'(?<![a-zA-Z\\])f(?= \\hat|\$|, |\^\+| \\\{)',r'\\hat f',p).replace(r', h\}',r', \hat h\}')
pages[32]=p+r'\section{'+q
edit(33,(r'\int a_f (',r"\int a_{f'} \left("),(r'\dd q) \dd',r'\dd q\right) \dd'),(r'\Psi_f \Psi_f^*',r"\Psi_{f'} \Psi_f^*"),(r'arbitrary $a_f$',r"arbitrary $a_{f'}$"),('coefficient of $a_f$','coefficient of $a_{f\'}$'))
edit(34,(r'a_f \dd',r"a_{f'} \dd"),(r"(\int \Psi_f^*",r"\left(\int \Psi_f^*"),(r'\dd f) \dd',r'\dd f\right) \dd'))
edit(35,(r'\Psi_{\phi(f)} \Psi',r"\Psi_{\phi(f')} \Psi"),('in the f representation','in the $f$ representation'))

edit(32,(r'\hat \hat f',r'\hat f'))
edit(36,(r'a_r \Psi_r',r'a_f \Psi_f'))
edit(37,(r'ae^{\ii',r'a\e^{\ii'),(r'ae^{iS',r'a\e^{\ii S'),('action S}', 'action $S$}'))
edit(40,(r"\Psi'(q)",r'\Psi(q)'),(r"\Psi_n'(q)",r'\Psi_n(q)'))

save()
