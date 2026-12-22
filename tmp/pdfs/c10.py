from base import *

line(20,r'''\[\begin{array}{r*{12}{c}}
L={}&0&1&2&3&4&5&6&7&8&9&10&\dots\\
&S&P&D&F&G&H&I&K&L&M&N&\dots
\end{array}\]
Above and to the left of this letter is placed the number $2S+1$, called the \emph{multiplicity} of the term (though it must be borne in mind that this number is the number of fine-structure components of the level only when $L\ge S$).\fn{The levels with $2S+1=1,2,3,\dots$ are called \emph{singlet}, \emph{doublet}, \emph{triplet}, etc., levels.} Below and to the right of the letter is placed the value of the total angular momentum $J$. Thus the symbols $^2P_{1/2}$, $^2P_{3/2}$ denote levels with $L=1$, $S=\tfrac12$, $J=\tfrac12$ and $\tfrac32$.

\section{Electron states in the atom}

An atom with more than one electron is a complex system of mutually interacting electrons moving in the field of the nucleus. For such a system we can, strictly speaking, consider only states of the system as a whole. Nevertheless, it is found that we can, with fair accuracy, introduce the idea of the states of the individual electrons in the atom, as being the stationary states of the motion of each electron in some effective centrally symmetric field due to the nucleus and to all the other electrons. These fields are in general different for different electrons in the atom, and they must all be defined simultaneously, since each of them depends on the states of all the other electrons. Such a field is said to be \emph{self-consistent}.

Since the self-consistent field is centrally symmetric, each state of the electron is characterized by a definite value of its orbital angular momentum $l$. The states of an individual electron with a given $l$ are numbered (in order of increasing energy) by the \emph{principal quantum number} $n$, which takes the values $n=l+1,l+2,\dots$; this choice of the order of numbering is made in''')
edit(271,('$p^4$, $d^{10}$','$p^6$, $d^{10}$'))
pages[272]=r'''% Source PDF 272
\origpage{255}%
\begin{table}[htbp]
\centering
\caption{Possible terms for configurations of equivalent electrons}\label{tab:1}
\renewcommand{\arraystretch}{1.23}
\setlength{\tabcolsep}{13pt}
\begin{tabular}{@{}clll@{}}
\toprule
$p,p^5$ & $^2P$ &&\\
$p^2,p^4$ & $^1SD$ & $^3P$ &\\
$p^3$ & $^2PD$ & $^4S$ &\\
\midrule
$d,d^9$ & $^2D$ &&\\
$d^2,d^8$ & $^1SDG$ & $^3PF$ &\\
$d^3,d^7$ & $^2P\underset{2}DFGH$ & $^4PF$ &\\[4pt]
$d^4,d^6$ & $^1\underset{2}S\underset{2}DF\underset{2}GI$ & $^3\underset{2}PD\underset{2}FGH$ & $^5D$\\[4pt]
$d^5$ & $^2SP\underset{3}D\underset{2}F\underset{2}GHI$ & $^4PDFG$ & $^6S$\\
\bottomrule
\end{tabular}
\end{table}
example, let there be four $d$ electrons outside the closed shells in an atom. The magnetic quantum number of the $d$ electron can take five values: $0,\pm1,\pm2$. Hence all four electrons can have the same spin component $\sigma=\tfrac12$, and the maximum possible total spin is $S=2$. We must then assign to the electrons different values of $m$ so as to give the maximum value of $M_L=\sum m$, namely $2,1,0,-1$, $M_L=2$. This means that the maximum value of $L$ for $S=2$ is also 2, and the term is $^5D$.

\par\medskip\centerline{\scshape Problem}\par\nobreak\smallskip
Find the orbital wave functions of the possible states of a system of three equivalent $p$ electrons.

\solution In the states $^4S$ the spin projections $\sigma$ of all the electrons are the same, and the values of $m$ are therefore different. The wave function is given by a determinant of the form (61.5) composed of the functions $\psi_0,\psi_1,\psi_{-1}$ (where the suffix shows the value of $m$).

For the $^2D$ term we consider the state with the maximum possible value $M_L=2$. Two of the components $m$ will be 1 and the other 0. Let electrons 2 and 3 have $\sigma=+\tfrac12$ and electron 1 have $\sigma=-\tfrac12$ (corresponding to total spin $S=\tfrac12$). The orbital wave function having the required symmetry is
\[\psi=\frac1{\sqrt2}\psi_1(1)[\psi_0(2)\psi_1(3)-\psi_0(3)\psi_1(2)],\]
the argument of each function $\psi$ being the number of the electron to which it refers.

For the $^2P$ term we consider the state with $M_L=1$ and the same values of the electron spin components as previously. This state can be obtained with two different sets of values of $m$, so that the orbital wave function is given by the linear combination
\[\begin{gathered}
\psi=a\psi_{-111}+b\psi_{100},\\
\psi_{-111}=\psi_1(1)[\psi_{-1}(2)\psi_1(3)-\psi_{-1}(3)\psi_1(2)],\\
\psi_{100}=\psi_0(1)[\psi_1(2)\psi_0(3)-\psi_1(3)\psi_0(2)].
\end{gathered}\]
To determine the coefficients, we apply the condition
\[L_+\psi=(l_+^{(1)}+l_+^{(2)}+l_+^{(3)})\psi=0,\]
which must be satisfied by the wave function with $M_L=L$ (see (27.8)). Using the matrix elements (27.12), we find that
\[l_+\psi_1=0,\quad l_+\psi_{-1}=\sqrt2\psi_0,\quad l_+\psi_0=\sqrt2\psi_1,\]
'''


