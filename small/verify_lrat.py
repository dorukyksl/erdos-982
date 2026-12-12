"""Recheck the independent encoding with the bundled DRAT-trim and LRAT tools."""
import gzip
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from verify_review import ROOT, cover
from audit_model import reconcile


def check(command, marker):
    p = subprocess.run(command, capture_output=True, text=True)
    if p.returncode or marker not in p.stdout.splitlines():
        raise RuntimeError(p.stdout[-1200:] + p.stderr[-500:])


def main():
    with tempfile.TemporaryDirectory(prefix="erdos-lrat-") as directory:
        work = Path(directory)
        for name in ("drat-trim", "lrat-check"):
            source = ROOT / "independent" / (name + ".c")
            subprocess.run([os.environ.get("CC", "cc"), "-O3", "-std=c99",
                            source, "-o", work / name], check=True)
        for caps in cover(14) + cover(16):
            name = "-".join(map(str, caps))
            cnf = work / "independent.cnf"
            proof = work / "input.rup"
            hints = work / (name + ".lrat")
            reconcile(caps, ROOT, cnf)
            with gzip.open(ROOT / "proofs" / (name + ".rup.gz"), "rb") as src:
                with proof.open("wb") as target:
                    shutil.copyfileobj(src, target)
            check([work / "drat-trim", cnf, proof, "-I", "-U", "-L", hints], "s VERIFIED")
            check([work / "lrat-check", cnf, hints], "c VERIFIED")
            print(name, "DRAT-trim and LRAT checks passed", flush=True)


if __name__ == "__main__":
    main()
