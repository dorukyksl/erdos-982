"""Biteni noktası p'deki açısal orta dikmelerin kesin sırası."""
from itertools import combinations

def add(f,caps,pins):
    n=sum(caps);lt=lambda p,x,y:f.var(('distance to x less than distance to y',p,x,y))
    for p in pins:
        around=[(p+i)%n for i in range(1,n)];mid=lambda a,b,c,t:f.var(('fan midpoint relation',p,a,b,c,t))
        for i,j,k in combinations(range(n-1),3):
            a,b,c=around[i],around[j],around[k];left,right=mid(a,b,c,0),mid(a,b,c,1)
            f.add(-left,-right)
            for ii,jj,kk,which in ((i+1,j,k,0),(i,j,k+1,0),(i,j+1,k,1)):
                if ii<jj<kk<n-1:
                    t=mid(around[ii],around[jj],around[kk],which)
                    f.add(right if which==0 else left,t)
            for x,y,closer,further in ((a,c,left,right),(c,a,right,left)):
                ab,ba=lt(p,x,y),lt(p,y,x);xy,yx=lt(b,x,y),lt(b,y,x)
                f.add(ab,ba,-closer,xy);f.add(ab,ba,-xy,closer)
                outer=lt(p,x,b)  # pq>px
                f.add(ba,outer,-closer,xy);f.add(ba,outer,further,-yx)
                f.add(-ab,outer,further,xy)