edit(282,(r'Z\cdotr','Z/r'))


def replaceblock(n,i,j,t):
 v='\n'.join(raw.splitlines()[i-1:j])
 edit(n,(v,t))
def table(i,title,cols,rows,sp=8):
 return r'''\begin{table}[htbp]
\centering\small
\caption{'''+title+r'''}\label{tab:'''+str(i)+r'''}
\setlength{\tabcolsep}{'''+str(sp)+r'''pt}
\renewcommand{\arraystretch}{1.23}
\begin{tabular}{@{}'''+cols+r'''@{}}
\toprule
'''+rows+r'''
\bottomrule
\end{tabular}
\end{table}'''
replaceblock(280,209,347,table(2,r'Values of the function $\chi(x)$',r'rl@{\qquad}rl@{\qquad}rl',r'''$x$ & $\chi(x)$ & $x$ & $\chi(x)$ & $x$ & $\chi(x)$\\
\midrule
0.00&1.000&1.4&0.333&6&0.0594\\
0.02&0.972&1.6&0.298&7&0.0461\\
0.04&0.947&1.8&0.268&8&0.0366\\
0.06&0.924&2.0&0.243&9&0.0296\\
0.08&0.902&2.2&0.221&10&0.0243\\
0.10&0.882&2.4&0.202&11&0.0202\\
0.2&0.793&2.6&0.185&12&0.0171\\
0.3&0.721&2.8&0.170&13&0.0145\\
0.4&0.660&3.0&0.157&14&0.0125\\
0.5&0.607&3.2&0.145&15&0.0108\\
0.6&0.561&3.4&0.134&20&0.0058\\
0.7&0.521&3.6&0.125&25&0.0035\\
0.8&0.485&3.8&0.116&30&0.0023\\
0.9&0.453&4.0&0.108&40&0.0011\\
1.0&0.424&4.5&0.0919&50&0.00063\\
1.2&0.374&5.0&0.0788&60&0.00039\\''')+'\n')
pages[289]=pages[289].split('\n1s\n')[0]+r'''\[\left.\begin{array}{ll}
1s&2\text{ electrons}\\
2s,\,2p&8\text{ electrons}\\
3s,\,3p&8\text{ electrons}\\
4s,\,3d,\,4p&18\text{ electrons}\\
5s,\,4d,\,5p&18\text{ electrons}\\
6s,\,4f,\,5d,\,6p&32\text{ electrons}\\
7s,\,6d,\,5f,\,\dots&
\end{array}\right\}\tag{73.1}\]
'''
line(566,lambda s:s.replace('3p^2 2P','3p\\,{}^2P'))
def atom(z,name):return '$_{'+str(z)+r'}\mathrm{'+name+'}$'
rows3=[(2,3,'Li Be B C N O F Ne','1s^2'),(3,11,'Na Mg Al Si P S Cl Ar','2s^2 2p^6'),(4,19,'K Ca','3s^2 3p^6'),(4,29,'Cu Zn Ga Ge As Se Br Kr','3d^{10}'),(5,37,'Rb Sr','4s^2 4p^6'),(5,47,'Ag Cd In Sn Sb Te I Xe','4d^{10}'),(6,55,'Cs Ba','5s^2 5p^6'),(6,79,'Au Hg Tl Pb Bi Po At Rn','4f^{14} 5d^{10}'),(7,87,'Fr Ra','6s^2 6p^6')]
r=r'&$s$&$s^2$&$s^2p$&$s^2p^2$&$s^2p^3$&$s^2p^4$&$s^2p^5$&$s^2p^6$&\\'+'\n\\midrule\n'
for k,z,names,conf in rows3:
 a=[atom(z+i,x) for i,x in enumerate(names.split())]
 r+=' & '.join([('$n=2$' if k==2 else str(k))]+a+['']*(8-len(a))+['$'+conf+'$'])+r'\\'+'\n'
