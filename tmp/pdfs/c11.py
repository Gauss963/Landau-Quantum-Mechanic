from base import *

pages[323]=pages[323].split('$\\Lambda = L_1 + L_2$\n')[0]+r'''\[\begin{array}{ll}
\Lambda=L_1+L_2 & \text{twice}\\
\phantom{\Lambda={}}L_1+L_2-1 &\text{four times}\\
\hfill\vdots\hfill &\quad\vdots\\
\phantom{\Lambda={}}L_1-L_2 &2(2L_2+1)\text{ times}\\
\phantom{\Lambda={}}L_1-L_2-1 &2(2L_2+1)\text{ times}\\
\hfill\vdots\hfill &\quad\vdots\\
\phantom{\Lambda={}}1 &2(2L_2+1)\text{ times}\\
\phantom{\Lambda={}}0 &2L_2+1\text{ times}.
\end{array}\]
Remembering that all terms with $\Lambda\ne0$ are doubly degenerate, while those with $\Lambda=0$ are not degenerate, we find that there will be
\[\left.\begin{aligned}
1&\text{ term with }\Lambda=L_1+L_2,\\
2&\text{ terms with }\Lambda=L_1+L_2-1,\\
&\qquad\vdots\\
2L_2+1&\text{ terms with }\Lambda=L_1-L_2,\\
2L_2+1&\text{ terms with }\Lambda=L_1-L_2-1,\\
&\qquad\vdots\\
2L_2+1&\text{ terms with }\Lambda=0;
\end{aligned}\right\}\tag{80.1}\]
'''


splitmath(429,r'- a\xi')
line(590,lambda s:s.replace(r', & \langle',r', \\ \langle'))

edit(317,('In the theory',r'\lead{In} the theory'))
edit(318,(r'\Sigma^-$, and the latter by $\Sigma^+',r'\Sigma^+$, and the latter by $\Sigma^-'),(r'1\Sigma^-_g',r'1\Sigma^+_g'),('$O_2$',r'$\mathrm O_2$'),('$NO$',r'$\mathrm{NO}$'))
edit(319,('H_1^-',r'\mathrm H_2^+'),(r'= \delta r$. $\partial',r'= \delta r\,\partial'))
for n in [320,321,322]:
 page(n,lambda s:s.replace(r'\mathcal{V}_','V_').replace(r'\mathcal{V}',r'\hat V'))
edit(320,(r'\sqrt{[\frac{1}{2}',r'\sqrt{[\frac{1}{4}'))
edit(322,('n_z',r'n_\xi'),('n_y',r'n_\eta'))
edit(324,('putting $L$','putting $L_1$'))
edit(325,('(-1)^L P_1','(-1)^{L_1} P_1'),('(-1)^L P_2','(-1)^{L_2} P_2'),('molecule with different states','molecule with different atoms'),(r'N_{\mathbf{r}}','N_g'),('is odd, $N_g^+ = N_u^-','is odd, $N_u^+ = N_g^-'))
line(218,r'\[{}^1\Sigma^+_g,\quad{}^3\Sigma^+_u;\]')
line(220,r'\[{}^1\Sigma^+_g,\quad{}^3\Sigma^+_u,\quad{}^5\Sigma^+_g,\quad{}^7\Sigma^+_u;\]')
sing=r'2\,{}^1\Sigma_g^+,\ {}^1\Sigma_u^-,\ {}^1\Pi_g,\ {}^1\Pi_u,\ {}^1\Delta_g,'
trip=r'2\,{}^3\Sigma_u^+,\ {}^3\Sigma_g^-,\ {}^3\Pi_g,\ {}^3\Pi_u,\ {}^3\Delta_u'
line(222,r'\['+sing+r'\quad '+trip+r';\]')
line(224,r'\[\begin{gathered}'+sing+r'\quad '+trip.replace(r'\Pi_g,\ {}^3\Pi_u',r'\Pi_u,\ {}^3\Pi_g')+r',\\2\,{}^5\Sigma_g^+,\ {}^5\Sigma_u^-,\ {}^5\Pi_g,\ {}^5\Pi_u,\ {}^5\Delta_g.\end{gathered}\]')
line(232,r'\[{}^{1,3}\Sigma^+,\qquad{}^{1,3}\Pi;\]')
line(234,r'\[2\,{}^{1,3,5}\Sigma^+,\quad{}^{1,3,5}\Sigma^-,\quad 2\,{}^{1,3,5}\Pi,\quad{}^{1,3,5}\Delta.\]')
edit(326,('terms: $H_2$','terms:\n\n$H_2$'),('^1S$ state','^2S$ state'),('Cl_2$ molecule (atoms in the $^3P','Cl_2$ molecule (atoms in the $^2P'))
edit(327,('^3S$','^2S$'),(r'\Sigma^+_r',r'\Sigma^+_g'),(r"\Sigma^+_{r'}",r'\Sigma^+_u'))
for i in range(325,329):
 page(i,lambda s:re.sub(r'\$(H|O|NO|N|Cl|ClO|CO|HCl|CH)(_2|_4)?\$',r'$\\mathrm{\1}\2$',s))
