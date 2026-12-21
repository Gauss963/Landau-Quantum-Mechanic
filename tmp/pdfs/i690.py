from config import *
n=690
ls=['']+(root/f'layer/{n}.txt').read_text().strip().splitlines()
def replace(k,l):ls[k]=l
def multi(k,j,t):ls[k:j+1]=[t]+['']*(j-k)
def depth(k,j,d=2):
 for i in range(k,j+1):ls[i]='>'*d+ls[i]
replace(3,'conjugate operator 11')
multi(14,15,ls[14]+' '+ls[15])
replace(36,r'in $\alpha$ decay 150-1')
replace(37,r'in $\beta$ decay 150')
replace(47,'shift 496-8')
replace(50,'Jahn--Teller theorem 225')
replace(51,'$jj$ coupling 271, 485')
replace(55,'')
replace(59,r'Lambda ($\Lambda$)-doubling 338-41')
replace(61,'Landé $g$-factor 465')
replace(63,"Langevin's formula 466")
replace(64,'Large distances, atoms at 341-4')
replace(67,'Linear operator 10 n.')
replace(75,'$LS$ coupling 270')
multi(87,88,ls[87]+' 450-2')
depth(87,87)
depth(89,99)
depth(101,101,1)
replace(102,'multiplication of 32')
replace(103,'>Pauli 204')
multi(113,114,'Molecule, see Diatomic molecule; Polyatomic molecules')
(root/f'ix{n}').write_text('\n'.join(l for l in ls if l))
