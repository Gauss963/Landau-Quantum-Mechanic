from base import *

line(192,lambda s:s.replace(r'\begin',r'\left.\begin',1).replace(r'\quad \left. \begin{array}{l} ',''))

edit(492,('origin.\nFirst used',r'origin.}\fn{First used'),(', $||$ is',', is'),(r'vector $\tau$',r'vector $\bm{\tau}$'),(r'\Sigma',r'\sum'))
pages[492]=movenote(movenote(pages[492],r'\emph{isospin},','First used'),'to the neutron.','The opposite assignment')
line(42,lambda s:s.replace(r'\hat{\tau}$',r'\hat{\bm{\tau}}$').replace(r'\hat{\sigma}',r'\hat{\mathbf s}').replace(r'\hat{\tau}_\zeta',r'\hat{\tau}_\xi',1).replace('s}_z','s}_x',1))
line(58,lambda s:s.replace(r'\frac{1}{2}',r'\frac{3}{4}').replace(r'\tau_',r'\bm{\tau}_'))
edit(494,(r'\hat{\tau}_1',r'\hat{\bm{\tau}}_1'),(r'\hat{\tau}_2',r'\hat{\bm{\tau}}_2'),(r'\hat{T}',r'\hat{\mathbf T}'))
for n in (61,67):
 line(n,lambda s:s.replace('f_',r'\hat f_').replace(r'\dot{\tau}',r'\hat{\tau}').replace(r'\[F',r'\[\hat F').replace(r'\Sigma',r'\sum'))
edit(495,(r'\mathbf{mr}',r'm\mathbf{r}'),(r'\Sigma',r'\sum'),(r'product $\mathbf{n}, \mathbf{s}',r'product $\mathbf{n}\cdot\mathbf{s}'))
line(96,lambda s:s.replace(r'\frac{1}{2}',r'\frac{3}{4}',1).replace(r'\frac{1}{2}',r'\frac{1}{4}'))
line(97,lambda s:s.replace(r'- \frac{1}{2}',r'- \frac{3}{2}',1))
edit(496,(r'\mathbf{s}_{1.\mathbf{s}_2}',r'\mathbf{s}_1\cdot\mathbf{s}_2'),(r'_1)$ ($\mathbf{n}',r'_1)(\mathbf{n}'),(r'.\mathbf',r'\cdot\mathbf'),(r'.\hat',r'\cdot\hat'),(r'\dot{U}',r'\hat{U}'))
exec((root/'blocks.py').read_text())
edit(497,(r'\hat{S}.n',r'\hat{\mathbf S}\cdot\mathbf n'))
block(497,111,115,r'''\[\begin{aligned}
\text{for }T=1:\quad &{}^3P_0^-, {}^3P_1^-, ({}^3P_2+{}^3F_2)^-, {}^3F_3^-,\dots;\\
&{}^1S_0^+,{}^1D_2^+,{}^1G_4^+,\dots;\\[4pt]
\text{for }T=0:\quad &({}^3S_1+{}^3D_1)^+,{}^3D_2^+,({}^3D_3+{}^3G_3)^+,\dots;\\
&{}^1P_1^-,{}^1F_3^-,\dots
\end{aligned}\]''')
edit(498,('A.A^',r'A\cdot A^'))
line(140,lambda s:re.sub(r'\\frac\{1\}\{2\}U',r'\\tfrac34 U',s,count=4).replace(r'\frac{1}{2}U',r'\tfrac14 U').replace(r'+ \\',r'\\').replace(r'\hat{S}.n',r'\hat{\mathbf S}\cdot\mathbf n'))
line(147,lambda s:s.replace(r'respectively $\frac{1}{2}$ and $\frac{1}{2}$',r'respectively $\tfrac14$ and $\tfrac34$'))
for i in (148,150):line(i,lambda s:s.replace(r'\frac{1}{2}',r'\tfrac14 ',1).replace(r'\frac{1}{2}',r'\tfrac34 '))
line(151,lambda s:s.split('is $')[0]+r'is $\tfrac34\cdot\tfrac34$, that for $T=1$, $S=0$ is $\tfrac34\cdot\tfrac14$, and so on. Hence we find the condition')
line(153,lambda s:s.replace(r'$T = 0$ is $\frac{1}{2}',r'$T = 0$ is $\tfrac14').replace(r'$\frac{1}{2}$, $\frac{1}{2} = \frac{1}{2}$',r'$\tfrac14\cdot\tfrac12=\tfrac18$').replace(r'remaining $\frac{1}{2}',r'remaining $\tfrac58'))
line(154,r'\[\tfrac18(U_{00}+U_{01}+U_{10})+\tfrac58 U_{11}>0.\tag{5}\]')
edit(500,(r'\mathbf{m}_p','m_p'),(r'\Sigma',r'\sum'))
edit(501,(r'\mathcal{V}_{sl}',r'\hat V_{sl}'),(r'\hat{s}',r'\hat{\mathbf s}'))
edit(502,('1s_1$, $1p_1$, $1p_1','1s_{1/2}$, $1p_{1/2}$, $1p_{3/2}'))
save()
