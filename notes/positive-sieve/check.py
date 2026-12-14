from fractions import Fraction as Q
# Rigorous interval integration of monotone numerator DDEs.
N=100000; P=10**13
wlo=[P]*(8*N+1); whi=wlo.copy()
alo=[4*P]*(4*N+1); ahi=alo.copy()
blo=[0]*(4*N+1); bhi=blo.copy()
def ceil(a,b): return (a+b-1)//b
for i in range(N,8*N):
    wlo[i+1]=wlo[i]+wlo[i-N]//(i+1)
    whi[i+1]=whi[i]+ceil(whi[i-N+1],i)
for i in range(N,4*N):
    alo[i+1]=alo[i]+blo[i-N]//(i+1)
    ahi[i+1]=ahi[i]+ceil(bhi[i-N+1],i)
    blo[i+1]=blo[i]+alo[i-N]//(i+1)
    bhi[i+1]=bhi[i]+ceil(ahi[i-N+1],i)
class I:
    def __init__(self,a,b=None): self.a=Q(a); self.b=Q(a if b is None else b); assert self.a<=self.b
    def __add__(self,o):
        if not isinstance(o,I): o=I(o)
        return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return I(-self.b,-self.a)
    def __sub__(self,o): return self+-o if isinstance(o,I) else self+I(-o)
    def __mul__(self,o):
        if not isinstance(o,I): o=I(o)
        t=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b];return I(min(t),max(t))
    __rmul__=__mul__
    def show(self): return f'[{float(self.a):.9f}, {float(self.b):.9f}]'
def at(lo,hi,i):return I(Q(lo[i],P),Q(hi[i],P))
c=at(wlo,whi,7*N)-1; C=at(wlo,whi,8*N)-1; b=C-c
U8=at(alo,ahi,3*N);V8=at(blo,bhi,3*N);U9=at(alo,ahi,7*N//2);V9=at(blo,bhi,7*N//2)
Jm=U9-U8;Jp=V9-V8
T=c*U9-V8; direct=c*V9-U8; core=c*C-1
for label,value in [('c8',c),('c9',C),('c9-c8',b),('U8',U8),('V8',V8),('U9',U9),('V9',V9),('J-',Jm),('J+',Jp),('T',T),('old lower',direct),('ideal no-prime model Z',core),('gap T - model',T-core),('A shell lower',c*Jm),('A shell upper',c*Jp)]: print(label,value.show())
checks=0
def strictly_between(x,lo,hi,label):
    global checks
    assert x.a>lo.b and x.b<hi.a,(label,x.show(),lo.show(),hi.show());checks+=2
    print(label,'PASS',x.show())
# Saturated equalities checked symbolically in proof.
t=I(Q(47,25)); w=I(Q(33,100)); y=Jp
z=T-t
assert z.a>0 and V8.a>0 and y.a>0;checks+=3
strictly_between(c*U9-t,c*V8,c*U8,'A,R8')
strictly_between(y+t,b*V8,b*U8,'B,R8')
strictly_between(y+t+w,b*V9,b*U9,'B,R9')
strictly_between(t,c*Jm,c*Jp,'A,B')
strictly_between(w,b*Jm,b*Jp,'B,B')
assert Jp.a>Jm.b;checks+=1
strictly_between(I(1)+c,V8,U8,'ideal prime R8')
strictly_between(I(1)+C,V9,U9,'ideal prime R9')
strictly_between(b,Jm,Jp,'ideal shell')
assert c.a>1;checks+=1
print('exact interval assertions:',checks)