r+=r'''\midrule
&$^2S_{1/2}$&$^1S_0$&$^2P_{1/2}$&$^3P_0$&$^4S_{3/2}$&$^3P_2$&$^2P_{3/2}$&$^1S_0$&\\'''
replaceblock(292,570,689,table(3,'Electron configurations of the atoms of elements in the principal groups','r*{8}{c}l',r,4))
def group(start,names,conf,terms):
 result=[]
 for z,(x,y,w) in enumerate(zip(names.split(),conf.split(),terms.split(),strict=True),start):
  y=re.sub(r'([456])s',r'\\,\1s',y)
  t=re.sub(r'([sdf])(\d+)',r'\1^{\2}',y)
  result.append([atom(z,x),'$'+t+'$','$^'+w[:2]+'_{'+w[2:]+'}$'])
 return result
g1=group(21,'Sc Ti V Cr Mn Fe Co Ni','3d4s2 3d24s2 3d34s2 3d54s 3d54s2 3d64s2 3d74s2 3d84s2','2D3/2 3F2 4F3/2 7S3 6S5/2 5D4 4F9/2 3F4')
g2=group(39,'Y Zr Nb Mo Tc Ru Rh Pd','4d5s2 4d25s2 4d45s 4d55s 4d55s2 4d75s 4d85s 4d10','2D3/2 3F2 6D1/2 7S3 6S5/2 5F5 4F9/2 1S0')
g3=group(71,'Lu Hf Ta W Re Os Ir Pt','5d6s2 5d26s2 5d36s2 5d46s2 5d56s2 5d66s2 5d76s2 5d96s','2D3/2 3F2 4F3/2 5D0 6S5/2 5D4 4F9/2 3D3')
def group2(start,names,conf,terms):
 return [[a,'$'+re.sub(r'([sdf])(\d+)',r'\1^{\2}',b.replace('+',r'\,'))+'$',c] for (a,_,c),b in zip(group(start,names,conf,terms),conf.split())]
for g in [g1,g2,g3]:
 for row in g:row[1]=re.sub(r'd(?:\^\{\d+\})?(?=[456]s)',lambda m:m[0]+r'\,',row[1])