edit(331,(r'\uparrow ',''),('U_0(R)','U_g(R)'),('U_w(R)','U_u(R)'),(r'\Sigma_0^+',r'\Sigma_g^+'))
pages[331]=movenote(pages[331],'The level','Here we').rstrip()+'\n'
edit(332,(r'\textsuperscript{2}$\Sigma_u^+',r'$^2\Sigma_u^+'),(r'\epsilon = 1/R',r'\mathcal E = 1/R'),('Re^{-',r'R\e^{-'),(' e^{-',r' \e^{-'),(r'\pi e}',r'\pi \e}'))
line(334,r'\[U_{g,u}(R)-E_0=\mp\frac{2}{\e}R\e^{-R}-\frac{9}{4R^4}.\tag{5}\]')
edit(333,(r'\cdot ','.'),('U_p(R)','U_g(R)'),('H_2^+',r'\mathrm H_2^+'))
edit(334,(r'(\overline{\mathbf{K} - \mathbf{L}})^2',r'\overline{(\mathbf{K} - \mathbf{L})^2}'),(r'\overline{\mathbf{L}}^2',r'\overline{\mathbf{L}^2}'),(r'have $\mathbf{L} =',r'have $\overline{\mathbf{L}} ='),(r'\mathbf{K} \cdot \Lambda',r'\mathbf{K}\,\Lambda'))
edit(335,('U_R(r)','U_K(r)'))
pages[336]=pages[336].split('\n$H_2$\n')[0].rstrip()+'\n'
edit(336,('E_{al}','E_{el}'),('i^k',r'\ii^K'),(r'D_{\Lambda M}',r'D_{\Lambda M}^{(K)}'),(r'\omega_v',r'\omega_e'),('few molecules:}',r'''few molecules:
\[\begin{array}{lrrr}
&\mathrm H_2&\mathrm N_2&\mathrm O_2\\
\hline
-U_e&4.7&7.5&5.2\\
\hbar\omega_e&0.54&0.29&0.20\\
10^3\times B_e&7.6&0.25&0.18
\end{array}\]}'''))
edit(337,('E = E_e +','E = E_{el} +'),('(g, r)',r'(q,\mathbf r)'),(r'\partial r$; $r$',r'\partial\mathbf r$; $\mathbf r$'))
for i in [337,338]:
 edit(i,(r'\hat{p}',r'\hat{\mathbf p}'))
