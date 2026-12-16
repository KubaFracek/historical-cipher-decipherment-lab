"""Replay the published R5464 v3 key and test the s07/s15 hypothesis."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from io import StringIO
from math import comb
from pathlib import Path
from statistics import median
from string import ascii_lowercase
import sys
from urllib.request import urlopen

from scipy.stats import fisher_exact

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.exp19_machiavelli_1510.contexts import scorer

BASE = ("https://raw.githubusercontent.com/dbourdeau/cyphersolver/"
        "08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/")
SOURCE = {
    "ctts/r5464_best/tokens_s37split.txt": "fc97023c4ba7b18819bfe8b6594d0e0244d6cf340009e30c070640763c9202b3",
    "ctts_proj/R5464/positions/R5464_P1_positions.txt": "08bd6df877830aa24cfa12bf3aa00264f51b1ddeb4dc0b9f83bc7853ae938f66",
    "ctts_proj/R5464/positions/R5464_P2_positions.txt": "7cea12c4eddb58c5d93fc70d36e104ff4a06d861d0e5c30700522b4cb383cd7c",
    "r5464_key_v3.tsv": "0a1b6a308702786072b5d0f9d44faee4113347204fbaf7a11fa701fc12f878c1",
    "r5464_decryption.txt": "2106f9d0650df59919cce8de125d5d85431a5aa8b884e8ce2c6a32c5449e61a2",
}
OUT = ROOT / "data/processed/r5464_s07.tsv"
EXAMPLES = {(9, 33): "m", (10, 27): "m", (13, 10): "t", (17, 7): "t", (42, 32): "t"}


def read(folder, fetch, sources=SOURCE):
    data = {}
    for rel, digest in sources.items():
        path = folder / Path(rel).name
        if not path.exists() and fetch:
            with urlopen(BASE + rel, timeout=30) as resp:
                content = resp.read()
            if sha256(content).hexdigest() != digest:
                raise ValueError(rel)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        content = path.read_bytes()
        if sha256(content).hexdigest() != digest:
            raise ValueError(rel)
        data[path.name] = content.decode("utf8").splitlines()
    return data


def paired(row, j):
    return row[j:j+2] == ["s07", "s15"]


def analyse(data):
    rows = [s.split() for s in data["tokens_s37split.txt"]]
    key = {a["sign"]: a["value"].replace("(null)", ".")
           for a in csv.DictReader(data["r5464_key_v3.tsv"], delimiter="\t")}
    boxes = [(page, *map(float, line.split()[:4]), int(line.split()[-1]))
             for page in [1, 2] for line in data[f"R5464_P{page}_positions.txt"] if line.strip()]
    assert len(rows) == 84 and len(boxes) == sum(map(len, rows)) == 3279
    assert (key["s07"], key["s15"]) == ("m", ".")
    assert sum(row.count("s15") for row in rows) == 75
    score = {k: scorer(k) for k in ("italian", "renaissance_italian")}
    offset, records, proposed = 0, [], {}
    for i, (row, line) in enumerate(zip(rows, data["r5464_decryption.txt"], strict=True), 1):
        raw = [key[t] for t in row]
        assert f"{i:02} " + "".join(raw) == line
        changed = raw.copy()
        for j, t in enumerate(row):
            page, x, y, w, h, label = boxes[offset+j]
            assert int(t[1:3]) == label
            if t != "s07":
                continue
            value = "t" if paired(row, j) else "m"
            changed[j] = value
            left = "".join(raw[:j]).replace(".", "")[-4:]
            right = "".join(raw[j+1:]).replace(".", "")[:4]
            rec = dict(line=i, token=j+1, page=page, x=x, y=y, w=w, h=h,
                       next="", gap="", abs_dy="", left=left, right=right, prediction=value)
            if j+1 < len(row):
                p, u, v, a, b, _ = boxes[offset+j+1]
                assert p == page
                rec.update(next=row[j+1], gap=round(u-x-w, 6), abs_dy=round(abs(v+b/2-y-h/2), 6))
            for name, f in score.items():
                diff = f(left+"t"+right) - f(left+"m"+right)
                rec[name] = round(diff, 6)
            records.append(rec)
        proposed[i] = "".join(changed).replace(".", "")
        offset += len(row)
    index = {(r["line"], r["token"]): r["prediction"] for r in records}
    assert len(index) == 101 and all(index[k] == v for k, v in EXAMPLES.items())
    assert sum(v == "t" for v in index.values()) == 24
    assert len({i for (i, j), v in index.items() if v == "t"}) == 21
    assert "scriere" in proposed[4] and "molte" in proposed[17]
    assert "secretafintanto" in proposed[45] and "indvtiare" in proposed[67]+proposed[68]
    for model, f in score.items():
        for omit in [set(), {i for i, j in EXAMPLES}]:
            for prediction in ["t", "m"]:
                sample = [r for r in records if r["line"] not in omit and r["prediction"] == prediction]
                totals = {c: sum(f(r["left"]+c+r["right"])-f(r["left"]+"m"+r["right"])
                                 for r in sample) for c in ascii_lowercase}
                best = sorted(totals, key=totals.get, reverse=True)[:2]
                print(model, len(sample), [(c, round(totals[c], 2)) for c in best])
                assert best[0] == prediction
    return records


def conditional(records, model):
    # All placements of the observed number of pairs among s07 sites within each row.
    ways = Counter({0: 1})
    observed = 0
    for i in sorted({r["line"] for r in records}):
        group = [r for r in records if r["line"] == i]
        n = len(group)
        k = sum(r["prediction"] == "t" for r in group)
        yes = sum(r[model] > 0 for r in group)
        observed += sum(r["prediction"] == "t" and r[model] > 0 for r in group)
        tmp = Counter()
        for a in range(max(0, k-n+yes), min(k, yes)+1):
            for b, count in ways.items():
                tmp[a+b] += count * comb(yes, a) * comb(n-yes, k-a)
        ways = tmp
    return sum(c for a, c in ways.items() if a >= observed), sum(ways.values())


def report(records):
    for pred in ["t", "m"]:
        sites = [r for r in records if r["prediction"] == pred and r["next"]]
        print(pred, len(sites), "median gap, |dy|", *(median(r[k] for r in sites) for k in ("gap", "abs_dy")))
    exclude = {i for i, j in EXAMPLES}
    for model in ["italian", "renaissance_italian"]:
        for skip in [set(), exclude]:
            sample = [r for r in records if r["line"] not in skip]
            table = [[sum(r["prediction"] == t and (r[model] > 0) == positive for r in sample)
                      for positive in [True, False]] for t in ["t", "m"]]
            print(model, "omit examples" if skip else "all", table,
                  "Fisher", fisher_exact(table, alternative="greater")[1],
                  "row tail / total", conditional(sample, model))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, default=ROOT / "scratch/e22")
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    records = analyse(read(args.folder, args.fetch))
    report(records)
    buf = StringIO()
    writer = csv.DictWriter(buf, list(records[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    if args.write:
        OUT.write_text(buf.getvalue(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != buf.getvalue():
        raise ValueError("Saved site table differs")
    print("Verified 84 rows, 3279 labels, 101 sites, 24 pairs and five published examples.")
