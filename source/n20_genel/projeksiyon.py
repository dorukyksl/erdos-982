"""Her akut destek üçgeninin üç köşesinde derinlik ve yatay ilerleme kuralları."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'devam'))
from model_devam import LESS

def add_projection(f,caps):
    n=sum(caps); S=(0,caps[0],sum(caps[:2]));
    def lt(p,x,y):return f.var((LESS,p,x,y))
    for i,p in enumerate(S):
        a,b=S[(i-1)%3],S[(i+1)%3]
        left=[(p-j)%n for j in range(1,caps[(i-1)%3]+1)]
        right=[(p+j)%n for j in range(1,caps[i]+1)]
        def higher(x,y):return f.var(('projection depth lt',p,x,y))
        def outward(q):return f.var(('projection outward',p,q))
        for src,dst in ((left,right),(right,left)):
            own,opp=src[-1],dst[-1]
            for i0,(x,z) in enumerate(zip(src,src[1:])):
                # The opposite contact is at least as deep if |p,opp|>=|p,own|.
                f.add(lt(p,opp,own),outward(x),lt(opp,own,x))
                if z!=own:f.add(outward(x),-outward(z))
                for y in dst:
                    f.add(higher(x,y),higher(y,z))
                    f.add(higher(x,y),-outward(x),lt(y,x,z))
            # Any second contact u: t_u=r_u^2/(2R); in the disk t_x>=r_x^2/(2R).
            for x in src:
                f.add(lt(p,x,opp),-higher(x,opp));f.add(-lt(p,opp,x),higher(opp,x))
            # Support depths are exactly sorted by distance from p, handling equality too.
            f.add(-higher(own,opp),lt(p,own,opp))
        for x in left:
            for y in right:
                f.add(-higher(x,y),-higher(y,x))
                if x in S or y in S:continue
                for u,v in ((x,y),(y,x)):
                    # t_v-t_u has positive coefficients on r_v^2-r_u^2, Au^2-Av^2, Cu^2-Cv^2.
                    failures=[lt(p,v,u),lt(a,u,v),lt(b,u,v)]
                    f.add(*failures,-higher(v,u))
                    for strict in [lt(p,u,v),lt(a,v,u),lt(b,v,u)]:f.add(*failures,-strict,higher(u,v))
    return f


def independent_projection(caps):
    """İki uç yolunu ayrı izleyerek işaretli ve isimlendirilmiş maddeler üret."""
    from bagimsiz import path_avoiding
    S=(0,caps[0],caps[0]+caps[1]); n=sum(caps)
    def pos(*key):return (1,key)
    def neg(*key):return (-1,key)
    H='projection depth lt';D='projection outward'
    for i,p in enumerate(S):
        a,b=S[(i+2)%3],S[(i+1)%3]
        bands=(path_avoiding(n,p,a,b)[1:],path_avoiding(n,p,b,a)[1:])
        for side,other in (bands,bands[::-1]):
            e=side[-1];q=other[-1]
            for v in side:
                yield [neg(H,p,v,q),pos(LESS,p,v,q)]
                yield [pos(H,p,q,v),neg(LESS,p,q,v)]
            yield [pos(LESS,p,e,q),neg(H,p,e,q)]
            for v,z in zip(side,side[1:]):
                yield [pos(LESS,q,e,v),pos(D,p,v),pos(LESS,p,q,e)]
                if z!=e:yield [neg(D,p,z),pos(D,p,v)]
                for u in other:
                    yield [pos(H,p,v,u),pos(H,p,u,z)]
                    yield [neg(D,p,v),pos(H,p,v,u),pos(LESS,u,v,z)]
        for x in bands[0]:
            for y in bands[1]:
                yield [neg(H,p,y,x),neg(H,p,x,y)]
                if x in S or y in S:continue
                for lo,hi in ((x,y),(y,x)):
                    # Σ λ_i (d_i(lo)^2−d_i(hi)^2), with B weight of opposite sign.
                    fails=[pos(LESS,p,hi,lo),pos(LESS,a,lo,hi),pos(LESS,b,lo,hi)]
                    yield fails+[neg(H,p,hi,lo)]
                    for tt in [neg(LESS,p,lo,hi),neg(LESS,a,hi,lo),neg(LESS,b,hi,lo)]:
                        yield fails+[tt,pos(H,p,lo,hi)]


def tighten_projection(f,caps):
    """add_projection sonrasında yatayda içe giden son ekin iki yönlü sonuçlarını ekle."""
    S=(0,caps[0],caps[0]+caps[1]);n=sum(caps);k=n//2-1
    def lt(p,x,y):return f.var((LESS,p,x,y))
    for i,p in enumerate(S):
        left=[(p-j)%n for j in range(1,caps[(i-1)%3]+1)]
        right=[(p+j)%n for j in range(1,caps[i]+1)]
        for side,other in ((left,right),(right,left)):
            endpoint,opp=side[-1],other[-1]
            for j,(y,z) in enumerate(zip(side,side[1:])):
                outward=f.var(('projection outward',p,y))
                f.add(lt(p,opp,endpoint),outward,lt(opp,z,y))
                tail=len(side)-j-1
                f.add(lt(p,opp,endpoint),outward,-f.var(('rank at least',opp,endpoint,k-tail)))
                for x in other:
                    f.add(f.var(('projection depth lt',p,x,z)),outward,lt(x,z,y))
                    # AY<=AC forces y inward of endpoint's vertical line. All later vertices have greater
                    # outward coordinate than y, even if the intermediate maximum has already been crossed.
                    for end in side[j+1:]:
                        f.add(lt(p,opp,endpoint),lt(opp,endpoint,y),f.var(('projection depth lt',p,y,x)),lt(x,y,end))
    return f


def independent_tightening(caps):
    from bagimsiz import path_avoiding
    n=sum(caps);k=n//2-1;S=(0,caps[0],caps[0]+caps[1])
    def pos(*k):return (1,k)
    def neg(*k):return (-1,k)
    for i,p in enumerate(S):
        a,b=S[(i-1)%3],S[(i+1)%3]
        bands=(path_avoiding(n,p,a,b)[1:],path_avoiding(n,p,b,a)[1:])
        for band,other in (bands,bands[::-1]):
            v,w=band[-1],other[-1]
            for y in band[:-1]:
                later=band[band.index(y)+1:];z=later[0]
                miss=pos(LESS,p,w,v);step=pos('projection outward',p,y)
                yield [step,miss,pos(LESS,w,z,y)]
                yield [step,miss,neg('rank at least',w,v,k-len(later))]
                for x in other:
                    yield [step,pos(LESS,x,z,y),pos('projection depth lt',p,x,z)]
                for z in later:
                    for x in other:
                        yield [pos(LESS,x,y,z),pos('projection depth lt',p,y,x),pos(LESS,w,v,y),miss]
