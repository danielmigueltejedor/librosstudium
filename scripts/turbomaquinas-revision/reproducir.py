"""Reconstruye la revisión en una carpeta temporal sin sobrescribir los libros."""
from pathlib import Path
import argparse
import shutil
import subprocess as sp
import sys
import tempfile

BASE = "951ac8eccf260de89005f76d6d7532305b2e0a11"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BOOK = Path("books/turbomaquinas")
PUB = BOOK / "publication"
BANK = BOOK / "reports/problem-bank-public.json"
NAMES = ["problemas-resueltos.tex", "simulacros-originales.tex", "turbomaquinas-ule-2026.tex"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, help="Carpeta publication de la edición de partida")
    args = parser.parse_args()
    if not __debug__ or sys.flags.optimize:
        sys.exit("Ejecuta sin -O y sin PYTHONOPTIMIZE.")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "revision"
        shutil.copytree(HERE, work, ignore=shutil.ignore_patterns("__pycache__"))
        (work / "original").mkdir()
        (work / PUB).mkdir(parents=True)
        (work / BANK.parent).mkdir()
        shutil.copyfile(ROOT / BANK, work / BANK)
        for name in NAMES:
            data = (args.base / name).read_bytes() if args.base else sp.check_output(
                ["git", "show", f"{BASE}:{(PUB / name).as_posix()}"], cwd=ROOT
            )
            (work / "original" / name).write_bytes(data)
        for script in ("edit.py", "sims.py", "recheck.py", "dimensiones.py"):
            sp.run([sys.executable, "-X", "utf8", script], cwd=work, check=True)
        for name in NAMES:
            if (work / PUB / name).read_bytes() != (ROOT / PUB / name).read_bytes():
                sys.exit(f"El manuscrito no coincide con la revisión reproducida en {name}")
            print(f"Coincide {name}")


if __name__ == "__main__":
    main()
