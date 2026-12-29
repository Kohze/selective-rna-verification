"""Check selected reported results from the packaged figure tables using Python 3."""
import csv
from pathlib import Path
from math import isclose

folder = Path(__file__).resolve().parent
def table(name):
    with (folder / "figures" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def check(label, observed, expected):
    if not isclose(observed, expected, rel_tol=0, abs_tol=0.005):
        raise ValueError(f"{label} gave {observed}, expected {expected}")
    print(label, observed)

check("Reversals", sum(int(r["calls"]) for r in table("fig1_decisions")), 13222)
rows = [r for r in table("fig2_requests") if int(r["width"]) == 16]
check("Gene requests", sum(int(r["genes"]) for r in rows), 516)
check("Exact totals", sum(int(r["totals"]) for r in rows), 0)
