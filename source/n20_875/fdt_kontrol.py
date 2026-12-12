from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'devam'))
from bagimsiz import rational_points,determinants_and_distances
from model_devam import LESS
from fdt875 import primary, strengthen
CAPS=(8,7,5);N=sum(CAPS);SUP=(0,8,15)

def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def norm(x):return dot(x,x)
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def center(a,b,c):
    u,v=sub(b,a),sub(c,a);den=2*det(u,v)
    return a[0]+(v[1]*norm(u)-u[1]*norm(v))/den,a[1]+(u[0]*norm(v)-v[0]*norm(u))/den

def inside_via_det(a,b,c,p):
    u,v,w=sub(a,p),sub(b,p),sub(c,p)
    return norm(u)*det(v,w)-norm(v)*det(u,w)+norm(w)*det(u,v)>=0

def split_tree(pts=None,rot=0):
    side=set();tri=set()
    def add(arc):
        if len(arc)<3:return
        i,k=arc[0],arc[-1];side.add((i,k));opts=[]
        for h,j in enumerate(arc[1:-1],1):
            if pts:
                cen=center(pts[i],pts[j],pts[k]);r2=norm(sub(cen,pts[i]));a=all(norm(sub(cen,p))<=r2 for p in pts);b=all(inside_via_det(pts[i],pts[j],pts[k],p) for p in pts)
                assert a==b
                if not a:continue
            opts.append(h)
        assert opts
        h=opts[rot%len(opts)];tri.add((i,arc[h],k));add(arc[:h+1]);add(arc[h:])
    for i,cap in enumerate(CAPS):add([(SUP[i]+s)%N for s in range(cap+1)])
    return side,tri

def sign(x):return (x>0)-(x<0)

def midpoint(pts,p,a,b,c):
    u,v,w=(sub(pts[i],pts[p]) for i in (a,b,c));x,y=dot(u,v),dot(v,w)
    if sign(x)!=sign(y):return sign(x)-sign(y)
    return sign(x)*sign(x*x*norm(w)-y*y*norm(u))

def check():
    from son875 import primary as full_model
    formula=full_model(); offset=len(strengthen(CAPS).clauses); new=formula.clauses[offset:-5]
    xy=rational_points(CAPS); ds=determinants_and_distances(xy,SUP)
    for kind,pts,rot in [('duzgun0',None,0),('duzgun2',None,2),('rasyonel',xy,0)]:
        sides,faces=split_tree(pts,rot); vals=[False]*(len(formula.variables)+1)
        def d(x,y):return ds[x][y] if pts else min((x-y)%N,(y-x)%N)
        for key,num in formula.variables.items():
            t,*v=key
            if t=='diameter triangulation side':val=tuple(v) in sides
            elif t=='diameter triangulation triangle':val=tuple(v) in faces
            elif t==LESS:p,x,y=v;val=d(p,x)<d(p,y)
            elif t=='sector at least':
                p,x,h=v
                if pts:
                    a=sub(pts[(p+1)%N],pts[p]);b=sub(pts[x],pts[p]);z=dot(a,b);k=norm(a)*norm(b)
                    val=(z<=0 or 4*z*z<=k) if h==1 else (z<0 and 4*z*z>=k)
                else:val=3*((x-p)%N-1)>=N*h
            elif t=='in diameter disk':
                p,a,b=v
                val=dot(sub(pts[a],pts[p]),sub(pts[b],pts[p]))<=0 if pts else 2*abs((a-p)%N-(b-p)%N)>=N
            elif t=='fan midpoint relation':
                p,a,b,c,direction=v
                result=midpoint(pts,p,a,b,c) if pts else (a-p)%N+(c-p)%N-2*((b-p)%N)
                val=result>0 if direction==0 else result<0
            else:continue
            vals[num]=val
        assert len(faces)==N-3
        for clause in new:
            assert any(vals[abs(l)]==(l>0) for l in clause)
        print(kind,len(faces),len(new),'ek madde doğru')
if __name__=='__main__':check()
