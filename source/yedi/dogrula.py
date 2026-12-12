"""Python ve C++17 ile, çözümleyici kullanmadan her çıkarımı yeniden denetle."""
import gzip
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
from model774 import build, controls, independent_formula

ROOT=Path(__file__).resolve().parent


def run(command):
    subprocess.run(list(map(str, command)),check=True)


def main():
    start=time.monotonic()
    with tempfile.TemporaryDirectory(prefix='erdos774-') as directory:
        tmp=Path(directory)
        orig=tmp/'ana.cnf'; alt=tmp/'bagimsiz.cnf'; rup=tmp/'refutation.rup'
        build().write(orig)
        variables,clauses=independent_formula(alt)
        print(f'{variables} değişken, {clauses} madde; iki üretim eşleşti.',flush=True)
        print(f'{controls()} geometri maddesi iki kesin kontrolden geçti.',flush=True)
        with gzip.open(ROOT/'774.rup.gz','rb') as src, rup.open('wb') as out:
            shutil.copyfileobj(src,out)
        for name in ('check_rup','hint_producer','semantic_rup'):
            run([os.environ.get('CXX','c++'),'-O3','-std=c++17',ROOT/'kaynak'/f'{name}.cpp','-o',tmp/name])
        run([tmp/'check_rup',orig,rup])
        run([tmp/'hint_producer',alt,rup,tmp/'gerekceler'])
        run([tmp/'semantic_rup',alt,rup,tmp/'gerekceler'])
    print(f'İki doğrulama tamamlandı. Süre {time.monotonic()-start:.2f} saniye.',flush=True)


if __name__=='__main__':
    main()
