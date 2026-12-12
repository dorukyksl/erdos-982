"""Thales diski üyeliği ve iki sabit uçtan uzaklık baskınlığı."""
from itertools import combinations,permutations

def add(f,caps):
    n=sum(caps);lt=lambda p,x,y:f.var(('distance to x less than distance to y',p,x,y)); inside=lambda q,a,b:f.var(('in diameter disk',q,min(a,b),max(a,b)))
    for a,b,c in combinations(range(n),3):
        for p,x,y in ((a,b,c),(b,a,c),(c,a,b)):
            g=inside(p,x,y)
            f.add(-g,lt(x,p,y));f.add(-g,lt(y,p,x))
    for p in range(n):
        arc=[(p+i)%n for i in range(1,n)]
        for i,j in combinations(range(n-1),2):
            x,y=arc[i],arc[j];g=inside(p,x,y)
            if i:f.add(-g,inside(p,arc[i-1],y))
            if j+1<len(arc):f.add(-g,inside(p,x,arc[j+1]))
        for a,b,c in combinations(arc,3):
            f.add(-inside(p,a,b),-inside(p,b,c))
            f.add(lt(p,a,b),lt(p,c,b),inside(b,a,c))
    for quad in combinations(range(n),4):
        f.add(*(inside(quad[i],quad[i-1],quad[(i+1)%4]) for i in range(4)))
        for a,b in combinations(quad,2):
            p,q=sorted(set(quad)-{a,b})
            for u,v in ((p,q),(q,p)):
                # u belongs to D_ab if v belongs and is no nearer than u to either endpoint.
                f.add(-inside(v,a,b),lt(a,v,u),lt(b,v,u),inside(u,a,b))
    start=0
    for size in caps:
        arc=[(start+i)%n for i in range(size+1)]
        for a,p,b in combinations(arc,3):f.add(inside(p,a,b))
        start+=size
