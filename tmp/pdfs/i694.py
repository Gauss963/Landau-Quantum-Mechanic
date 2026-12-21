from config import *
n=694
ls=['']+(root/f'layer/{n}.txt').read_text().strip().splitlines()
def replace(k,l):ls[k]=l
def multi(k,j,t):ls[k:j+1]=[t]+['']*(j-k)
def depth(k,j,d=2):
 for i in range(k,j+1):ls[i]='>'*d+ls[i]
replace(21,'')
replace(24,'Wave packet 21, 47')
replace(29,'Wigner--Eckart theorem 442')
replace(30,'Wigner $3j$-symbols 435')
(root/f'ix{n}').write_text('\n'.join(l for l in ls if l))
