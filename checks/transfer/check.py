"""Finite exact algebra tests only. No experiment here validates an asymptotic."""
from fractions import Fraction as F
from itertools import combinations
from math import prod,gcd
M=2600
primes=[]
fac=[[] for _ in range(M+1)]
for p in range(2,M+1):
    if not fac[p]:
        primes.append(p)
        for m in range(p,M+1,p):fac[m].append(p)
mu=[0]+[(-1)**len(fac[m]) if prod(fac[m])==m else 0 for m in range(1,M+1)]
def divsum(a):
    b=[0]*(M+1)
    for i in range(1,M+1):
        for m in range(i,M+1,i):b[m]+=a[i]
    return b
def mob_inv(b):
    c=[0]*(M+1)
    for k in range(1,M+1):
        for m in range(k,M+1,k):c[m]+=mu[m//k]*b[k]
    return c
nt=0
for E in [set(),{2,7,43},{p for p in primes if p%5==1},set(primes)]:
    s=[mu[m]*(-1)**len(E.intersection(fac[m])) for m in range(M+1)]
    b=divsum(s)
    assert mob_inv(b)==s
    for m in range(1,M+1):
        assert b[m]==(2**len(fac[m]) if set(fac[m])<=E else 0)
        nt+=1
    for a in range(1,51):
        for j in range(1,51):
            if gcd(a,j)==1:assert s[a*j]==s[a]*s[j]
print('PASS multiplicativity, positive defect, inversion:',nt,'integers')
# Finite prime-row identity. Synthetic rational weights equal 1/2 on primes.
rows=0
P=set(primes)
for H in range(30,M,2):
    E={p for p in P if p<H and H-p in P and p>H//3}
    val=F(0);rest=F(0);hits=0
    for q in primes:
        m=H-q
        if m<=1:break
        delta=mu[m]*((-1)**len(E.intersection(fac[m]))-1)
        w=F(1,2) if m in P else F((m%9)-4,11)
        val+=w*delta
        if m not in P:rest+=w*delta
        if m in E:hits+=1
    assert val==rest+hits
    rows+=1
print('PASS ordered prime-endpoint contribution:',rows,'even rows')
# Finite Selberg quadratic minimizer and its local coefficients
for k in [2,3]:
    ps=[5,7,11,13,17,19]
    for level in [9,23,55,99,180]:
        D=[prod(a) for r in range(7) for a in combinations(ps,r) if prod(a)<=level]
        def g(n):return prod((F(k,p) for p in fac[n]),start=F(1))
        h={n:prod((F(k,p-k) for p in fac[n]),start=F(1)) for n in D}
        G=sum(h.values())
        y={n:mu[n]*h[n]/G for n in D}
        lam={n:sum(mu[d//n]*y[d] for d in D if d%n==0)/g(n) for n in D}
        assert lam[1]==1 and all(abs(t)<=1 for t in lam.values())
        assert sum(lam[d]*lam[e]*g(d)*g(e)/g(gcd(d,e)) for d in D for e in D)==1/G
print('PASS 10 exact quadratic minimizers')