r=r'''\multicolumn{3}{c}{Iron group}&\multicolumn{3}{c}{Palladium group}&\multicolumn{3}{c}{Platinum group}\\
\multicolumn{3}{c}{Ar envelope $+$}&\multicolumn{3}{c}{Kr envelope $+$}&\multicolumn{3}{c}{Xe envelope $+4f^{14}+$}\\
\midrule
'''+ '\n'.join(' & '.join(a+b+d)+r'\\' for a,b,d in zip(g1,g2,g3))+r'''
\midrule
\multicolumn{6}{r}{Platinum group, Xe envelope $+$}&$_{57}\mathrm{La}$&$5d\,6s^2$&$^2D_{3/2}$\\'''
replaceblock(293,698,787,table(4,'Electron configurations of the atoms of elements in the iron, palladium and platinum groups',r'clc@{\qquad}clc@{\qquad}clc',r,4))
g5=group2(58,'Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb','4f+5d+6s2 4f3+6s2 4f4+6s2 4f5+6s2 4f6+6s2 4f7+6s2 4f7+5d+6s2 4f9+6s2 4f10+6s2 4f11+6s2 4f12+6s2 4f13+6s2 4f14+6s2','1G4 4I9/2 5I4 6H5/2 7F0 8S7/2 9D2 6H15/2 5I8 4I15/2 3H6 2F7/2 1S0')
g6=group2(89,'Ac Th Pa U Np Pu Am Cm','6d+7s2 6d2+7s2 5f2+6d+7s2 5f3+6d+7s2 5f4+6d+7s2 5f6+7s2 5f7+7s2 5f7+6d+7s2','2D3/2 3F2 4K11/2 5L6 6L11/2 7F0 8S7/2 9D2')
pages[295]='% Source PDF 295\n\\origpage{278}%\n'
for i,title,gas,g in [(5,'rare-earth elements','Xe',g5),(6,'elements in the actinide group','Rn',g6)]:
 rows='&'+gas+r' envelope $+$&\\'+'\n\\midrule\n'+'\n'.join(' & '.join(a)+r'\\' for a in g)
 pages[295]+=table(i,'Electron configurations of the atoms of '+('the ' if i==5 else '')+title,'clc',rows,16)+'\n'


