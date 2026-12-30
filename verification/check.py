from math import sqrt
from cmath import exp

for c in (.25, .32, .35):
    a, b = .8, .2
    r = [[a,c],[c,b]]
    assert abs((2*a-c)*(2*b-c)-c*c-(4*a*b-2*c)) < 1e-14
u,v = .192208,1.061864
z = [1/2,-exp(1j*u)/2,-exp(1j*u)/2,exp(1j*v)/2]
basis = [[zi*(-1)**((j & k).bit_count()) for j,zi in enumerate(z)] for k in range(4)]
for i,x in enumerate(basis):
    for j,y in enumerate(basis):
        assert abs(sum(s.conjugate()*t for s,t in zip(x,y))-(i==j)) < 1e-12
p=sum(z[i].conjugate()*z[j]*r[i//2][j//2]*r[i%2][j%2] for i in range(4) for j in range(4))
assert abs(p-.02109375)<1e-10 and p.real < (.5-c)**2
print(round(p.real,8))
