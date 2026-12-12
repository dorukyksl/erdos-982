"""Önceki paylaşılan tabanla, eşkenar (7,7,6) alt yapraklarını iki denetleyiciyle doğrula."""
import argparse,gzip,os,shutil,subprocess,tempfile
from pathlib import Path
from time import monotonic
from eskenar_modeli import cases,prepare,independent
import ikiz_modeli

ROOT=Path(__file__).resolve().parent


def call(args,needle=None):
    result=subprocess.run(list(map(str,args)),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    text=result.stdout.decode('utf-8',errors='replace').replace('\r','\n')
    if result.returncode or (needle is not None and needle not in text):raise RuntimeError(text[-3000:])
    return text


def main():
    cli=argparse.ArgumentParser();cli.add_argument('--hepsi',action='store_true');cli.add_argument('--dal');cli.add_argument('--aile',choices=('eskenar','uzun','kisa'),default='eskenar');args=cli.parse_args()
    allowed=cases() if args.aile=='eskenar' else ikiz_modeli.cases(args.aile)
    directory=ROOT/('sertifikalar' if args.aile=='eskenar' else 'ikiz_'+args.aile)
    labels={''.join(map(str,c)) for c in allowed}; files={p.name[:3]:p for p in directory.glob('*.brat.gz')}
    if not set(files)<=labels:raise ValueError('Bilinmeyen yaprak')
    if args.hepsi and labels!=set(files):raise ValueError(f'Eksik yapraklar {sorted(labels-set(files))}')
    tasks=[args.dal] if args.dal else sorted(files)
    if not tasks:raise ValueError('Sertifika yok')
    with tempfile.TemporaryDirectory(prefix='erdos776-eq-') as tmp:
        t=Path(tmp); f,base=prepare(t); kits=ROOT.parent/'devam'/'kaynak'
        for name in ('drat-trim','lrat-check'):call([os.environ.get('CC','cc'),'-std=c99','-O3',kits/(name+'.c'),'-o',t/name])
        for key in tasks:
            start=monotonic(); case=tuple(map(int,key));model=t/'yaprak.cnf';proof=t/'cekirdek.bin';lrat=t/'gerekce.lrat'
            counts=independent(case,f,base,model) if args.aile=='eskenar' else ikiz_modeli.independent(args.aile,case,f,base,model)
            nvars,nclauses=counts
            with gzip.open(files[key],'rb') as src,proof.open('wb') as out:shutil.copyfileobj(src,out,1<<20)
            report=call([t/'drat-trim',model,proof,'-i','-U','-L',lrat],'s VERIFIED')
            if '0 RAT lemmas in core' not in report:raise ValueError('RUP bekleniyordu')
            call([t/'lrat-check',model,lrat],'c VERIFIED')
            print(f'{key}: {nvars} değişken, {nclauses} madde, RUP ve LRAT doğrulandı. {monotonic()-start:.2f} s',flush=True)
    print(f'{len(tasks)} yaprak geçti.')


if __name__=='__main__':main()
