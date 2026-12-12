"""Ortak model ve bağımsız madde üretimiyle paketlenmiş tüm yaprakların tam denetimi."""
import argparse
import gzip
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from time import monotonic
from model884 import branches, independent, prepare

ROOT=Path(__file__).resolve().parent


def execute(args,expected=None):
    proc=subprocess.run(list(map(str,args)),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    out=proc.stdout.decode('utf-8',errors='replace').replace('\r','\n')
    if proc.returncode or (expected is not None and expected not in out):
        raise RuntimeError(out[-4000:])
    return out


def tags():
    result={}
    for path in (ROOT/'sertifikalar').glob('*.brat.gz'):
        g,h=map(int,path.name.split('.')[0].split('-'))
        if (g,h) not in branches():raise ValueError(f'Geçersiz yaprak {path.name}')
        result[g,h]=path
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--dal',nargs=2,type=int,metavar=('g','h'))
    parser.add_argument('--hepsi',action='store_true',help='45 yaprağın tamamı zorunlu')
    opt=parser.parse_args(); files=tags()
    if opt.hepsi and set(files)!=set(branches()):
        raise RuntimeError(f'Pakette eksik yapraklar {sorted(set(branches())-set(files))}')
    subset=[tuple(opt.dal)] if opt.dal is not None else sorted(files)
    if not subset:raise RuntimeError('Sertifika bulunamadı')
    with tempfile.TemporaryDirectory(prefix='erdos884-') as temp:
        t=Path(temp);f,base=prepare(t)
        roots=ROOT.parent/'devam'/'kaynak'; trim=t/'trim';checker=t/'replay'
        for name,exe in [('drat-trim',trim),('lrat-check',checker)]:
            execute([os.environ.get('CC','cc'),'-O3','-std=c99',roots/(name+'.c'),'-o',exe])
        for g,h in subset:
            start=monotonic();cnf=t/'yaprak.cnf';proof=t/'iz.bin';lrat=t/'gerekceler.lrat'
            n,m=independent(f,g,h,base,cnf)
            with gzip.open(files[g,h],'rb') as inp,proof.open('wb') as out:
                shutil.copyfileobj(inp,out,1024*1024)
            record=execute([trim,cnf,proof,'-i','-U','-L',lrat],'s VERIFIED')
            if '0 RAT lemmas in core' not in record: raise ValueError('Yalnız RUP bekleniyordu')
            execute([checker,cnf,lrat],'c VERIFIED')
            core=next(line.strip() for line in record.splitlines() if 'lemmas in core using' in line)
            print(f'{g}-{h} {n} değişken, {m} madde. DRAT ve LRAT geçti. {monotonic()-start:.2f}s. {core}',flush=True)
    print(f'{len(subset)} yaprak yeniden doğrulandı.',flush=True)


if __name__=='__main__':main()
