from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np
def solve(x0,v):
 return solve_ivp(lambda t,p:[2*t*p[1],2*max(0,p[0])**1.5],[0,x0**.5],[1,v],dense_output=True,rtol=2e-11,atol=1e-12).sol
for x0 in (12,2.8,6.35,2.72,4.28):
 def fun(v):
  a,b=solve(x0,v)(np.sqrt(x0))
  return a if x0 in (2.8,6.35) else a-x0*b
 v=-1.588071022611375 if x0==12 else brentq(fun,-2,-1.53)
 sol=solve(x0,v)
 a,b=sol(x0**.5)
 s='profile' if x0==12 else ('ForceRed' if b<0 else 'FieldTeal')
 x=np.linspace(0,np.sqrt(x0),int(19+4*x0))
 print('% x =',x0,'chi = %.6f, slope = %.6f'%(a,b))
 print('\\draw['+s+'] plot[smooth,tension=.32] coordinates {')
 for i,(xx,yy) in enumerate(zip(x*x,sol(x)[0])):
  print('(%.5f,%.5f)'%(xx,abs(yy)),end='\n' if i%5==4 else ' ')
 print('};')
 if x0!=12:
  print(r'\draw[densely dashed,'+s+'] (0,%.6f)--(%.3f,%.6f);'%(a-b*x0,x0,abs(a)))