edit(268,('In the non-relativistic',r'\lead{In} the non-relativistic'))
edit(269,('vector $J$',r'vector $\mathbf J$'))
edit(270,('thus 4d','thus $4d$'),(r'2p\ 3P',r'2p\ {}^3P'),('energy. ||','energy.'),(r'\phi(r_1, r_2)',r'\phi(\mathbf r_1, \mathbf r_2)'),('r_1 = r_2',r'\mathbf r_1 = \mathbf r_2'))
pages[270]=movenote(pages[270],'lowest energy.','The requirement')
edit(271,('$np$, $n\'p$',"$np\\ n'p$"),('^1sP$, $\u007b\u007d^1sD','^{1,3}S$, $^{1,3}P$, $^{1,3}D'),(r'\begin{aligned}',r'\begin{array}{rl@{\qquad}rl@{\qquad}rl}'),(r'\end{aligned}',r'\end{array}'),("& & & & & (a'","& & & & (a'"),(r'\Sigma ',r'\sum '))
edit(272,('we apply the condition','we use the relation'),('L_+',r'\hat L_+'),('l_+',r'\hat l_+'))
edit(273,('L_+',r'\hat L_+'),('L_-',r'\hat L_-'))
edit(274,(r'{r}\psi -',r"{r}\psi' -"),('r^y',r'r^\gamma'),(' e^{-',r' \e^{-'))
edit(275,(r'\uparrow ',''),(' $||$',r'\fn{In this section (including the Problems) we use atomic units.}'),('orthogonal.\nIn this section (including the Problems) we use atomic units.}', 'orthogonal.}'))
pages[275]=movenote(movenote(pages[275],'$S = 1$.','The states'),'regarded as orthogonal.','The wave functions')
edit(277,(r'\int_0^{r_1}',r'\int_0^{r_2}'),(r'\frac{1}{2}Z.',r'\frac{5}{8}Z.'),(r'\frac{1}{2}Z_{\text{eff}}^2.',r'\frac{5}{8}Z_{\text{eff}}.'),(r'Z - \frac{1}{2}',r'Z - \frac{5}{16}'),(r'\psi H',r'\psi \hat H'),(r'\quad H',r'\quad \hat H'),('}e^{-',r'}\e^{-'))
edit(278,(r'\frac{1}{3}\pi p',r'\frac{4}{3}\pi p'),(r'\frac{1}{4\pi p^3}',r'4\pi p^3'),('ndV',r'n\dd V'))
pages[278]=movenote(pages[278],'self-consistent field method.','In this section')
edit(279,(r'\frac{2}{3}\pi',r'\frac{3}{4}\pi'),('0.885h^3',r'0.885\hbar^2'))
edit(280,('$h^2',r'$\hbar^2'))
edit(281,("the 'Thomas","the Thomas"))
edit(283,('n^{5/2}','n^{5/3}'),(r'\int_0^{2\pi}',r'\int_0^{p_0}'),(r'2\pi h',r'2\pi\hbar'),(r'\frac{1}{2} T.',r'\frac{5}{6} T.'),(r'\frac{1}{2} U_{en}.',r'\frac{1}{7} U_{en}.'))
edit(284,(r'\mathcal{V}_{si}',r'\hat V_{sl}'),(r'\tilde',r'\hat'))
edit(285,(r'\tilde{A}',r'\hat{\mathbf A}'),(r'\hat{I}',r'\hat{\mathbf l}'),('t.e. probability','the probability'),*[(r'\hat{'+a+'}',r'\hat{\mathbf '+a+'}') for a in 'sLS'])
pages[285]=movenote(pages[285]+pages[286].split(r'\fn{')[1].split('\n')[0].join([r'\fn{','']),'given directions of these.','In order to clarify')
pages[286]=re.sub(r'\\fn\{In order to clarify.*','',pages[286])
edit(285,('|V_{SL}|nM_LM_S$',r'|V_{sl}|nM_LM_S\rangle$'))
edit(286,(r'L.S =',r'\mathbf L\cdot\mathbf S ='),(r'}.\hat{L}',r'}\cdot\hat{L}'),(r'\mathcal{V}',r'\hat V'),('s_a = S/n',r'\mathbf s_a = \mathbf S/n'))
edit(287,(r'\frac{1}{2}BJ',r'\frac{1}{4}BJ'),(r'\hat{I}',r'\hat{\mathbf l}'),(r'\hat{s}',r'\hat{\mathbf s}'),(r'S = - \sum s_a, L = - \sum l_a',r'\mathbf S = - \sum \mathbf s_a,\ \mathbf L = - \sum \mathbf l_a'))
for i in (285,286,287):
 edit(i,*[(r'\hat{'+a+'}',r'\hat{\mathbf '+a+'}') for a in 'SL'] if i!=285 else [(r'\hat{'+a+'}',r'\hat{\mathbf '+a+'}') for a in 'SL'])
