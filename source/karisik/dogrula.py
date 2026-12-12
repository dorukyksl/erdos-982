"""Tekrarı hızlandırmak için RUP çekirdeğinin silme kayıtlarından yararlanır."""
from contextlib import ExitStack
import gzip
import os
from pathlib import Path
import subprocess
import tempfile
from time import monotonic
from model765 import build, controls, independent_formula


ROOT=Path(__file__).resolve().parent


def run_checked(cmd):
    result=subprocess.run(list(map(str,cmd)),capture_output=True,text=True)
    for line in result.stdout.splitlines():
        if 'VERIFIED' in line or 'core' in line or 'verification time' in line:print(line,flush=True)
    if result.returncode or 'VERIFIED' not in result.stdout:
        raise RuntimeError(f'{cmd[0]}: {result.returncode} {result.stderr} {result.stdout[-500:]}')


def restore(cnf, result):
    # Mutable deletion timings are untrusted. Replaying a shorter active formula
    # cannot make a falsely claimed RUP consequence valid in its parent formula.
    with cnf.open('rb') as source:
        next(source); db=[None]+list(source)
    with ExitStack() as group:
        rups=group.enter_context(gzip.open(ROOT/'765.rup.gz','rb'))
        expired=group.enter_context(gzip.open(ROOT/'765.sil.gz','rb'))
        out=group.enter_context(result.open('wb'))
        def next_deletions():
            line=expired.readline()
            if line:
                step,*ids=map(int,line.split());return step,ids
            return None,()
        expire,ids=next_deletions();step=0;clause=b''
        while True:
            while expire==step:
                for i in ids:
                    if not 0<i<len(db) or db[i] is None:raise ValueError('Geçersiz silme kimliği')
                    out.write(b'd '+db[i]);db[i]=None
                expire,ids=next_deletions()
            addition=rups.readline()
            if not addition:break
            clause=addition;db.append(clause);out.write(clause);step+=1
        if expire is not None or clause.strip()!=b'0':raise ValueError('Boş son madde yok')
    return step


if __name__=='__main__':
    tick=monotonic()
    with tempfile.TemporaryDirectory(prefix='erdos-765-drat-') as place:
        tmp=Path(place); initial=tmp/'ilk.cnf';other=tmp/'ikinci.cnf';proof=tmp/'core.drat';lrat=tmp/'core.lrat'
        build().write(initial); print('Aynı değişken ve madde sayıları',*independent_formula(other),flush=True)
        print('İki kesin kontroldeki aktarım sayısı',controls(),flush=True)
        print('RUP eklemesi',restore(initial,proof),flush=True)
        for tool in ('drat-trim','lrat-check'):
            subprocess.run([os.environ.get('CC','cc'),'-O2',str(ROOT/'kaynak'/(tool+'.c')),'-o',str(tmp/tool)],check=True)
        run_checked([tmp/'drat-trim',other,proof,'-U','-w','-L',lrat])
        run_checked([tmp/'lrat-check',other,lrat]);print(f'İki denetim tamamlandı. {monotonic()-tick:.2f} saniye.',flush=True)
