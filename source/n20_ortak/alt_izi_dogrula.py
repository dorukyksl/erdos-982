"""Kısa taban ve sıkı sıra için dağıtılan çekirdekleri bağımsız CNF'de tekrar denetle."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import gzip,os,shutil,sys,tempfile,time
from pathlib import Path
from ucgenleme import independent,ROOT
from izi_dogrula import checked
import b_776,ikiz776
sys.path.insert(0,str(ROOT));from n20_envanter import isofiles


def files():
    base=ROOT/'n20_ortak'/'sertifikalar'
    result={t:base/('776-'+t+'.brat.gz') for t in ('B67','B68','B78','esit-kisa')}
    for row in isofiles().values():
        for name in row:
            p=ROOT/name
            if p.parent==base:result[p.name.split('.')[0]]=p
    return result


def run(tag,cert,shared,kits):
    start=time.monotonic()
    with tempfile.TemporaryDirectory(prefix='n20-776-yaprak-') as temp:
        t=Path(temp);cnf=t/'ikinci.cnf'
        if tag=='esit-kisa':cnf=shared['tie_short']
        elif tag.startswith('B'):b_776.second(tag,cnf,shared['strict'])
        else:ikiz776.second(tag[1:],cnf,shared['tie_long'])
        with gzip.open(cert,'rb') as file,(t/'proof.bin').open('wb') as out:shutil.copyfileobj(file,out,1<<20)
        rec=checked([kits[0],cnf,t/'proof.bin','-i','-w','-L',t/'gerekce.lrat'],'s VERIFIED')
        checked([kits[1],cnf,t/'gerekce.lrat'],'c VERIFIED')
        core=next(x.strip() for x in rec if 'lemmas in core using' in x)
        return f'{tag} | {core} | DRAT VERIFIED | LRAT VERIFIED | {time.monotonic()-start:.2f} s'


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('dallar',nargs='*');p.add_argument('--is',type=int,default=1,dest='jobs');a=p.parse_args();fs=files()
    if not set(a.dallar)<=set(fs):raise ValueError('Bilinmeyen dal')
    required=a.dallar or sorted(fs,key=lambda k:-fs[k].stat().st_size)
    with tempfile.TemporaryDirectory(prefix='n20-776-taban-') as scratch:
        tmp=Path(scratch);bases={};views={('tie_short' if tag=='esit-kisa' else 'strict' if tag.startswith('B') else 'tie_long') for tag in required}
        for kind in sorted(views):
            bases[kind]=tmp/(kind+'.cnf'); print(kind,independent((7,7,6),kind,bases[kind]),flush=True)
        bins=[]
        for name in ('drat-trim','lrat-check'):
            binary=tmp/name;checked([os.environ.get('CC','cc'),'-O3','-std=c99',ROOT/'devam'/'kaynak'/(name+'.c'),'-o',binary]);bins.append(binary)
        with ThreadPoolExecutor(max(1,a.jobs)) as pool:
            futures=[pool.submit(run,tag,fs[tag],bases,bins) for tag in required]
            for item in as_completed(futures):print(item.result(),flush=True)
    print('Yeniden denetlenen dağıtım dosyası:',len(required),flush=True)

if __name__=='__main__':main()
