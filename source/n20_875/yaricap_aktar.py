from itertools import combinations

def add(f,caps,wide=False):
    n=sum(caps);S=(0,caps[0],sum(caps[:2]));lt=lambda p,x,y:f.var(('distance to x less than distance to y',p,x,y))
    for g,size in enumerate(caps):
        arc=[(S[g]+h)%n for h in range(size+1)];sup=S[(g+2)%3]
        for i,j in combinations(range(size+1),2):
            if j-i<2:continue
            a,c=arc[i],arc[j];root=j-i==size;outside=set(range(n))-set(arc[i:j+1]);edge=f.var(('diameter triangulation side',a,c))
            for bidx in range(i+1,j):
                b=arc[bidx];node=f.var(('diameter triangulation triangle',a,b,c))
                for v,w,xx in ((a,c,arc[i+1:bidx]),(c,a,arc[bidx+1:j])):
                    for x in xx:
                        for z in sorted(outside|{w}):f.add(-node,lt(b,w,x),lt(v,x,z),lt(b,x,z))
            if not root and (not wide or j-i<4):continue
            for u,v,direction in ((a,c,1),(c,a,-1)):
                for w in sorted(outside if wide else {sup}):
                    guards=[] if root and w==sup else [f.var(('in diameter disk',w,min(u,v),max(u,v)))]
                    if not root:guards.append(-edge)
                    for x in arc[i+1:j]:
                        for step in range(1,((w-v)*direction)%n+1):
                            z=(v+direction*step)%n
                            f.add(*guards,lt(u,w,x),lt(v,x,z),lt(u,x,z))
