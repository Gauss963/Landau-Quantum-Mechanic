from base import *

pages[599]=pages[599].split(r'\emph{The atomic form')[0]+r'''\begin{table}[htbp]
\centering
\caption{The atomic form factor on the Thomas--Fermi model}\label{tab:11}
\renewcommand{\arraystretch}{1.19}
\begin{tabular}{@{}rl@{\qquad}rl@{\qquad}rl@{}}
\toprule
$x$ & $\phi(x)$ & $x$ & $\phi(x)$ & $x$ & $\phi(x)$\\
\midrule
0&1.000&1.08&0.422&2.17&0.224\\
0.15&0.922&1.24&0.378&2.32&0.205\\
0.31&0.796&1.39&0.342&2.48&0.189\\
0.46&0.684&1.55&0.309&2.64&0.175\\
0.62&0.589&1.70&0.284&2.79&0.167\\
0.77&0.522&1.86&0.264&2.94&0.156\\
0.93&0.469&2.02&0.240&&\\
\bottomrule
\end{tabular}
\end{table}
With the atomic form factor'''+pages[599].split('With the atomic form factor')[1]
edit(599,(r'\pi r^2','nr^2'),(r'd\vartheta',r'\dd\vartheta'))


line(1510,lambda s:s.replace(r'\frac{1}{2}',r'\tfrac12'))
edit(593,(r'\Gamma(z)/',r"\Gamma'(z)/"),(r'\text{re } \psi(-i/k)',r'\operatorname{Re}\psi(-\ii/k)'))




edit(596,(r'\left[ \frac{1}{\sin^4',r'\biggl[ \frac{1}{\sin^4'),(r'\delta_0 \right].\tag{138.17}',r'\delta_0 \biggr].\tag{138.17}'),(r'+ 4(ka_c)^2',r'\\ &\quad {}+ 4(ka_c)^2'),(r'\[\frac{\dd \sigma}{\dd o} = |f(\theta)|^2 =',r'\[\begin{aligned}\frac{\dd \sigma}{\dd o} = |f(\theta)|^2 &='),(r'\biggr].\tag{138.17}',r'\biggr].\end{aligned}\tag{138.17}'))

save()
