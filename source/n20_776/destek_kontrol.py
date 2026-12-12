"""Çevrel disk ve 45 derece maddelerini düzenli ve rasyonel 20-genlerde denetle."""
from destek_modeli import CAPS,N,S,independent_ears,direct_rules
from bagimsiz import rational_points,determinants_and_distances
from itertools import combinations

def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sq(a):return dot(a,a)
def center(a,b,c):
    v,w=sub(b,a),sub(c,a);d=2*cross(v,w)
    return (a[0]+(sq(v)*w[1]-sq(w)*v[1])/d,a[1]+(v[0]*sq(w)-w[0]*sq(v))/d)

def marked(points,which):
    edges=set();tri=set()
    def visit(seq):
        if len(seq)<3:return
        a,c=seq[0],seq[-1];edges.add((a,c));options=[]
        for j,b in enumerate(seq[1:-1],1):
            if points:
                center0=center(points[a],points[b],points[c]);rr=sq(sub(points[a],center0));ok=all(sq(sub(q,center0))<=rr for q in points)
                enclosed=True
                for q in points:
                    v,w,z=(sub(points[i],q) for i in (a,b,c))
                    enclosed&=sq(v)*cross(w,z)-sq(w)*cross(v,z)+sq(z)*cross(v,w)>=0
                if ok!=enclosed:raise ValueError('Çevrel disk testleri farklı')
                if not ok:continue
            options.append(j)
        if not options:raise ValueError('Uygun çevrel disk yok')
        j=options[which%len(options)];tri.add((a,seq[j],c));visit(seq[:j+1]);visit(seq[j:])
    for root,size in zip(S,CAPS):visit([(root+i)%N for i in range(size+1)])
    if len(tri)!=N-3:raise ValueError('Eksik kap üçgenlemesi')
    return edges,tri

def run():
    poly=rational_points(CAPS);d=determinants_and_distances(poly,S)
    rules=list(independent_ears())+[[ (1,k) for k in c ] for c in direct_rules()]
    for pts,offset in ((None,0),(None,2),(poly,0)):
        edges,tri=marked(pts,offset)
        def truth(key):
            kind,*arg=key
            if kind=='diameter triangulation side':return tuple(arg) in edges
            if kind=='diameter triangulation triangle':return tuple(arg) in tri
            if kind=='distance to x less than distance to y':
                p,x,y=arg
                def val(q):return d[p][q] if pts else min((p-q)%N,(q-p)%N)
                return val(x)<val(y)
            p,x,h=arg
            if pts is None:return 3*((x-p)%N-1)>=N*h
            u,v=sub(pts[(p+1)%N],pts[p]),sub(pts[x],pts[p]);z=dot(u,v);ss=sq(u)*sq(v)
            return (z<=0 or 4*z*z<=ss) if h==1 else (z<0 and 4*z*z>=ss)
        if not all(any(truth(k)==(sign>0) for sign,k in c) for c in rules):raise ValueError('Geometri kontrol hatası')
        print('Rasyonel koordinatlar' if pts else 'Düzgün kirişler',offset,len(tri),len(rules),'geometri maddesi doğru')
if __name__=='__main__':run()
