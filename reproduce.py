"""Recompute point estimates from the released survey and selection records."""
import csv
from pathlib import Path
from statistics import mean
from math import isclose

DATA = Path(__file__).resolve().parent / "data"


def read(name):
    with (DATA / (name + ".csv")).open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def select(records, **keys):
    return [r for r in records if all(r[k] == v for k, v in keys.items())]


def recall(records, method):
    return mean(100 * int(r["hits"]) / int(r["eligible"])
                for r in select(records, method=method))


def main():
    rows = read("surveys")
    assert len(rows) == 960
    assert all(0 <= int(r["hits"]) <= min(int(r["eligible"]), int(r["listed"]))
               and int(r["listed"]) <= int(r["cap"]) for r in rows)
    print("Region   Map       S       L       W       G     L-S     G-W")
    for region in ("original", "west"):
        for product in ("H", "P"):
            part = select(rows, region=region, product=product)
            scores = []
            for method in "SLWG":
                bodies = []
                for body in ("lunar", "mola", "mercury", "ceres"):
                    cell = select(part, body=body, method=method)
                    assert len(cell) == (30 if method == "L" else 10)
                    bodies.append(recall(cell, method))
                scores.append(mean(bodies))
            s, l, w, g = scores
            print(f"{region:8} {product:3}", *(f"{v:7.2f}" for v in scores + [l-s, g-w]))
        bins = select(read("mercury"), region=region)
        mercury = select(rows, region=region, body="mercury", product="H")
        for m in "GW":
            total = sum(int(b["eligible"]) for b in bins)
            weighted = sum(float(b[m])*int(b["eligible"]) for b in bins)/total
            assert isclose(weighted, recall(mercury, m))
        print("  Mercury elevation G-W by minimum diameter (px)")
        for b in bins:
            print(" ", b["min_px"], "n =", b["eligible"],
                  format(float(b["G"])-float(b["W"]), "+.2f"))
    print("Preparation seconds, ready / first use")
    for r in read("cost"):
        print(r["method"], *(round(float(r[k]), 2) for k in ("ready", "first")))
    print("Mars selection differences: set, best, loss, pick")
    for weights in ("original", "refit"):
        for control in ("random", "cosine"):
            group = select(read("selection"), weights=weights, against=control)
            assert len(group) == 6
            values = [mean(float(r[k]) for r in group)
                      for k in ("mean4", "reachable", "loss", "actual")]
            assert isclose(values[1]-values[2], values[3], abs_tol=1e-9)
            print(weights, control, *(format(v, "+.3f") for v in values))


if __name__ == "__main__":
    main()
