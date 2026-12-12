"""(8,7,5) durumunun seçilen veya bütün sertifikalarını iki yoldan denetle."""
import argparse
from pathlib import Path
import gzip,os,subprocess,tempfile,shutil
from time import monotonic
from fdt_kontrol import check as geometry_controls
from uret import CASES,make

ROOT=Path(__file__).resolve().parent


def run(cmd,marker=None):
    result=subprocess.run(list(map(str,cmd)),capture_output=True,text=True)
    if result.returncode or (marker and marker not in result.stdout.splitlines()):
        raise RuntimeError(result.stdout[-1800:]+result.stderr[-1200:])
    for line in result.stdout.splitlines():
        if 'VERIFIED' in line or 'lemmas in core using' in line or 'RAT lemmas in core;' in line:print(line.strip(),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('dallar',nargs='*');selected=parser.parse_args().dallar
    if not set(selected)<=set(CASES):raise ValueError('Bilinmeyen dal')
    if not selected and {p.name.split('.')[0] for p in ROOT.glob('*.brat.gz')}!=set(CASES):raise ValueError('Sertifika eksik veya fazla')
    tick=monotonic()
    with tempfile.TemporaryDirectory(prefix='982-875-') as place:
        tmp=Path(place)
        for tool in ('drat-trim','lrat-check'):
            run([os.environ.get('CC','cc'),'-O2','-std=c99',ROOT.parent/'devam'/'kaynak'/(tool+'.c'),'-o',tmp/tool])
        geometry_controls()
        for tag in selected or CASES:
            cnf=tmp/'second.cnf';print(tag,*make(tag,cnf,True),flush=True)
            raw=tmp/'proof.bin';lrat=tmp/'proof.lrat'
            with gzip.open(ROOT/(tag+'.brat.gz'),'rb') as src,raw.open('wb') as dest:shutil.copyfileobj(src,dest)
            options=['-U'] if tag=='side2' else []
            run([tmp/'drat-trim',cnf,raw,'-i','-w',*options,'-L',lrat],'s VERIFIED')
            run([tmp/'lrat-check',cnf,lrat],'c VERIFIED')
    print('süre',round(monotonic()-tick,3),flush=True)


if __name__=='__main__':main()
