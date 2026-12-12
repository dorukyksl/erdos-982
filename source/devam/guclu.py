"""Genel n için teğet karşılaştırmasının yay içindeki türevleri ve 60°/120° koşulları."""
from itertools import combinations
from model_devam import formula, LESS


def strengthen(caps):
    f = formula(caps)
    n = sum(caps)
    a = (0,caps[0],caps[0]+caps[1])
    def lt(p,x,y): return f.var((LESS,p,x,y))
    def sector(p,x,h): return f.var(('sector at least',p,x,h))
    for i in range(3):
        u,v,w = a[i],a[(i+1)%3],a[(i+2)%3]
        arc = [(u+h)%n for h in range((v-u)%n+1)]
        for p,x,y in combinations(arc,3):
            g = (lt(u,w,v),lt(v,w,u)) # UV not a shortest support side
            f.add(*g,-sector(x,y,1)); f.add(*g,sector(x,p,2))
        # The two adjacent arc lengths can be interchanged when equal.
        if caps[i] == caps[(i+1)%3] and len(set(caps)) == 2:
            f.add(-lt(v,u,w))
    for step in (1,-1):
        for i,v in enumerate(a):
            u,w=a[(i-step)%3],a[(i+step)%3]
            uv=[(u+step*h)%n for h in range(((v-u)*step)%n+1)]
            vw=[(v+step*h)%n for h in range(1,((w-v)*step)%n+1)]
            for t,x in enumerate(uv[1:-1],start=1):
                for z in vw:
                    # If UW is a longest support side, angle XVZ > 60 degrees.
                    f.add(lt(u,w,v),lt(w,u,v),lt(x,v,z),lt(z,v,x))
                    # Crossing UY+PZ > UZ+PY transports the two earlier rules to P.
                    for p in uv[1:t]:
                        f.add(lt(u,w,v),lt(v,x,z),lt(p,x,z))
                        f.add(lt(v,x,w),lt(p,x,z))
    return f
