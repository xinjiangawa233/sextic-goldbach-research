"""Exact finite identities only, no claims about limiting bounds."""
from fractions import Fraction as F
from math import prod,gcd,comb
N=3000
fac=[[] for _ in range(N+1)]
for p in range(2,N+1):
    if not fac[p]:
        for n in range(p,N+1,p):fac[n].append(p)
def mu(n):return (-1)**len(fac[n]) if prod(fac[n])==n else 0
def phi(n):return prod(p-1 for p in fac[n])
def c(q,m):return prod(p-1 if m%p==0 else -1 for p in fac[q])
T=0
for W in (2,6,30,210):
    for q in range(1,91):
        if not mu(q):continue
        for m in range(1,20):
            a=F(mu(q)*sum(c(q,2*(W*j)**6-m) for j in range(q)),q*phi(q))
            b=prod(F(1-sum((2*(W*j)**6-m)%p==0 for j in range(p)),p-1) for p in fac[q])
            assert a==b
            T+=1
print("PASS conditional complete period identities",T)
for n in range(1,N+1):
    E=[p for p in fac[n] if p%5!=2]
    assert sum(comb(len(E),j)*(-2)**j for j in range(len(E)+1))==(-1)**len(E)
    if mu(n):
        for p in E:
            assert -2*mu(n)==2*mu(n//p)
for h in range(101):
    assert sum(2**j*j*j*comb(h,j-1) for j in range(1,h+2))<=4*10**h
print("PASS flip expansion, linear sign, binomial majorant")
for a in (F(-1),F(3,7),F(1),F(9,8)):
    for r in range(2,43):
        y=F(1,r)
        assert (1+(a-1)*y)*(1-a*y)/(1-y)==1-a*(a-1)*y*y/(1-y)
print("PASS Euler correction factor")
def deriv(x):
    return 1-2100*(max(x-F(1,10000),0)-max(x-F(6,10000),0))+F(1000,81)*(max(x-F(5325,10**6),0)-max(x-F(9375,10**6),0))
knots=list(map(F,["0","0.0001","0.0006","0.005325","0.009375","0.5"]))
assert list(map(deriv,knots))==[1,1,F(-1,20),F(-1,20),0,0]
assert F(163,320)<F(5,7)**2
assert 4*(1-F(5,7))==F(8,7)>1
print("PASS N27 derivative at knots, kernel mass > 8/7")
