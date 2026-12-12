"""Yirmi köşedeki kanıt yapraklarını iki ayrı sayımla ve denetim kayıtlarıyla eşleştir."""
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def partitions():
    triple={tuple(reversed(p)) for p in combinations_with_replacement(range(1,10),3) if sum(p)==20}
    support={tuple(sorted((i,j-i,20-j),reverse=True)) for i,j in combinations(range(1,20),2) if max(i,j-i,20-j)<=9}
    assert triple==support and len(triple)==8
    return triple


def eq_cases(long):
    outers=(6,7) if long else (6,7,8)
    return {f'{x}{y}{z}' for x,y,z in product(outers,range(6,9),outers) if x<=z}


def isofiles():
    root=ROOT/'n20_ortak'/'sertifikalar'; legacy=ROOT/'n20_genel'/'ikiz_kisa';rows={}
    for key in sorted(eq_cases(False)):
        if (legacy/(key+'.brat.gz')).is_file():rows[key]=['n20_genel/ikiz_kisa/'+key+'.brat.gz'];continue
        if (root/('I'+key+'.brat.gz')).is_file():rows[key]=['n20_ortak/sertifikalar/I'+key+'.brat.gz'];continue
        a,_,c=map(int,key);req=[]
        for u in range(5,a):
            for v in range(5,c):
                if a==c and u>v:continue
                prefix='I'+key+'_'+str(u)+str(v)
                if (root/(prefix+'.brat.gz')).is_file():req.append(root/(prefix+'.brat.gz'));continue
                assert a==7 and u==6,('eksik alt hücre',key,u,v)
                ranks=list(combinations(range(8),7));ends=[r for r in ranks if r[-1]==7]
                holes={int((set(range(8))-set(r)).pop()) for r in ends};assert holes==set(range(7))
                req.extend(root/(prefix+'_m'+str(h)+'.brat.gz') for h in sorted(holes))
        rows[key]=[str(p.relative_to(ROOT)) for p in req]
    return rows


def inventory():
    allcases=partitions(); files={}
    for caps in allcases:
        tag='-'.join(map(str,caps))
        if caps[0]==9:
            name=tag if caps[1]>=8 else 'G'+tag
            files[tag]=['devam/sertifikalar/'+name+'.brat.gz']
    # Bağımsız olarak sekiz uzunluğundaki gerçek artan sıra listelerinin tüm tümleyenleri.
    gaps={next(iter(set(range(9))-set(row))) for row in combinations(range(9),8)}
    assert gaps==set(range(9))
    for ab,bc,ca in product((1,2,3),repeat=3):
        assert (ca>=max(ab,bc) or bc>=ca>=ab or bc>=ab>=ca or ab>ca>=bc or ab>bc>ca)
        if bc>=ca: assert (ab<=ca or ca<=ab<=bc or ab>bc==ca or ab>bc>ca)
    assert {r[-1] for r in combinations(range(9),7)}=={6,7,8}
    d=ROOT/'n20_884/sertifikalar';files['8-8-4']=['n20_884/sertifikalar/'+f'{i}-{j}.brat.gz' for i in range(9) for j in range(i,9)]
    files['8-7-5']=['n20_875/'+tag+'.brat.gz' for tag in ('side2','F12','T10','T02','R01')]
    files['8-6-6']=['n20_866/'+tag+'.brat.gz' for tag in ('short','mid','long_equal','long_strict')]
    # Numerical examples of all weak order types suffice for the support order split.
    forms=set()
    for AB,BC,AC in product((1,2,3),repeat=3):
        if AB<BC:continue
        if AB==BC: k='eq' if AC==AB else 'iso_long' if AC>AB else 'iso_short'
        elif AC>AB:k='long'
        elif AC==AB:k='eqhi'
        elif AC>BC:k='mid'
        elif AC==BC:k='tie_short'
        else:k='strict'
        forms.add(k)
    assert forms=={'eq','iso_long','iso_short','long','eqhi','mid','tie_short','strict'}
    import sys
    sys.path.insert(0,str(ROOT/'n20_776'));from destek_modeli import cells,independent_cells
    sub=[]
    for group in ('long','mid','eqhi'):
        codes=cells(group);assert set(codes)==set(independent_cells(group));assert len(codes)==(12 if group=='long' else 18)
        for code in codes:sub.append('n20_776/destek_sertifika/'+group+'/'+''.join(map(str,code))+'.brat.gz')
    sub+=['n20_genel/sertifikalar/'+key+'.brat.gz' for key in sorted(eq_cases(False))]
    sub+=['n20_genel/ikiz_uzun/'+key+'.brat.gz' for key in sorted(eq_cases(True))]
    sub+=['n20_ortak/sertifikalar/776-esit-kisa.brat.gz']
    choices=[(x,y) for x,y in combinations(range(6,9),2)];assert choices==[(6,7),(6,8),(7,8)]
    sub+=['n20_ortak/sertifikalar/776-B'+str(x)+str(y)+'.brat.gz' for x,y in choices]
    for ks in isofiles().values():sub.extend(ks)
    files['7-7-6']=sub
    for tag,paths in files.items():
        if len(paths)!=len(set(paths)):raise ValueError(('çift sayıldı',tag))
        for s in paths:
            path=ROOT/s
            if not path.is_file() or path.stat().st_size==0:raise FileNotFoundError(s)
            if s.startswith('n20_ortak/sertifikalar/I') or '/776-B' in s:
                log=ROOT/'n20_ortak'/(path.name.split('.')[0]+'.log')
                if 'c VERIFIED' not in log.read_text().splitlines():raise ValueError(str(log))
    assert len(files)==len(allcases);return files

if __name__=='__main__':
    items=inventory();print('\n'.join(k+' '+str(len(v))+' kanıt' for k,v in sorted(items.items())));print('Tam bölümleme ve kısa ikizkenar için',len(isofiles()),'kök hücre geçti. Toplam',sum(map(len,items.values())),'kanıt.')
