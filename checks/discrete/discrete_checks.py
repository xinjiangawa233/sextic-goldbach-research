from math import gcd, prod
from fractions import Fraction as F
from cmath import exp,pi
from random import Random
r=Random(128613)
def fac(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n
def c(q,n):return prod(p-1 if n%p==0 else -1 for p in fac(q))
def phi(q):return prod(p-1 for p in fac(q))
def sf(q):return prod(fac(q))==q
for q in range(1,150):
    if sf(q):
        assert sum(c(q,2*n**6) for n in range(q))==(q if q<=2 else 0)
        for n in range(1,8):
            v=sum(exp(2j*pi*(a*2*n**6%q)/q) for a in range(q) if gcd(a,q)==1)
            assert abs(v-c(q,2*n**6))<1.e-8
print('PASS Ramanujan and complete mean checks')
for P in [2,3,4,5,6]:
    for n in range(1,4000):
        for d in [prod(p for i,p in enumerate(fac(2*n)) if (mask>>i)&1) for mask in range(2**len(list(fac(2*n))))]:
            if d>P**3 and max(fac(d))<=P:
                t=1
                for p in fac(d):
                    t*=p
                    if t>P**2: break
                assert d%t==0 and P**2<t<=P**3
print('PASS smooth divisor crossing checks')
for m in [17,41,67]:
    for N in [1,11,100,10**9]:
        J=13
        e=lambda t:exp(2j*pi*(t%m)/m)
        a=[complex(r.randint(-3,3),r.randint(-3,3)) for i in range(m)]
        k=[2*(N+j)**6%m for j in range(1,J+1)]
        u=sum(abs(sum(z*e(-x*t) for x,z in enumerate(a)))**2 for t in k)/J
        W=[sum(e(-h*t) for t in k)/J for h in range(m)]
        v=sum(z*y.conjugate()*W[(i-j)%m] for i,z in enumerate(a) for j,y in enumerate(a))
        assert abs(v-u)<1e-8
print('PASS discrete second moment identity, 12 finite Fourier models')
