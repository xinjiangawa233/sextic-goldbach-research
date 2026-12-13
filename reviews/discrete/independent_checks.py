from fractions import Fraction as F
from math import gcd, prod
from itertools import product

def primes(n):
    a=[]; p=2
    while p*p<=n:
        if n%p==0:
            a.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:a.append(n)
    return a

def sf(n): return prod(primes(n))==n

def phi(n):return F(n)*prod(F(p-1,p) for p in primes(n))

# Exact exponent bookkeeping: powers of L (J~P^8 etc.).
for A in [F(1),F(3,2),F(2),F(10),F(100)]:
    p=64*(A+8); j=8*p; q=6*p; R=F(47,2)*p
    assert 4-R <= -1-5*p # local error XL^4/R
    assert -q <= -1-5*p # main tail
    assert 4-p/64+1 <= -A-3 # nonexceptional, allowing one L for log J
    assert 3-p/2+2 <= -A # exceptional after N116 normalization
    assert 4-p/64+1+2 <= -A
    assert 2*(1-p) <= -A # logarithmic factors harmless with spare room
    print('PASS exponent ledger A=',A,'J exponent=',j)
# gcd partitions for squarefree k, including nonsquarefree moduli q.
c=0
for q in range(1,100):
    for k in range(1,301):
        if not sf(k):continue
        b=gcd(k,q); l=k//b
        assert sf(b) and gcd(l,b)==1 and gcd(l,q//b)==1
        assert gcd(b*l,q)==b
        c+=1
print('PASS squarefree gcd partitions:',c)
# Exact conditional divisor weight sum for r|rad(t).
c=0
for t in range(2,401,2):
    pp=primes(t)
    ds=[prod(p for p,b in zip(pp,bits) if b) for bits in product([0,1],repeat=len(pp))]
    B=sum(1/phi(d) for d in ds)
    assert B==F(t,1)/phi(t)
    for r in ds:
        assert sum(1/phi(d) for d in ds if d%r==0)==B/r
        c+=1
print('PASS conditional divisor weight identities:',c)
c=0
for n in range(1,201):
    for r in range(1,501):
        if sf(r):
            assert ((2*n**6)%r==0)==(n%(r//gcd(r,2))==0)
            c+=1
print('PASS sextic divisibility equivalences:',c)
