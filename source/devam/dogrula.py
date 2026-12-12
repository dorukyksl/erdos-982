"""Tam kanıtları yeniden üret ve iki bağımsız denetleyiciyle doğrula. Python 3 + C99."""
import argparse
import gzip
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from time import monotonic
from bagimsiz import compare_and_write
from model_devam import formula
from guclu import strengthen

ROOT = Path(__file__).resolve().parent


def command(args):
    result = subprocess.run(list(map(str,args)),text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(result.stdout[-3500:])
    return result.stdout.replace('\r','').splitlines()


def verify(tag, tmp, trim, replay):
    strong = tag.startswith('G')
    caps = tuple(map(int,tag.removeprefix('G').split('-')))
    f = strengthen(caps) if strong else formula(caps)
    independent = tmp/'bagimsiz.cnf'
    variables, clauses, extra = compare_and_write(caps,strong,f,independent)
    del f
    proof = tmp/'iz.bin'
    with gzip.open(ROOT/'sertifikalar'/(tag+'.brat.gz'),'rb') as src, proof.open('wb') as out:
        shutil.copyfileobj(src,out)
    lrat = tmp/'iz.lrat'
    stamp = monotonic()
    drat = command([trim,independent,proof,'-i','-U','-L',lrat])
    if 's VERIFIED' not in drat or not any('0 RAT lemmas in core' in line for line in drat):
        raise ValueError('\n'.join(drat[-15:]))
    audited = command([replay, independent, lrat])
    if 'c VERIFIED' not in audited:
        raise ValueError('\n'.join(audited[-10:]))
    print(f'{tag}: {variables} değişken, {clauses} madde, {extra} ek koşul. '+
          f'Bağımsız CNF, iki geometri kontrolü, DRAT ve LRAT geçti ({monotonic()-stamp:.2f} s).',flush=True)
    for line in drat:
        if 'lemmas in core using' in line: print(line.strip(),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dallar',nargs='*',help='Örneğin G6-6-6 veya 9-9-2')
    options=parser.parse_args()
    expected={'G6-6-6','9-9-2','9-8-3','G9-7-4','G9-6-5'}
    if not options.dallar and expected!={p.name.split('.')[0] for p in (ROOT/'sertifikalar').glob('*.brat.gz')}:
        raise ValueError('Sertifika listesi uyuşmuyor')
    if not set(options.dallar)<=expected:raise ValueError('Bilinmeyen dal')
    with tempfile.TemporaryDirectory(prefix='erdos982-devam-') as scratch:
        tmp=Path(scratch)
        trim,replay=tmp/'drat-trim',tmp/'lrat-check'
        for name,exe in [('drat-trim',trim),('lrat-check',replay)]:
            command([os.environ.get('CC','cc'),'-std=c99','-O2',ROOT/'kaynak'/(name+'.c'),'-o',exe])
        for tag in options.dallar or sorted(expected): verify(tag,tmp,trim,replay)


if __name__=='__main__': main()
