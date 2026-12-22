from base import *

line(132,lambda s:s.replace(' + [J',r'\\ &{}+ [J').replace(r' - \\ -',' -').replace('aligned} (','aligned} &('))
line(348,lambda s:s.replace(r'\[H',r'\[\begin{gathered}\hat H').replace(r' + \frac{1}{2} \iint',r'\\ {}+ \frac{1}{2} \iint').replace(r"\hat{\psi}^+(\xi') \psi^+",r"\hat{\psi}^+(\xi) \hat{\psi}^+").replace(r'\tag',r'\end{gathered}\tag'))


edit(244,('In classical mechanics,',r'\lead{In} classical mechanics,'),(r'$e^{2i',r'$\e^{2\ii '))
edit(246,(r'\psi_{N_1N_2}\dots',r'\psi_{N_1N_2\dots}'),(r'\Sigma ',r'\sum '))
edit(247,(r'\psi_{N_1N_2} \dots',r'\psi_{N_1N_2\dots}'))
pages[248]=movenote(pages[248],'factor can only be','When there is degeneracy')
line(86,r'\[\chi\tfrac{\lambda\mu\ldots}{2s}\;\tfrac{\rho\sigma\ldots}{2s},\]')
edit(249,('rank 4:', 'rank $4s$:'),('2$s$','$2s$'),('2$S$','$2S$'),('factor $(-1)^s','factor $(-1)^S'))


line(116,r'\[J\sim\e^{-(\kappa_1+\kappa_2)R},\qquad\kappa_1=\sqrt{2m|E_1|}/\hbar,\qquad\kappa_2=\sqrt{2m|E_2|}/\hbar,\]')
edit(250,(r'\mathcal{V}',r'\hat V'),(r'\hbar_',r'\hat{\mathbf s}_'),('$x$-component','$z$-component'))
edit(251,('*Be',r'$^8\mathrm{Be}$'))
pages[253]=movenote(pages[253],'project beyond the other rows.','It would be possible')


def young(name,num=''):
 return r'\[\vcenter{\hbox{\input{figures/young-'+name+'}}}'+(r'\tag{'+num+'}' if num else '')+r'\]'
pages[256]=movenote(pages[256],'height $2s + 1$.','For example, the two diagrams')
edit(256,('The continuous and broken',young('complement')+'\nThe continuous and broken'))
line(234,lambda s:s.replace('2s-s','2s-S')+'\n'+young('two','1'))
line(236,lambda s:s+'\n'+young('add-three'))
edit(258,('\n(2)\n','\n'+young('three','2')+'\n'))
line(245,lambda s:s.replace('Y-ung','Young')+'\n'+young('add-four'))
line(247,lambda s:s+'\n'+young('four'))
edit(259,(r'f^{(1)_a}',r'\hat f^{(1)}_a'))
edit(260,(r'f^{(1)}_a',r'\hat f^{(1)}_a'),('p_y','p_N'),('| F^{(1)}',r'| \hat F^{(1)}'),(') f^{(1)}',r') \hat f^{(1)}'),(r'\sqrt{|N_1',r'\sqrt{N_i}\,|N_1'),(r'\rangle}.\tag{64.5}',r'\rangle.\tag{64.5}'))
edit(261,(r'\hat{a}_i |N_1',r'\hat{a}_i^+ |N_1'),(r'\hat{f}^',r'\hat F^'),(r'f^{(2)}_{ab}',r'\hat f^{(2)}_{ab}'))


for i in [316,320]:line(i,lambda s:s.replace(r'\hat{a}_k^+',r'\hat{a}_k',1))
line(322,r'\[\hat H=\sum_i\varepsilon_i\hat a_i^+\hat a_i;\]')
edit(262,(r' f^{(2)} \psi_i',r' \hat f^{(2)} \psi_l'),(r'\sum f^{(3)}',r'\sum \hat f^{(3)}'))
edit(263,(r'\delta_{xyz}',r'\delta_{\sigma\sigma_0}'))
line(352,r'\[\hat N=\sum_i\hat a_i^+\hat a_i.\]')
line(369,r'\[\langle1_i,0_k|F^{(1)}|0_i,1_k\rangle=f^{(1)}_{ik}(-1)^{\Sigma(i+1,k-1)},\tag{65.2}\]')
line(373,r'\[\overline{F^{(1)}}=\sum_i f^{(1)}_{ii}N_i.\tag{65.3}\]')
line(375,r'\[\langle0_i|a_i|1_i\rangle=\langle1_i|a_i^+|0_i\rangle=(-1)^{\Sigma(1,i-1)}.\tag{65.4}\]')
line(377,r'''\[\begin{aligned}
\langle1_i,0_k|a_i^+a_k|0_i,1_k\rangle&=\langle1_i,0_k|a_i^+|0_i,0_k\rangle\langle0_i,0_k|a_k|0_i,1_k\rangle\\
&=(-1)^{\Sigma(1,i-1)}(-1)^{\Sigma(1,i-1)+\Sigma(i+1,k-1)},
\end{aligned}\]''')
line(379,r'\[\langle1_i,0_k|a_i^+a_k|0_i,1_k\rangle=(-1)^{\Sigma(i+1,k-1)}.\tag{65.5}\]')
edit(265,(r'\Sigma f^{(1)} a',r'\sum_a\hat f^{(1)}_a'),(r'$h^{(1)}$',r'$\hat F^{(1)}$'),(r'\hat{a}_i + \hat{a}_i',r'\hat a_i^+\hat a_i'))
edit(266,(r'\sum(',r'\Sigma('))

save()
