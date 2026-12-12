"""Yönlü projeksiyonları ve daralmış birim çember çokgenlerini Q(√3)'te denetle."""
from fractions import Fraction as F
from dataclasses import dataclass
from itertools import combinations
from types import SimpleNamespace
from projeksiyon import add_projection, independent_projection, tighten_projection, independent_tightening
from collections import Counter
from eskenar_modeli import CAPS,S,independent_rules,HEIGHT,STEP,LESS


@dataclass(frozen=True)
class Q:
    a:F=F(0)
    b:F=F(0)
    def __add__(self,y):return Q(self.a+y.a,self.b+y.b)
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,y):return self+(-y)
    def __mul__(self,y):return Q(self.a*y.a+3*self.b*y.b,self.a*y.b+self.b*y.a)
    def __truediv__(self,y):
        z=self*Q(y.a,-y.b);d=y.a*y.a-3*y.b*y.b
        return Q(z.a/d,z.b/d)
    def sign(self):
        a,b=self.a,self.b
        if a==0:return (b>0)-(b<0)
        if b==0 or (a>0)==(b>0):return (a>0)-(a<0)
        s=(a*a>3*b*b)-(a*a<3*b*b)
        return s if a>0 else -s


ONE=Q(F(1));ZERO=Q();O=(ZERO,ZERO)

def prod(p,q):return p[0]*q[0]+p[1]*q[1]
def det(p,q):return p[0]*q[1]-p[1]*q[0]
def sub(p,q):return p[0]-q[0],p[1]-q[1]
def rotate(p,c,s):return p[0]*c-p[1]*s,p[0]*s+p[1]*c

def sample(equi,shrink):
    if equi: anchors=[(ONE,ZERO),(Q(F(-1,2)),Q(F(0),F(1,2))),(Q(F(-1,2)),Q(F(0),F(-1,2)))]
    else: anchors=[(ONE,ZERO),(Q(F(-3,5)),Q(F(4,5))),(Q(F(-5,13)),Q(F(-12,13)))]
    points=[]
    for i,m in enumerate(CAPS):
        p,q=anchors[i],anchors[(i+1)%3]; angle=det(p,q)/(ONE+prod(p,q))
        for j in range(m):
            t=angle*Q(F(j,m));u,v=rotate(p,(ONE-t*t)/(ONE+t*t),(t+t)/(ONE+t*t))
            rho=ONE-Q(F((i+1)*(j+1)**2,10**8)) if shrink and j else ONE
            points.append((rho*u,rho*v))
    return points


def main():
    # 9 kapasiteli satırın kuyruk yasağını bütün sıra listeleriyle say.
    for length in range(1,9):
        for endpoint in range(9):
            possible=any(row[0]==endpoint for row in combinations(range(9),length+1))
            assert possible==(endpoint<9-length)
    extra=[]; ids={}
    def var(k):return ids.setdefault(k,len(ids)+1)
    add_projection(SimpleNamespace(var=var, add=lambda *row:extra.append(row)),CAPS)
    tighten_projection(SimpleNamespace(var=var, add=lambda *row:extra.append(row)),CAPS)
    flip={v:k for k,v in ids.items()}
    symbolic=[[(lit>0,flip[abs(lit)]) for lit in row] for row in extra]
    other=[[(sgn>0,key) for sgn,key in row] for row in list(independent_projection(CAPS))+list(independent_tightening(CAPS))]
    if Counter(tuple(sorted(row)) for row in symbolic)!=Counter(tuple(sorted(row)) for row in other):
        raise RuntimeError('İki projeksiyon modeli farklı maddeler verdi')
    specific=[[(sgn>0,key) for sgn,key in row] for row in independent_rules()]
    for equi,shrink in [(True,False),(True,True),(False,False),(False,True)]:
        pts=sample(equi,shrink);assert all(det(sub(q,p),sub(r,p)).sign()>0 for p,q,r in combinations(pts,3))
        rr=[prod(p,p) for p in pts];assert all((v-ONE).sign()<=0 for v in rr)
        if shrink:assert [i for i,v in enumerate(rr) if v==ONE]==list(S)
        assert all(det(pts[p],pts[q]).sign()>0 for p,q in zip(S,S[1:]+S[:1]))
        ds=[[prod(sub(x,y),sub(x,y)) for y in pts] for x in pts]
        depths={(p,q):ONE-prod(pts[p],pts[q]) for p in S for q in range(len(pts))}
        horiz2={(p,q):det(pts[p],pts[q])*det(pts[p],pts[q]) for p in S for q in range(len(pts))}
        def truth(key):
            kind,p,x,*y=key
            if kind==LESS:return (ds[p][x]-ds[p][y[0]]).sign()<0
            if kind=='rank at least':
                # Kontrolün serbest sıra kapasitesi 19; yeni cutda indeks 9'luk varsayıma aittir.
                # Bu satırı aşağıdaki k=19 uyarlamasıyla değerlendir.
                actual=len(set(d for j,d in enumerate(ds[p]) if j!=p and (d-ds[p][x]).sign()<0))
                return actual>=19-9+y[0]
            if kind in (HEIGHT,'projection depth lt'):return (depths[p,x]-depths[p,y[0]]).sign()<0
            assert kind in (STEP,'projection outward')
            step=1 if (x-p)%20<10 else -1
            return (horiz2[p,x]-horiz2[p,(x+step)%20]).sign()<0
        tested=symbolic+specific if equi else symbolic
        for row in tested:
            if not any(truth(k)==positive for positive,k in row):raise ValueError((equi,shrink,row))
        print(f'eşkenar={equi}, içe_çekim={shrink}, {len(tested)} geometri maddesi kesin olarak sağlandı.')


if __name__=='__main__':main()
