"""Dağıtılmış (7,7,6) destek sırası sertifikalarını bağımsız modelde doğrula."""
from pathlib import Path
import argparse,gzip,os,shutil,subprocess,tempfile,time
from destek_modeli import ORDERS,prepare,cells,write_cell

def checked(command, marker):
    result=subprocess.run(list(map(str,command)),capture_output=True,text=True)
    lines=result.stdout.replace('\r','').splitlines()
    if result.returncode or marker not in lines:
        raise RuntimeError((result.stdout+result.stderr)[-2500:])
    return next((line.strip() for line in lines if 'lemmas in core using' in line),'VERIFIED')

D=Path(__file__).resolve().parent
MANDATORY={'long','mid','eqhi'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--sira',choices=ORDERS,action='append');args=p.parse_args()
    start=time.monotonic()
    with tempfile.TemporaryDirectory(prefix='erdos776-destek-') as tmp:
        root=Path(tmp)
        for name in ('drat-trim','lrat-check'):
            subprocess.run([os.environ.get('CC','cc'),'-O2',D.parent/'devam'/'kaynak'/(name+'.c'),'-o',root/name],check=True)
        for order in args.sira or list(ORDERS):
            bank=D/'destek_sertifika'/order;available={i.name.partition('.')[0]:i for i in bank.glob('*.brat.gz')}
            valid={''.join(map(str,t)):t for t in cells(order)}
            if set(available)-set(valid):raise ValueError('Bilinmeyen sertifika')
            if (order in MANDATORY or (order=='eqlo' and (available or args.sira))) and set(available)!=set(valid):raise ValueError('Zorunlu destek durumunda eksik sertifika')
            if not available:
                print(order,'0/',len(valid),'sertifika',flush=True);continue
            data=prepare(order)
            for code,src in sorted(available.items()):
                write_cell(root/'ind.cnf',order,valid[code],data,True)
                with gzip.open(src,'rb') as inp,(root/'trace.bin').open('wb') as out:shutil.copyfileobj(inp,out)
                core=checked([root/'drat-trim',root/'ind.cnf',root/'trace.bin','-i','-U','-w','-L',root/'iz.lrat'],'s VERIFIED')
                checked([root/'lrat-check',root/'ind.cnf',root/'iz.lrat'],'c VERIFIED');print(order,code,core,'LRAT VERIFIED',flush=True)
            print(order,len(available),'/',len(valid),'hücre doğrulandı.',flush=True)
    print(f'Toplam süre {time.monotonic()-start:.2f} saniye.')
