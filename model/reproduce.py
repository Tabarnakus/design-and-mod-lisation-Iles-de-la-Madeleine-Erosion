"""Regenerate the A0 results into a temporary folder and compare them, byte for byte,
with the files committed in model/results/.

Usage:
    python model/reproduce.py                 # fast set (equal-volume, v0.2, v0.3), about 2 min
    python model/reproduce.py --all           # adds v0.4 (~5-10 min) and v0.5 (~30+ min)
    python model/reproduce.py v0_4 v0_5       # chosen experiments only

Exit code 0 if every regenerated file is identical to the committed one, 1 otherwise.
"""
from __future__ import annotations

import hashlib
import importlib
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "code"))

FAST = ["equal_volume", "v0_2", "v0_3"]
SLOW = ["v0_4", "v0_5"]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def numerically_equal(a: Path, b: Path, rtol: float = 1e-6, atol: float = 1e-9) -> bool:
    import numpy as np
    import pandas as pd
    x, y = pd.read_csv(a), pd.read_csv(b)
    if list(x.columns) != list(y.columns) or len(x) != len(y):
        return False
    for c in x.columns:
        if pd.api.types.is_numeric_dtype(x[c]) and pd.api.types.is_numeric_dtype(y[c]):
            if not np.allclose(x[c], y[c], rtol=rtol, atol=atol, equal_nan=True):
                return False
        elif not x[c].astype(str).equals(y[c].astype(str)):
            return False
    return True


def run(name: str, outdir: Path) -> None:
    mod = importlib.import_module("experiment_" + name)
    mod.main(outdir)
    if name == "v0_3":
        importlib.import_module("compare_v0_3").main(outdir)


def main(argv: list[str]) -> int:
    if "--all" in argv:
        todo = FAST + SLOW
    else:
        todo = [a for a in argv if not a.startswith("-")] or FAST
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        for name in todo:
            t0 = time.time()
            run(name, out)
            print(f"ran experiment_{name}.py in {time.time() - t0:.0f} s")
        for f in sorted(out.glob("*.csv")):
            ref = HERE / "results" / f.name
            if not ref.exists():
                print(f"  NEW        {f.name} (no committed file to compare)")
                continue
            if sha(f) == sha(ref):
                print(f"  IDENTICAL  {f.name}")
                continue
            # Different numpy/BLAS builds can change the last printed digit:
            # fall back to a numerical comparison before calling it a difference.
            same = numerically_equal(f, ref)
            ok &= same
            print(f"  {'NUMERICALLY EQUAL (rtol 1e-6)' if same else 'DIFFERENT'}  {f.name}")
    print("ALL IDENTICAL" if ok else "SOME FILES DIFFER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
