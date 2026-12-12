"""Geometrik olarak zorunlu karşılaştırmaları sonlu rank modeline ekle."""
from pathlib import Path
import sys

# Dağıtılan pakette ortak model ana dizindeki devir/proof/ altındadır.
BASE = Path(__file__).resolve().parent
for path in (BASE.parent / 'devir' / 'proof', BASE.parent / 'devir' / 'Erdos_982_Codex_Devir' / 'proof'):
    if (path / 'model.py').is_file():
        sys.path.insert(0, str(path))
        break
from model import build

LESS = 'distance to x less than distance to y'


def formula(caps):
    f = build(caps)
    n = sum(caps)
    support = (0, caps[0], caps[0] + caps[1])

    def lt(p, x, y):
        return f.var((LESS, p, x, y))

    for step in (1, -1):
        for i, v in enumerate(support):
            u, w = support[(i-step) % 3], support[(i+step) % 3]
            first = [(u+step*j) % n for j in range(1, ((v-u)*step) % n)]
            second = [(v+step*j) % n for j in range(1, ((w-v)*step) % n+1)]
            for x in first:
                # |VW| >= |VU| => |XW| > |XU| (merkezî yönde izdüşüm).
                f.add(lt(v,w,u), lt(x,u,w))
                # Temas W iki merkezden aynı anda uzaklaştırılamaz.
                f.add(lt(u,x,w), lt(v,x,w))
                for z in second:
                    # Teğet-kiriş ve azalan kosinüs fonksiyonu.
                    f.add(lt(u,w,v), lt(v,x,z), lt(u,x,z))
                    # |VX| >= |VW| => |UX| < |UZ|.
                    f.add(lt(v,x,w), lt(u,x,z))
    if caps[0] == caps[2]:
        a,b,c = support
        # Eşit kap uzunluklarında desteklerin her permütasyonu mümkündür.
        # Yedi-koşu eklenmez; AB >= BC >= CA seçilebilir.
        f.add(-lt(b,a,c))
        f.add(-lt(c,b,a))
    return f
