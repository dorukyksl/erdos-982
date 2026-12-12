"""Sekiz kap bölümlemesinde yirmi köşe ispatını ve veri bütünlüğünü yeniden denetle."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import sys
from n20_envanter import inventory

ROOT=Path(__file__).resolve().parent


def integrity():
    entries=(ROOT/'N20_SHA256SUMS').read_text().splitlines()
    for line in entries:
        expected,name=line.split('  ',1);hasher=hashlib.sha256()
        with (ROOT/name).open('rb') as f:
            for block in iter(lambda:f.read(1<<20),b''):hasher.update(block)
        if hasher.hexdigest()!=expected:raise ValueError(f'Dosya özeti farklı: {name}')
    print(f'{len(entries)} dosyanın SHA-256 özeti geçti.',flush=True)


def invoke(folder,*args):
    print('Çalıştırılıyor',folder or '.',*map(str,args),flush=True)
    subprocess.run([sys.executable,'-B',*map(str,args)],cwd=ROOT/folder,check=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kontroller',action='store_true',help='Bütünlük, kapsam ve kesin örnek kontrolleriyle bitir')
    parser.add_argument('--dal',choices=('hepsi','onceki','884','875','866','776'),default='hepsi')
    parser.add_argument('--is',dest='jobs',type=int,default=1,help='Büyük 776 çekirdeklerinde aynı anda denetlenecek dosyalar')
    args=parser.parse_args();integrity();cases=inventory()
    print('Bölümleme',sorted(cases),'Toplam sertifika',sum(len(s) for s in cases.values()),flush=True)
    if args.kontroller:
        checks = [('devir/proof', 'controls.py'), ('n20_ortak', 'geometri_kontrol.py'),
                  ('n20_genel', 'projeksiyon_kontrol.py'), ('n20_776', 'destek_kontrol.py')]
        for folder, script in checks:
            invoke(folder, script)
        print('Bütünlük, kapsam ve kesin kontroller geçti.',flush=True);return
    if args.dal in ('hepsi','onceki'):
        invoke('devam','dogrula.py','9-9-2','9-8-3','G9-7-4','G9-6-5')
    if args.dal in ('hepsi','884'):invoke('n20_884','dogrula.py','--hepsi')
    if args.dal in ('hepsi','875'):invoke('n20_875','dogrula.py')
    if args.dal in ('hepsi','866'):
        invoke('n20_866','denetle.py')
        for k,proof in [('strict','long_strict'),('tie_short','long_equal')]:
            invoke('n20_ortak','izi_dogrula.py',8,6,6,k,ROOT/'n20_866'/(proof+'.brat.gz'))
    if args.dal in ('hepsi','776'):
        for order in ('long','mid','eqhi'):invoke('n20_776','destek_dogrula.py','--sira',order)
        for family in ('eskenar','uzun'):invoke('n20_genel','eskenar_dogrula.py','--aile',family,'--hepsi')
        invoke('n20_genel','eskenar_dogrula.py','--aile','kisa')
        invoke('n20_ortak','alt_izi_dogrula.py','--is',max(1,args.jobs))
    print('Seçilen sertifikalar son boş maddeye kadar doğrulandı.',flush=True)


if __name__=='__main__':main()
