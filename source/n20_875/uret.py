"""(8,7,5) sertifika dallarının ilk veya bağımsız DIMACS formülünü üret."""
from pathlib import Path
from model875 import primary as cycle, independent as cycle_alt
from fdt875 import primary as fdt, independent as fdt_alt
from acilar875 import build as angles, independent as angles_alt
from son875 import primary as complete, independent as complete_alt

CASES=('side2','F12','T10','T02','R01')


def make(tag,dest,independent=False):
    if tag not in CASES:raise ValueError(tag)
    if tag=='side2':
        if independent:return cycle_alt(dest,2)
        f=cycle(2)
    elif tag=='F12':
        if independent:return fdt_alt(dest,1,2)
        f=fdt(1,2)
    elif tag=='R01':
        if independent:return complete_alt(dest)
        f=complete()
    else:
        a,b=map(int,tag[1:]);strict=a==0
        if independent:return angles_alt(dest,a,b,strict)
        f=angles(a,b,strict)
    f.write(dest);return len(f.variables),len(f.clauses)


if __name__=='__main__':
    import argparse
    arg=argparse.ArgumentParser(description=__doc__);arg.add_argument('dal',choices=CASES);arg.add_argument('cnf',type=Path);arg.add_argument('--bagimsiz',action='store_true');opts=arg.parse_args()
    print(*make(opts.dal,opts.cnf,opts.bagimsiz))
