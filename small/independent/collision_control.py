"""Exact nonregular eight-vertex control with three equal distances at four pins.

Outer vertices make a square on the unit circle. The four diagonal vertices
are (±a,±a), a=(1+sqrt(7))/6. Work in the ordered quadratic ring Z[sqrt(7)],
scaling every coordinate by six. No trigonometric or floating-point test.
"""
from functools import cmp_to_key
from audit_model import formula, RANK, SHORTER


def subtract(a,b):return a[0]-b[0],a[1]-b[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def times(a,b):return a[0]*b[0]+7*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,k):return a[0]*k,a[1]*k
def sign(a):
    x,y=a
    if not x:return (y>0)-(y<0)
    if not y or (x>0)==(y>0):return (x>0)-(x<0)
    return ((x*x>7*y*y)-(x*x<7*y*y))*((x>0)-(x<0))
def cmp(a,b):return sign(subtract(a,b))
def vec(p,q):return subtract(q[0],p[0]),subtract(q[1],p[1])
def inner(v,w):return add(times(v[0],w[0]),times(v[1],w[1]))
def cross(v,w):return subtract(times(v[0],w[1]),times(v[1],w[0]))


def run():
    s=(1,1);t=(-1,-1);z=(0,0);r=(6,0);m=(-6,0)
    points=[(r,z),(s,s),(z,r),(t,s),(m,z),(t,t),(z,m),(s,t)]
    n=len(points)
    for i in range(n):
        for j in range(n):
            if j not in (i,(i+1)%n):
                assert sign(cross(vec(points[i],points[(i+1)%n]),vec(points[i],points[j])))>0
    lens={};ranks={};sectors={};counts=[]
    for p in range(n):
        rays={j:vec(points[p],points[j]) for j in range(n) if j!=p}
        u=rays[(p+1)%n]
        for j,v in rays.items():
            uv,uu,vv=inner(u,v),inner(u,u),inner(v,v)
            lens[p,j]=vv
            diff=sign(subtract(scale(times(uv,uv),4),times(uu,vv)))
            if sign(uv)>0 and diff>0:sct=0
            elif sign(uv)<0 and diff>=0:sct=2
            else:sct=1
            sectors[p,j]=sct
        row=sorted({lens[p,j] for j in rays},key=cmp_to_key(cmp));counts.append(len(row))
        for j in rays:ranks[p,j]=row.index(lens[p,j])
    assert counts==[4,3,4,3,4,3,4,3]
    for caps in [(4,2,2),(2,4,2),(2,2,4)]:
        for k in [3,4]:
            names,clauses=formula(caps,k);val={}
            for (typ,p,x,y),index in names.items():
                if typ==SHORTER:val[index]=cmp(lens[p,x],lens[p,y])<0
                elif typ==RANK:val[index]=ranks[p,x]>=y
                else:val[index]=sectors[p,x]>=y
            failed=sum(not any(val[abs(lit)]==(lit>0) for lit in clause) for clause in clauses)
            if (failed==0)!=(k==4):raise RuntimeError('nonregular octagon control failed')
            print(f'start=0 caps={caps} k={k} bad={failed} local counts={counts}')


if __name__=='__main__':run()
