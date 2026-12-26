def block(i,a,b,t):
 l=raw.splitlines()
 s='\n'.join(l[a-1:b])
 assert s in pages[i],(i,a,b)
 edit(i,(s,t))
def grid(i,a,b,cols,s):
 block(i,a,b,r'\[\begin{array}{'+cols+r'}\toprule'+'\n'+s.strip()+r'\\\bottomrule\end{array}\]')
