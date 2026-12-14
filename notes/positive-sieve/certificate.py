"""Enclose Buchstab and linear sieve integrals by integer rectangles."""
from fractions import Fraction as Q
N=100000
scale=10**14
def segment(cur,other,base):
    low=[cur[0][-1]]
    high=[cur[1][-1]]
    for i in range(N):
        low.append(low[-1]+other[0][i]//(base*N+i+1))
        high.append(high[-1]+(other[1][i+1]+base*N+i-1)//(base*N+i))
    return low,high

def initial(x):
    return ([x*scale]*(N+1),[x*scale]*(N+1))

def value(pair,i=N):
    return (Q(pair[0][i],scale),Q(pair[1][i],scale))

def display(name,pair):
    print(name,*(str(x) for x in pair),[float(x) for x in pair])

w=initial(1)
upper=initial(4)
lower=initial(0)
for j in range(2,9):
    w=segment(w,w,j-1)
    if j<=4:
        upper,lower=segment(upper,lower,j-1),segment(lower,upper,j-1)
    if j==4:
        U8,V8=value(upper,0),value(lower,0)
        U9,V9=value(upper,N//2),value(lower,N//2)
    if j==7: c8=tuple(x-1 for x in value(w))
    if j==8: c9=tuple(x-1 for x in value(w))
for name in ['c8','c9','U8','V8','U9','V9']:
    display(name,globals()[name])
target=(c8[0]*U9[0]-V8[1],c8[1]*U9[1]-V8[0])
baseline=(c8[0]*c9[0],c8[1]*c9[1])
ratio=(target[0]/baseline[1],target[1]/baseline[0])
direct=(c8[0]*V9[0]-U8[1],c8[1]*V9[1]-U8[0])
for name in ['target','baseline','ratio','direct']:
    display(name,globals()[name])
assert ratio[1]<Q(9444,10000)
assert target[1]<Q(1336389,100000)
assert direct[0]>Q(1294248,100000)