page(289,lambda s:re.sub(r' (?P<orb>[123][sp]) ',r' $\g<orb>$ ',s))
edit(290,(r'\begin{figure}[htbp]',r'\clearpage'+'\n'+r'\begin{figure}[p]'),(r'\end{figure}',r'\end{figure}'+'\n'+r'\clearpage'))
edit(291,('1s^2 S_',r'1s\,{}^2 S_'),('1s^2 1S_0',r'1s^2\,{}^1S_0'))
edit(292,(r'3\dd^4','3d^4'),('$Mg^',r'$\mathrm{Mg}^'))
edit(294,("x'(x)/x(x)",r"\chi'(x)/\chi(x)"),("'effective potential energy'","§effective potential energy''".replace('§',chr(96)*2)))
replaceblock(296,935,956,r'''\[\begin{array}{*{10}{c}}
1s_{1/2}&2s_{1/2}&2p_{1/2}&2p_{3/2}&3s_{1/2}&3p_{1/2}&3p_{3/2}&3d_{3/2}&3d_{5/2}&\dots\\
K&L_{\mathrm I}&L_{\mathrm{II}}&L_{\mathrm{III}}&M_{\mathrm I}&M_{\mathrm{II}}&M_{\mathrm{III}}&M_{\mathrm{IV}}&M_{\mathrm V}&\dots
\end{array}\]''')
page(296,lambda s:re.sub(r'([ML])_\{?([IV]+)\}?\$',r'\1_{\\mathrm{\2}}$',s))
edit(297,(r'\psi_1^* \psi_2^*',r'\psi_1^{\prime *} \psi_2^{\prime *}'))
edit(298,(r'\text{me}^4','me^4'),(r'\Sigma \mathbf{e}',r'\sum e\mathbf r'),(r'\Sigma e',r'\sum e'),(r'\mathbf{r}^2','r^2'))
for i in [298,299]:edit(i,('$2l$-pole','$2^l$-pole'))
edit(299,(r'\[Q_{ik}',r'\[\hat Q_{ik}'),(r'(J_i \hat',r'(\hat J_i \hat'),(r'\hat{\delta}',r'\delta'),(r'\[Q_{zz} = \frac{3Q}{J(2J-1)}(',r'\[\hat Q_{zz} = \frac{3Q}{J(2J-1)}('),(r'\frac{1}{2} \hat',r'\frac{1}{3} \hat'),(r'\frac{1}{2}J(J+1)',r'\frac{1}{3}J(J+1)'))
line(1029,r'''\[\begin{aligned}
\hat Q_{ik}&=\frac{3Q_J}{2J(2J-1)}\left[\hat J_i\hat J_k+\hat J_k\hat J_i-\tfrac23 J(J+1)\delta_{ik}\right]\\
&=\frac{3Q_L}{2L(L-1)}\left[\overline{\hat L_i\hat L_k}+\overline{\hat L_k\hat L_i}-\tfrac23 L(L+1)\delta_{ik}\right].
\end{aligned}\tag{1}\]''')
line(1031,r'\[\hat J_i\hat L_i\hat L_k\hat J_k=(\mathbf J\cdot\mathbf L)^2,\]')
line(1035,r'\[\{\hat L_i\hat L_k\}=\ii e_{ikl}\hat L_l,\qquad\{\hat J_i\hat L_l\}=\ii e_{ilm}\hat L_m,\]')
line(1037,r'\[\hat J_i\hat L_k\hat L_i\hat J_k=(\mathbf J\cdot\mathbf L)^2-\mathbf J\cdot\mathbf L.\]')
line(1039,r'\[\hat J_i\hat J_i\hat J_k\hat J_k=(\mathbf J^2)^2,\]')
line(1040,r'\[\hat J_i\hat J_k\hat J_i\hat J_k=\mathbf J^2(\mathbf J^2-1).\]')
replaceblock(300,1044,1045,r'''\[\left.\begin{aligned}
Q_J&=Q_L &&\text{for }J=L+\tfrac12,\\
Q_J&=Q_L\frac{(L-1)(2L+3)}{L(2L+1)}&&\text{for }J=L-\tfrac12.
\end{aligned}\right\}\tag{3}\]''')
edit(300,('J.L',r'\mathbf J\cdot\mathbf L'),(' L_k L_i ',r' \hat L_k \hat L_i '),('Q_{ll}','Q_{zz}'),('Q_l = |e|r^2',r'Q_l = |e|\overline{r^2}'),*[(r'\hat{'+a+'}$',r'\hat{\mathbf '+a+'}$') for a in 'JL'])
line(1061,r'\[\hat Q_{ik}=\frac{3|e|r^2}{(2l-1)(2l+3)}\sum\left[\hat l_i\hat l_k+\hat l_k\hat l_i-\tfrac23 l(l+1)\delta_{ik}\right],\]')
edit(301,(r'\mathbf{z}','z'),(r'\cos^2\theta < \frac{1}{2}',r'\overline{\cos^2\theta} < \frac{1}{3}'),('Q_l =','Q_j ='),('Q_{ex}','Q_{zz}'),(r'\frac{1}{2}l(l+1)',r'\frac{1}{3}l(l+1)'),('|e|r^2',r'|e|\overline{r^2}'))
edit(302,('}(n)','}^{(n)}'))
edit(303,(r'\frac{1}{2} J(J+1)',r'\frac{1}{3} J(J+1)'),(r'\mathcal{V} = \frac{1}{2}',r'\hat V = \frac{1}{6}'),(r'} Q_{ik},',r'} \hat Q_{ik},'))
line(1120,r'\[\hat\alpha_{ik}=a\delta_{ik}+b(\hat L_i\hat L_k+\hat L_k\hat L_i-\tfrac23\delta_{ik}\hat{\mathbf L}^2),\]')
line(1128,r'\[\hat V=A\hat{\mathbf S}\cdot\hat{\mathbf L}-\tfrac12\mathcal E^2\{a+2b[\hat L_z^2-\tfrac13 L(L+1)]\}\]')
line(1130,r'\[\hat V=\tfrac12 A[\hat S_+\hat L_-+\hat S_-\hat L_++2\hat S_z\hat L_z]-b\mathcal E^2\hat L_z^2\]')
edit(304,(r'\hat{a}_{lk}',r'\hat\alpha_{ik}'),(r'\beta = \frac',r'\quad\beta = b\frac'),('JL',r'\mathbf J\cdot\mathbf L'),(r'\hat{\sigma}',r'\mathcal{E}'),(r'\frac{1}{2}A^2',r'\frac{1}{4}A^2'),('$\\hat{L}$',r'$\hat{\mathbf L}$'),('$\\hat{J}$',r'$\hat{\mathbf J}$'))
line(1144,r'\[\frac{a}{6}(\hat Q_{xx}+\hat Q_{yy}-2\hat Q_{zz})=\frac{Qa}{2J(2J-1)}(\hat{\mathbf J}^2-3\hat J_z^2).\]')
edit(305,(r'(im/',r'(\ii m/'),('{2ime',r'{2\ii me'),('{im}',r'{\ii m}'),('{2i}',r'{2\ii}'),('= iz',r'= \ii z'),('= ir',r'= \ii r'),('-ira',r'-\ii ra'),(r'{e^{-',r'{\e^{-'),('b(r)',r'b(\mathbf r)'),('U(r)',r'U(\mathbf r)'))
edit(306,(r'\frac{l}{r^2} = ir',r'\frac{f}{r^2} = \ii r'),('= -ir',r'= -\ii r'),(r'\frac{1}{2}\mathcal{E} \iint_{0,0}^{\infty, 2\pi}',r'\tfrac18\mathcal{E}\int_0^\infty\!\!\int_0^\infty\!\!\int_0^{2\pi}'),(r'\frac{1}{2}\mathcal{E} \iint_{0,0}^{\infty}',r'\tfrac14\mathcal{E}\int_0^\infty\!\!\int_0^\infty'))
pages[307]=movenote(pages[307],'levels in the first approximation','This result')
edit(307,('lated in of',r'lated in \S{}f of'),(r'\mathcal{E} h^2',r'\mathcal{E} \hbar^2'),(r'\bar{d}_s',r'\bar{d}_z'))
edit(308,(r'\left( \frac{\dd f_1}',r'\left( \xi\frac{\dd f_1}'),(r'\left( \frac{\dd f_2}',r'\left( \eta\frac{\dd f_2}'),(r'\frac{1}{2} \frac{m^2}',r'\frac{1}{4} \frac{m^2}'),(r'\frac{1}{2} \mathcal{E}',r'\frac{1}{4} \mathcal{E}'),(r'f_{n_1 m}(\eta',r'f_{n_2 m}(\eta'))
edit(309,(r'\frac{1}{2} \mathcal{E}(6',r'\frac{1}{4} \mathcal{E}(6'),(r']/\epsilon^2}',r']}/\epsilon^2'),(r'\overline{d_*} = \frac{1}{2}',r'\overline{d_z} = \frac{1}{8}'))
edit(310,('x_1',r'\chi_1'),('x_2',r'\chi_2'),(r'\frac{1}{2}\mathcal',r'\frac{1}{4}\mathcal'))

