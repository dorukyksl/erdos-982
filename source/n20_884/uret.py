"""İsteğe bağlı yeniden arama. Doğrulama için python-sat gerekmiyor."""
import argparse
import gzip
import shutil
from time import monotonic
from pathlib import Path
import pysolvers
from pysat.solvers import Cadical195
from model884 import branches,make


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('g',type=int);cli.add_argument('h',type=int)
    cli.add_argument('cikti',type=Path)
    args=cli.parse_args()
    if (args.g,args.h) not in branches():cli.error('0 ≤ g ≤ h ≤ 8 olmalı')
    f=make(args.g,args.h);start=monotonic()
    with Cadical195(bootstrap_with=f.clauses,with_proof=True) as solver:
        if solver.solve() is not False:raise RuntimeError('Bu yaprak reddedilmedi')
        pysolvers.flushpr(solver.prfp)
        solver.prfile.seek(0)
        with gzip.open(args.cikti,'wb',compresslevel=3) as out:shutil.copyfileobj(solver.prfile,out,1024*1024)
        print(f'Çelişki, {monotonic()-start:.2f}s',solver.accum_stats())


if __name__=='__main__':main()
