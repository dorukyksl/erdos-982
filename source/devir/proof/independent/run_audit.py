"""Reconstruct the encoding and create and replay explicit unit-reason chains."""
import argparse
import sys

# Read-only package operation, including dynamically imported variable numbering.
sys.dont_write_bytecode = True
import gzip
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from audit_model import controls, proof_inventory, reconcile
from collision_control import run as algebraic_octagon_control

BASE = Path(__file__).resolve().parent


def binary(source, name, work):
    target = work/name
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(BASE/source),'-o',str(target)],check=True)
    return target


def run_case(caps,package,work,producer,checker):
    tag = '-'.join(map(str,caps))
    case = work/tag
    case.mkdir()
    variables,clauses,digest = reconcile(caps,package,case/'semantic.cnf')
    with gzip.open(package/'proofs'/(tag+'.rup.gz'),'rb') as src, (case/'released.rup').open('wb') as out:
        shutil.copyfileobj(src,out)
    subprocess.run([producer,case/'semantic.cnf',case/'released.rup',case/'reasons.txt'],check=True)
    result = subprocess.run([checker,case/'semantic.cnf',case/'released.rup',case/'reasons.txt'],
                            check=True,text=True,capture_output=True)
    shutil.rmtree(case)
    return f'n={sum(caps)} caps={tag} variables={variables} clauses={clauses} canonical_sha256={digest} {result.stdout.strip()}'


def self_tests(work,producer,checker):
    root = work/'tests'
    root.mkdir()
    def check_result(name, formula, proof, hints, success):
        (root/'formula').write_text(formula)
        (root/'proof').write_text(proof)
        (root/'hints').write_text(hints)
        result = subprocess.run([checker,root/'formula',root/'proof',root/'hints'],capture_output=True,text=True)
        if (result.returncode==0)!=success:
            raise ValueError(f'wrong checker behavior on {name}: {result.stdout} {result.stderr}')
        print(f'checker control {name}: '+('accepted' if success else 'rejected'),flush=True)
    cnf='p cnf 2 3\n1 0\n-1 2 0\n-2 0\n'
    check_result('actual contradiction',cnf,'0\n','1 2 3 0\n',True)
    check_result('missing dependency',cnf,'0\n','2 3 0\n',False)
    check_result('forward dependency',cnf,'0\n','4 0\n',False)
    check_result('satisfiable formula','p cnf 2 2\n1 0\n-1 2 0\n','0\n','1 2 0\n',False)
    check_result('tautology plus illegal empty','p cnf 1 1\n1 0\n','1 -1 0\n0\n','0\n2 0\n',False)
    check_result('non-final contradiction',cnf,'0\n1 0\n','1 2 3 0\n0\n',False)
    # A tagged proof can be reconstructed from the untrusted producer, including the same unit conflict.
    (root/'formula').write_text(cnf); (root/'proof').write_text('0\n')
    subprocess.run([producer,root/'formula',root/'proof',root/'hints'],check=True)
    subprocess.run([checker,root/'formula',root/'proof',root/'hints'],check=True,capture_output=True)
    print('producer/semantic-checker integration control passed',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('package',type=Path)
    parser.add_argument('--jobs',type=int,default=2)
    parser.add_argument('--omit-regular-controls',action='store_true')
    opt=parser.parse_args()
    package = opt.package.resolve()
    required,extra = proof_inventory(package)
    if not opt.omit_regular_controls:
        controls(range(5, 19 if extra else 18))
        algebraic_octagon_control()
    cases = required + extra
    print(f'Inventory: {len(required)} mandatory cap proofs through n=16 and {len(extra)} optional n=18 cap proofs.',flush=True)
    with tempfile.TemporaryDirectory(prefix='erdos982-rup-') as tmp:
        work=Path(tmp)
        producer=binary('hint_producer.cpp','producer',work)
        checker=binary('semantic_rup.cpp','replay',work)
        self_tests(work,producer,checker)
        with ThreadPoolExecutor(max_workers=opt.jobs) as pool:
            futures=[pool.submit(run_case,c,package,work,producer,checker) for c in cases]
            for f in futures:
                print(f.result(),flush=True)
    print(f'Verified {len(cases)} independently generated cases: mandatory={len(required)}, optional_n18={len(extra)}.',flush=True)
    if extra:
        print('Certified n=18 cap partitions: ' + ', '.join('-'.join(map(str,c)) for c in extra)+'.',flush=True)

