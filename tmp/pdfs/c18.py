from base import *

line(661,r'''\[\begin{aligned}
I={}&\biggl[-\frac12\frac{\partial}{\partial\lambda}
  \int_0^\infty\!\int_0^\infty\!\int_0^{2\pi}
  \exp\Bigl(-\tfrac12\ii q(\xi-\eta)\cos\gamma
    +\ii q\sqrt{\xi\eta}\sin\gamma\cos\phi\\
&\quad-\tfrac12\lambda(\xi+\eta)-\tfrac12\ii\kappa(\xi-\eta)\Bigr)
  F(\ii/\kappa,1,\ii\kappa\xi)\,\dd\phi\,\dd\xi\,\dd\eta\biggr]_{\lambda=1},
\end{aligned}\]''')
splitmath(665,r'\times')
edit(650,(r'2^3 k',r'2^8 k'),(r'2^8 k'+"'"+r' \kappa [q^2 + \frac{1}{2}',r'2^{10} k'+"'"+r' \kappa [q^2 + \frac{1}{3}'),(r'\e^{-i2/\kappa \tan - i',r'\e^{-(2/\kappa)\tan^{-1}'),(r'e^{-2\pi',r'\e^{-2\pi'),(r'$\kappa = 0$',r'$n = 0$'))
line(731,lambda s:s.replace('in the form $','in the form\n\\[').replace('$. Adding','.\\]\nAdding'))

save()
