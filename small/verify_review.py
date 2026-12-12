"""Rebuild and check the nine even-order cases needed for orders 14 through 17."""
import gzip
from itertools import combinations
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "independent"))
from audit_model import partitions
from model import build, possible_caps
from run_audit import binary, run_case, self_tests


def cover(n):
    choices = set()
    for i, j in combinations(range(1, n), 2):
        sizes = sorted([i, j - i, n - j], reverse=True)
        if 2 * sizes[0] < n:
            choices.add(tuple(sizes))
    if choices != set(partitions(n)) or choices != set(possible_caps(n)):
        raise ValueError("The support enumerations disagree")
    return sorted(choices, reverse=True)


def main():
    cases = cover(14) + cover(16)
    names = {"-".join(map(str, c)) + ".rup.gz" for c in cases}
    if names != {p.name for p in (ROOT / "proofs").iterdir()}:
        raise ValueError("The supplied certificate set differs from the computed cover")
    with tempfile.TemporaryDirectory(prefix="erdos982-review-") as directory:
        work = Path(directory)
        primary = binary("../check_rup.cpp", "check", work)
        producer = binary("hint_producer.cpp", "producer", work)
        checker = binary("semantic_rup.cpp", "replay", work)
        self_tests(work, producer, checker)
        for caps in cases:
            tag = "-".join(map(str, caps))
            cnf, proof = work / "primary.cnf", work / "primary.rup"
            build(caps).write(cnf)
            with gzip.open(ROOT / "proofs" / (tag + ".rup.gz"), "rb") as src:
                with proof.open("wb") as target:
                    shutil.copyfileobj(src, target)
            result = subprocess.run([primary, cnf, proof], check=True, capture_output=True, text=True)
            print(tag, result.stdout.strip(), flush=True)
            print(run_case(caps, ROOT, work, producer, checker), flush=True)
    print(f"Verified {len(cases)} cases by both routes. Odd orders follow by deletion.")


if __name__ == "__main__":
    main()