edit(338,('H}_{al}','H}_{el}'),('(q, r)',r'(q,\mathbf r)'),('depend on $r$',r'depend on $\mathbf r$'),(r'\chi_n(\mathbf{R})',r'\chi_n(\mathbf{R})'))
line460=raw.splitlines()[459]
edit(338,(line460,line460.replace('_{nn}','_{nm}')))
edit(339,(r'$\sum \Sigma$',r'$\Sigma$'))
pages[339]=movenote(movenote(pages[339],'very small for these terms','A special case'),r'denoted by $\Sigma$','Not to be confused').rstrip()+'\n'
edit(340,(r'J > |\Omega|',r'J \geq |\Omega|'))
edit(340,(r'J \geq |\Omega|',r'J > |\Omega|'))
edit(341,(r'- \bar{\mathbf{S}})^2',r'- \mathbf{S})^2'),(r'2\mathbf{L} \cdot \mathbf{S}',r'2\overline{\mathbf{L} \cdot \mathbf{S}}'))
edit(342,('_*','_e'),(r'\uparrow J','J'))
pages[342]=movenote(pages[342],'value of the total angular momentum','In case')
edit(343,(r'\times \mathbf{K}',r'\times \hat{\mathbf{K}}'),(r'\Lambda \mathbf{K} \cdot \hat',r'\Lambda \hat{\mathbf K} \cdot \hat'))
line(568,r'''\[\begin{aligned}
\hat S_i\hat S_k\hat K_k\hat K_i
 &=\hat S_i\hat S_k\hat K_i\hat K_k+\ii\hat S_i\hat S_k e_{kil}\hat K_l\\
 &=(\mathbf S\cdot\mathbf K)^2-\tfrac12(\hat S_i\hat S_k-\hat S_k\hat S_i)\ii e_{ikl}\hat K_l\\
 &=(\mathbf S\cdot\mathbf K)^2+\tfrac12 e_{ikl}e_{ikm}\hat S_m\hat K_l\\
 &=(\mathbf S\cdot\mathbf K)^2+\mathbf S\cdot\mathbf K.
\end{aligned}\]''')
edit(344,(r'\gamma K \cdot \hat{S}',r'\gamma \hat{\mathbf K} \cdot \hat{\mathbf S}'),(r'-\frac{1}{2}\gamma',r'-\frac{1}{4}\gamma'),(r'splitting of a $^2\Sigma',r'splitting of a $^3\Sigma'),('vector $S$',r'vector $\mathbf S$'),(r'Since $\hat{S}$ commutes with $K$',r'Since $\hat{\mathbf S}$ commutes with $\hat{\mathbf K}$'),(r'S \cdot K',r'\mathbf S \cdot \mathbf K'))
for n in [562,564,566]:
 line(n,lambda s:s.replace('K_',r'\hat K_')) if n!=566 else edit(344,(r'\hat{S}_k K_i K_k = \hat{S}_i K_i \hat{S}_k K_k',r'\hat{S}_k \hat K_i \hat K_k = \hat{S}_i \hat K_i \hat{S}_k \hat K_k'))
line(578,r'''\[\begingroup\small\setlength{\arraycolsep}{3pt}
\begin{vmatrix}
B_e(J+\tfrac12)(J+\tfrac32)-A_e\Lambda/(2J+1)-E^{(1)} & A_e\sqrt{(J+\tfrac12)^2-\Lambda^2}/(2J+1)\\
A_e\sqrt{(J+\tfrac12)^2-\Lambda^2}/(2J+1)&B_e(J+\tfrac12)(J-\tfrac12)+A_e\Lambda/(2J+1)-E^{(1)}
\end{vmatrix}=0.\endgroup\]'''.replace(r'\[\begingroup\small',r'\begingroup\small\[').replace(r'\endgroup\]',r'\]\endgroup'))
edit(345,(r'- E_K = -\frac',r'- E_K = -\alpha_e\frac'),(r'\hat{\Gamma}',r'\hat V'),(r'\hat{\mathcal{V}}',r'\hat V'),(r'J_e \mathbf{n}',r'A_e \mathbf{n}'),(r"\hat{K}^2",r'\hat{\mathbf K}^2'),("K' J'","K' J"),(r'\pm \Lambda \sqrt',r'\pm \sqrt'),(r'\frac{1}{2} A_e^2',r'\frac{1}{4} A_e^2'),(r'constant $\frac{1}{2}B_e',r'constant $\frac{1}{4}B_e'))
edit(346,('E_1, E_3','E_2, E_3'),('E_{1,3}','E_{2,3}'),(r'\frac{1}{2}\alpha_e^2',r'\frac{1}{4}\alpha_e^2'))
edit(347,(r'N_{\sigma}','N_g'))
pages[347]=movenote(pages[347],r'possible values of $|\Omega|$','In adding')
pages[347]=movenote(pages[347],'into one of type $a$.','The correspondence')
edit(348,('two nuclei.\nWe retain',r'two nuclei.}\fn{We retain'),('the + and -','the $+$ and $-$'))
pages[348]=movenote(pages[348],'sign on inversion).','We retain')
edit(349,('^{K+}','^{K+1}'))
edit(350,(r'_\sigma','_g'))
pages[350]=movenote(movenote(pages[350],'when $I$ is odd.','Recalling'),'of the degeneracy','The degree').rstrip()+'\n'
for i in [351,352]:
 edit(i,(r'A_\zeta + i A_\eta',r'A_\xi + \ii A_\eta'),(r'A_\zeta - i A_\eta',r'A_\xi - \ii A_\eta'))