for k in [r'\xi',r'\eta']:
 edit(310,('8'+k+r'^2} + \frac{1}{4}', '8'+k+r'^2} + \frac{1}{8}')) if k==r'\xi' else edit(310,('8'+k+r'^2} - \frac{1}{4}', '8'+k+r'^2} - \frac{1}{8}'))
edit(310,(r'$\frac{1}{2}E$',r'$\frac{1}{4}E$'),(r'2[\frac{1}{2}E',r'2[\frac{1}{4}E'))
g=re.search(r'\\begin\{figure\}.*?\\end\{figure\}\n',pages[311],re.S)[0]
pages[311]=pages[311].replace(g,'').replace(r'\begin{figure}',g+r'\begin{figure}')
together(311,25,26)
edit(312,('m^2|e|^2','m^2|e|^5'),(r'e^{-\xi+\eta/2}',r'\e^{-(\xi+\eta)/2}'),(r'\rho','p'),(r'-\frac{1}{2} + \frac{1}{2\eta}',r'-\frac{1}{4} + \frac{1}{2\eta}'),(r'\frac{1}{2}\mathcal{E}\eta',r'\frac{1}{4}\mathcal{E}\eta'),(r'\frac{1}{2}\ii \pi',r'\frac{1}{4}\ii \pi'),(r'\int_{\eta_1}^{\eta}',r'\int_{\eta_0}^{\eta_1}'),(' e^{-',r' \e^{-'),('"along',chr(96)*2+'along'),('coordinate'+chr(96)*2,"coordinate''"),("''extraction\"",chr(96)*2+"extraction''"))
edit(313,(r'\quad \rho',r'\quad p'),(r'\int_{-\infty}^{\infty}',r'\int_{\eta_0}^{\eta_1}'),(r'\frac{1}{2}\eta\delta',r'2/(3\delta)'),(r'\delta^3h^7',r'\delta\hbar^7'),(r'|e|^4/3\delta^2h^4',r'|e|^5/3\delta\hbar^4'),(r'\delta',r'\mathcal{E}'),(r'd\sqrt',r'\dd\sqrt'),(r'h^2\kappa',r'\hbar^2\kappa'),(r'e^{-\pi r}',r'e^{-\kappa r}'),(' e^{-',r' \e^{-'),('{e^{-',r'{\e^{-'))
for i in (313,314):
 edit(i,(r'\sqrt{(2m|E|)/\hbar}',r'\sqrt{2m|E|}/\hbar'))
