from fractions import Fraction as F
from math import gcd, isqrt, prod
from itertools import combinations
from random import Random

# Independent definitions: no import from original check.py.
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def fac(n):
    return [p for p in PS if n%p==0]
PS=primes(300)
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    ps=fac(n)
    return (-1)**len(ps) if prod(ps)==n else 0
def phi(n): return sum(gcd(k,n)==1 for k in range(1,n+1))
def ram(q,y): return sum(d*mu(q//d) for d in divisors(gcd(q,y)))

# Verify full residue distribution and local degenerate cases.
count=0
for p in PS:
    hist=[0]*p
    for u in range(p): hist[2*pow(u,6,p)%p]+=1
    g=[F(1-r,p-1) for r in hist]
    assert sum(g)==0
    assert max(map(abs,g))<=1
    if p>2:
        assert min(g)>-1 and max(map(abs,g))<=F(5,p-1)
    else: assert g==[-1,1]
    count+=p
    if p in (2,3,7): print('local p=',p,'rho=',hist,'g=',g)
print('PASS local factors / exact zero means',count)

# Test partial-period replacement inequality for signed Ramanujan coefficients.
# |average over J - complete mean| <= 2q/J times complete absolute mean.
rng=Random(136)
ct=0
for q in range(1,101):
    if not mu(q): continue
    ph=phi(q)
    for m in range(12):
        seq=[F(mu(q)*ram(q,2*u**6-m),ph) for u in range(q)]
        avg=sum(seq)/q; aa=sum(map(abs,seq))/q
        for _ in range(8):
            N=rng.randrange(500); J=rng.randrange(1,3*q+1)
            err=abs(sum(seq[(N+j)%q] for j in range(1,J+1))/J-avg)
            assert err<=F(2*q,J)*aa
            ct+=1
print('PASS signed partial-period bound',ct)

# Direct exact gcd-divisor majorant and complete-period Ramanujan averaging.
ct=0
for q in range(1,101):
    if not mu(q): continue
    for y in range(2*q+1):
        assert abs(ram(q,y))<=sum(phi(d) for d in divisors(gcd(q,y)))
        ct+=1
print('PASS Ramanujan gcd majorant',ct)

# Small modulus residue divisor sum: exact paired divisor upper bound before asymptotics.
ct=0
for X in (31,79,100,257):
    for d in range(1,36):
        for c in range(d):
            lhs=sum(len(divisors(m)) for m in range(1,X) if m%d==c)
            rhs=2*sum(F(X*gcd(a,d),a*d)+1 for a in range(1,isqrt(X)+1))
            assert lhs<=rhs
            ct+=1
print('PASS divisor-weight congruence upper bound',ct)

# Exact orthogonality of products on CRT, including p=2,3,7.
ps=[2,3,5,7]; D=prod(ps)
qs=[prod(t) for r in range(len(ps)+1) for t in combinations(ps,r)]
lookup={p:[F(1-sum(2*pow(u,6,p)%p==m for u in range(p)),p-1) for m in range(p)] for p in ps}
G={q:[prod(lookup[p][m%p] for p in ps if q%p==0) for m in range(D)] for q in qs}
ct=0
for q,r in combinations(qs,2):
    assert sum(a*b for a,b in zip(G[q],G[r]))==0; ct+=1
print('PASS cross-product orthogonality',ct)
# Exact even-moment expansion for small toy case (not the asymptotic 96th moment).
from itertools import product
for exponent in (2,4,6):
    selected=[2,3,6,7,14]
    a=sum(sum(G[q][m] for q in selected)**exponent for m in range(D))/D
    b=F(0)
    for tup in product(selected,repeat=exponent):
        if any(sum(q%p==0 for q in tup)==1 for p in ps): continue
        b+=prod(sum(x**sum(q%p==0 for q in tup) for x in lookup[p])/p for p in ps)
    assert a==b
print('PASS even moments with singleton deletion (orders 2,4,6)')
# Exponents from proof: A=12, P=L^1280, J=P^8, Q=P^6.
A=12; P=64*(A+8); J=8*P; Q=6*P
assert J==10240 and Q==7680 and Q-J==-2560
assert F(-A-3,2)==F(-15,2)
assert F(96,3)*F(1,2)==16
assert F(2,3)-2==-F(4,3)
assert (F(3)-F(31,2))/2==-F(25,4)
assert F(4999,10000)/2+F(1,2)+F(1,100)==F(15199,20000)
assert F(15199,20000)<1
print('PASS parameter and moment exponents')
