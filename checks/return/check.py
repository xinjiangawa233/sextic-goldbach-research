from fractions import Fraction as F
from math import prod,gcd,lcm,log
from itertools import combinations
def fac(q):
    a=[]
    for i in range(2,q+1):
        if q%i==0:
            a.append(i)
            while q%i==0:q//=i
    return a
def prime(p):return p>=2 and fac(p)==[p] and all(p%d for d in range(2,p))
def sf(q):return prod(fac(q))==q
def roots(p,m):return sum((2*n**6-m)%p==0 for n in range(p))
def g(p,m):return F(1-roots(p,m),p-1)
def loc(q,m):return prod((g(p,m) for p in fac(q)),start=F(1))
def ram(q,n):return prod(p-1 if n%p==0 else -1 for p in fac(q))
checks=0
for q in range(1,92):
    if not sf(q):continue
    for m in range(30):
        av=F(sum(ram(q,2*(n+73)**6-m) for n in range(q)),q)
        av*=F((-1)**len(fac(q)),prod(p-1 for p in fac(q)))
        assert av==loc(q,m)
        checks+=1
print('PASS CRT and complete means',checks)
ps=[2,3,5,7,11]
qs=[prod(a) for r in range(6) for a in combinations(ps,r)]
T=prod(ps)
table={p:[g(p,m) for m in range(p)] for p in ps}
def v(q,m):return prod((table[p][m%p] for p in fac(q)),start=F(1))
for p in ps:
    assert sum(table[p])==0
    if p!=2:assert min(table[p])>-1
for R in [25,100]:
    tail=[q for q in qs if q>R]
    norms={p:sum(z*z for z in table[p])/p for p in ps}
    avg=F(0)
    for m in range(T):
        trunc=sum(v(q,m) for q in qs if q<=R)
        full=prod(1+table[p][m%p] for p in ps)
        avg+=(full-trunc)**2
    assert avg/T==sum(prod(norms[p] for p in fac(q)) for q in tail)
print('PASS local positivity on odd inputs and exact tail energies over 2310 residues')
for m in range(1,5000):
    pp=fac(m)
    if prod(pp)!=m:continue
    E={p for p in pp if p%3==1}
    expansion=sum((-2)**i for i in range(len(E)+1) for _ in combinations(E,i))
    assert expansion==(-1)**len(E)
print('PASS flip expansion through 4999')