edit(314,(r'-\frac{1}{2} - \frac{1}{2\eta}',r'-\frac{1}{4} - \frac{1}{2\eta}'),(r'\frac{1}{2}\sigma',r'\frac{1}{4}\sigma'),(r'\sigma',r'\mathcal{E}'),(r'\int_0^\eta',r'\int_{\eta_0}^{\eta_1}'),(r'h\omega',r'\hbar\omega'),(r'\hbar^2\kappa^2',r'\hbar^2\kappa^3'),(' e^{-',r' \e^{-'))
line(1347,r'\[\hat H=\frac1{2m}\left(-\ii\hbar\frac{\partial}{\partial z}+\frac{|e|\mathcal E_0}{\omega}\sin\omega t\right)^2;\]')
line(1351,r'\[\tfrac14\ii\frac{\partial\Psi}{\partial\tau}=-\left(\frac{\partial}{\partial\eta}+\frac{\ii F}{\Omega}\sin\Omega\tau\right)^2\Psi.\]')
edit(315,(r'\mathcal{G}',r'\mathcal{E}'),(r'\e^{it}',r'\e^{\ii\tau}'),(r'\exp(iS)',r'\exp(\ii S)'),(r'($\partial \text{im } S / \partial \eta)_\tau',r'$(\partial \operatorname{im} S / \partial \eta)_\tau'))
edit(316,(r'= i \sinh',r'= \ii \sinh'),(r'\sqrt{(2m|E|)\omega}',r'\sqrt{2m|E|}\omega'),(r'\delta_0',r'\mathcal E_0'),(r'\omega \sim','w '+r'\sim'),(r'\int_0^\infty',r'\int_{\tau}^{\tau_0}'),(r'h\omega',r'\hbar\omega'),(r'\frac{1}{2}\gamma',r'\frac{2}{3}\gamma'),(r'\approx \log',r'\log'),(r'of $\omega$','of $w$'))
save()
