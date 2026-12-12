from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'devam'))
from guclu import strengthen
from model_devam import LESS

def make(caps, grade=1):
    f=strengthen(caps); n=sum(caps);limit=n//2-1
    def lt(p,x,y):return f.var((LESS,p,x,y))
    def sector(p,x,h):return f.var(('sector at least',p,x,h))
    def obtuse(p,x,y):return f.var(('angle at least 90',p,min(x,y),max(x,y)))
    # All new flags can be assigned from the actual oriented geometry.
    for p in range(n):
        rays=[(p+j)%n for j in range(1,n)]; first=rays[0]
        for j,k in combinations(range(n-1),2):
            x,y=rays[j],rays[k];o=obtuse(p,x,y)
            f.add(-o,lt(x,p,y));f.add(-o,lt(y,p,x))
            f.add(-o,sector(p,y,1));f.add(-o,-sector(p,x,1),sector(p,y,2));f.add(-o,-sector(p,x,2))
            if j:
                f.add(-o,obtuse(p,rays[j-1],y)); f.add(-o,-obtuse(p,first,x))
            if k+1<len(rays): f.add(-o,obtuse(p,x,rays[k+1]))
    for quad in combinations(range(n),4):
        if grade>=1:
            f.add(*(obtuse(p,quad[j-1],quad[(j+1)%4]) for j,p in enumerate(quad)))
        for i in range(4):
            p,a,b,c=quad[i:]+quad[:i];g=(lt(p,a,b),lt(p,c,b));o=obtuse(b,a,c)
            f.add(*g,o)
            # A valley and an aperture < 120 degrees at p force an angle > 120 at b.
            if grade>=2:
                for fail in (-sector(p,a,1), sector(p,c,2)):
                    f.add(*g,fail,-sector(b,c,1));f.add(*g,fail,sector(b,a,2))
    st=0;A=(0,caps[0],sum(caps[:2]))
    for length in caps:
        s=[(st+j)%n for j in range(length+1)]
        for a,b,c in combinations(s,3):f.add(obtuse(b,a,c))
        st+=length
    for j,p in enumerate(A): f.add(-obtuse(p,A[j-1],A[(j+1)%3]))
    for start in range(n):
        for size in range(limit+1,n):
            end=(start+size)%n
            f.add(*(-obtuse((start+h)%n,start,end) for h in range(1,size)))
    return f
