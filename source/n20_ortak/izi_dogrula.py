from pathlib import Path
import gzip,os,shutil,subprocess,tempfile,time
from ucgenleme import independent,ROOT


def checked(args,marker=None):
    r=subprocess.run(list(map(str,args)),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    lines=r.stdout.decode(errors='replace').replace('\r','\n').splitlines()
    if r.returncode or (marker is not None and marker not in lines):raise RuntimeError('\n'.join(lines[-18:]))
    return lines


def verify(caps,kind,proof):
    with tempfile.TemporaryDirectory(prefix='982-en-buyuk-disk-') as path:
        t=Path(path);data=t/'bagimsiz.cnf'; n,m=independent(caps,kind,data);print('İki ayrı madde üretimi aynı',caps,kind,n,m,flush=True)
        with gzip.open(proof,'rb') as src,(t/'kanit.bin').open('wb') as dst:shutil.copyfileobj(src,dst,1<<20)
        for name in ('drat-trim','lrat-check'):checked([os.environ.get('CC','cc'),'-O3','-std=c99',ROOT/'devam'/'kaynak'/(name+'.c'),'-o',t/name])
        start=time.monotonic();logs=checked([t/'drat-trim',data,t/'kanit.bin','-i','-w','-L',t/'gerekce.lrat'],'s VERIFIED')
        for line in logs:
            if 'lemmas in core' in line or line=='s VERIFIED':print(line.strip(),flush=True)
        checked([t/'lrat-check',data,t/'gerekce.lrat'],'c VERIFIED');print('c VERIFIED',round(time.monotonic()-start,2),'saniye',flush=True)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('caps',nargs=3,type=int);p.add_argument('kind',choices=('strict','tie_short','tie_long'));p.add_argument('proof',type=Path);q=p.parse_args();verify(tuple(q.caps),q.kind,q.proof)
