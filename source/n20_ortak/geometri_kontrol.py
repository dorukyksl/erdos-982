"""Ek geometrik koşulları gerçek çokgenlerde doğrula. Tüm işlemler tam aritmetiktir."""
from fractions import Fraction as F
from itertools import combinations
from ucgenleme import first, parameters
import fdt_kontrol as audit
from model875 import LESS, strengthen
from bagimsiz import determinants_and_distances


def polygon(caps,kind):
    supports={'strict':((F(1),F(0)),(F(-12,13),F(5,13)),(F(0),F(-1))),
              'tie_short':((F(5,13),F(-12,13)),(F(5,13),F(12,13)),(F(-1),F(0))),
              'tie_long':((F(-3,5),F(-4,5)),(F(1),F(0)),(F(-3,5),F(4,5)))}[kind]
    pts=[]
    for i,width in enumerate(caps):
        a,b=supports[i];c,d=supports[(i+1)%3];end=(a*d-b*c)/(1+a*c+b*d)
        for j in range(width):
            t=end*j/width; co,si=(1-t*t)/(1+t*t),2*t/(1+t*t); rho=1-F(j*j,10**8)
            pts.append((rho*(a*co-b*si),rho*(a*si+b*co)))
    return pts


def check(caps,kind):
    n=sum(caps);sup=parameters(caps);audit.CAPS=caps;audit.N=n;audit.SUP=sup
    original=first(caps,kind);base_size=len(strengthen(caps).clauses)
    for title,pts,pick in (('düzgün-1',None,0),('düzgün-2',None,2),('rasyonel',polygon(caps,kind),0)):
        edges,faces=audit.split_tree(pts,pick);assert len(faces)==n-3
        ds=determinants_and_distances(pts,sup) if pts else None
        truth={}
        for key,index in original.variables.items():
            label,*args=key
            if label=='diameter triangulation side':val=tuple(args) in edges
            elif label=='diameter triangulation triangle':val=tuple(args) in faces
            elif label==LESS:
                p,x,y=args
                val=ds[p][x]<ds[p][y] if pts else min((x-p)%n,(p-x)%n)<min((y-p)%n,(p-y)%n)
            elif label=='sector at least':
                p,x,h=args
                if pts:
                    u=audit.sub(pts[(p+1)%n],pts[p]);v=audit.sub(pts[x],pts[p]);d=audit.dot(u,v);norm=audit.norm(u)*audit.norm(v)
                    val=(d<=0 or 4*d*d<=norm) if h==1 else (d<0 and 4*d*d>=norm)
                else:val=3*((x-p)%n-1)>=n*h
            elif label=='fan midpoint relation':
                p,a,b,c,d=args;s=audit.midpoint(pts,p,a,b,c) if pts else (a-p)%n+(c-p)%n-2*((b-p)%n)
                val=s>0 if d==0 else s<0
            elif label=='in diameter disk':
                p,a,b=args;val=ds[p][a]+ds[p][b]<=ds[a][b] if pts else 2*abs((a-p)%n-(b-p)%n)>=n
            else:continue
            truth[index]=val
        checked=original.clauses[base_size:] if pts else original.clauses[base_size:-5]
        assert all(any(truth[abs(v)]==(v>0) for v in cl) for cl in checked)
        print(caps,kind,title,'üçgen',len(faces),'doğru ek madde',len(checked),flush=True)

if __name__=='__main__':
    for caps,kinds in (((8,6,6),('strict','tie_short')),((7,7,6),('strict','tie_short','tie_long'))):
        for kind in kinds:check(caps,kind)