edit(351,(r'A_\zeta, A_\eta',r'A_\xi, A_\eta'),('| | A | |',r'\| A \|'))
edit(352,('| A |',r'\| A \|'),('= i ',r'= \ii '),(r'A_\zeta = A_\eta',r'A_\xi = A_\eta'))
edit(353,('= i',r'= \ii '),(r'A_\zeta$, $A_\eta$, $A_z',r'A_\xi$, $A_\eta$, $A_\zeta'))
line(718,lambda s:s.replace('| S |',r'\| S \|').replace(r'S_\zeta + iS',r'S_\xi + \ii S'))
for n in [722,724]:
 line(n,lambda s:s.replace('aligned','gathered').replace('| A |',r'\| A \|').replace("matrix} n' &","matrix} K &"))
for n in [354,355]:
 pages[n]=pages[n].replace(r'-\delta \dd M',r'-d\mathcal{E} M').replace(r'\dd','d')
edit(355,(r'\hat{\mathbf{R}}',r'\hat{\mathbf{K}}'),(')^*.',')^2.'))
edit(356,(r'L_{\epsilon} + i L_{n\'}'.replace("\\'","'"),r'L_\xi + \ii L_\eta'),(r'M_{\mathbf{K}}','M_K'),(r'\Lambda\mathbf{K}',r'\Lambda K'),(r'1,\mathbf{K}',r'1,K'),(r'2$\Lambda$th',r'$2\Lambda$th'))
edit(357,('A^3/','A^2/'),('J(1 + 1)','J(J + 1)'))
edit(358,(r'B^4/\epsilon^2',r'B^4/\epsilon^3'))
pages[358]=movenote(pages[358],'two isolated atoms as the unperturbed system','Here we neglect')
edit(361,(r'|\dd |',r'\|d\|'),('or $1/r^2','or $1/r^3'))
pages[362]=movenote(pages[362],r'according to \S{}52','Or else')
edit(364,('2} * V','2}^* V'),(r'\nu_r',r'\nu_f'),(r'\frac{1}{2} \pi',r'\frac{1}{4} \pi'),(r'\hat{J} \cdot \hat{L}',r'\hat{\mathbf{J}} \cdot \hat{\mathbf{L}}'))
for n in [364,365]:
 edit(n,('a_1}^r p_2','a_2}^r p_2'))
edit(365,(r'\frac{1}{2}\pi',r'\frac{1}{4}\pi'))
edit(366,('$H_0',r'$\hat H_0'),('$V$ which',r'$\hat V$ which'),(' + V$ we',r' + \hat V$ we'),('[1/2(U_',r'[\tfrac14(U_'))
edit(368,(r"\Psi' =",r'\Psi ='),(r't_0(\pm)',r't_0^{(\pm)}'),(r'\pm i',r'\pm \ii '))
line(961,lambda s:s.replace('t_1^*',r'\ii\tau_0').replace('t_v',r'\ii\tau_0'))
edit(369,(r'i \int_0^{t_1^*}',r'\ii \int_0^{\tau_0}'),(r't = i\tau',r't = \ii\tau'))
edit(370,('nuc',r'\mathrm{nuc}'),(r'\mathrm{nuc}lei','nuclei'),(r'\frac{1}{2}(E_1 - E_2)',r'\frac{1}{4}(E_1 - E_2)'),(r'\mathbf{a}_1','a_1'),('F_*','F_2'))
line(990,r'\[v = \sqrt{(2/\mu)(E - U - M^2/2\mu r_0^2)} = \sqrt{(2/\mu)(E - U - \rho^2 E/r_0^2)}.\]')
line(997,r'\[\sigma = \frac{4\sqrt{2\mu}\,\pi^2 V^2 r_0^2}{\hbar|F_2 - F_1|} \frac{\sqrt{E-U}}{E}.\]')
line(1001,lambda s:s.replace(r'\sqrt{2\pi^2 D^2}',r'\sqrt{2}\pi^2 D^2'))
line(1015,lambda s:s.replace('3/2','2/3').replace('4/2','4/3').replace('1/2','1/3'))
edit(371,('not plying','multiplying'),(r'\text{bac.1}',r'\mathrm{nuc},1'),(r'\text{bac.2}',r'\mathrm{nuc},2'))
edit(372,(r'\theta','g'),(r'c_2 \psi_u',r'c_2 \psi_2'),(r'\nu','v'),(r'v^2)^2',r'v^2t^2)'),(r'\int_0^\infty \frac{R',r'\int_\rho^\infty \frac{R'),(' e^{',r' \e^{'),('{e^{',r'{\e^{'),('{ev}',r'{\e v}'),(r'-i \int',r'-\ii \int'))
edit(361,('SOLUTION The answer',r'\solution The answer'))
save()
