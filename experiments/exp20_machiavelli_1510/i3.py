"""I/3. Compare the raised mark in I/3 with examples on the same sheet."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from experiments.exp19_machiavelli_1510.contexts import scorer
from experiments.exp20_machiavelli_1510 import run

HASHES = [
    "e1fadfc6d47d31c3bd5e97295d6c03574d3b6f5d828f29685bd6189a5ec8faf9",
    "8ead3c466fe4c29099a05dc6eec7ed60d1eb1d75bda7864da287b2d35057de00",
]
# Full resolution of public usage=3 JPEG. Half-open regions around the raised mark only.
MARKS = [
    ("lo", 0, 831, 302, 842, 313),
    ("lo", 0, 437, 432, 448, 442),
    ("lo", 0, 300, 1161, 310, 1172),
    ("lo", 0, 331, 1159, 341, 1168),
    ("lo", 1, 410, 132, 420, 142),
    ("lo", 1, 229, 266, 237, 276),
    ("piu", 0, 815, 327, 827, 341),
    ("piu", 0, 732, 1139, 744, 1153),
    ("piu", 1, 96, 231, 108, 245),
    ("?", 0, 546, 1143, 558, 1158),
]


def read_images(paths):
    if [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths] != HASHES:
        raise ValueError("Check I/3 image IDs and source bytes against the recorded hashes")
    scans = [Image.open(p).convert("L") for p in paths]
    assert [im.size for im in scans] == [(937, 1232), (895, 1221)]
    return [np.asarray(im, dtype=float) for im in scans]


def signal(a, box, inset=0):
    _, side, x, y, r, b = box
    region = a[side][y+inset:b-inset, x+inset:r-inset]
    # Background-subtracted optical contrast.
    return np.maximum(0, np.percentile(region, 90)-region)


def feature(m, stretch):
    # Centre the raised mark by its ink centroid. Preserve size unless testing sensitivity.
    from scipy.ndimage import map_coordinates, center_of_mass
    if not m.sum():
        raise ValueError("empty mark")
    y, x = np.indices((25, 25), dtype=float)-12
    cy, cx = center_of_mass(m)
    if stretch:
        y *= m.shape[0]/12
        x *= m.shape[1]/10
    v = map_coordinates(m, [cy+y, cx+x], order=1, mode="grid-constant").ravel()
    return v / np.linalg.norm(v)


def measure(images, inset=0, stretch=False):
    signals = [signal(images, box, inset) for box in MARKS]
    features = np.array([feature(m, stretch) for m in signals])
    matrix = features @ features.T
    result = []
    for i, (m, row) in enumerate(zip(signals, matrix, strict=True)):
        scores = {lab: round(float(np.mean([v for j,v in enumerate(row)
                                          if j != i and MARKS[j][0] == lab])), 4)
                  for lab in ["lo","piu"]}
        result.append(dict(label=MARKS[i][0], contrast=round(float(m.max()), 2),
                           scores=scores, nearer=max(scores, key=scores.get)))
    return result


def transcription():
    table = run.prior.report()["key"].copy()
    # Period-key comparison only. No change to the EXP19 table.
    extra = {"ccFo": "fo", "zz": "pu", "mS": "piu", "m?": "{lo/piu}",
             "four": run.WITNESS["four"][0]}
    if extra.keys() & table.keys():
        raise ValueError("label collision")
    table.update(extra)
    rows = []
    for line in (HERE/"i3.txt").read_text(encoding="utf-8").splitlines():
        loc, signs = line.split("|")
        tokens = signs.split()
        rows.append(dict(loc=loc, signs=signs, groups=len(tokens), raw=run.expand(tokens, table)))
    key = {t: table[t] for t in sorted({s for row in rows for s in row["signs"].split()})}
    return rows, key


def context(rows):
    before, after = rows[1]["raw"].split("{lo/piu}")
    result = {}
    for language in ["italian", "renaissance_italian"]:
        f = scorer(language)
        a, b = before[-4:], after[:4]
        result[language] = {
            c: round(f(a+c+b)-f(c), 4) for c in ("lo", "piu")
        }
    return result


def compare(paths):
    images = read_images(paths)
    rows, key = transcription()
    trials = []
    for inset in (0, 1, -1):
        for stretch in (False, True):
            marks = measure(images, inset, stretch)
            correct = sum(m["label"] == m["nearer"] for m in marks[:-1])
            trials.append(dict(inset=inset, rescale=stretch, control_hits=correct, query=marks[-1]))
    return dict(sha256=HASHES, raw_rows=rows, used_key=key, marks=measure(images),
                sensitivity=trials, context=context(rows), verdict="UNRESOLVED")


def verify(report):
    rows, key = transcription()
    assert rows == report["raw_rows"] and key == report["used_key"]
    assert [row["groups"] for row in rows] == [43, 38, 42, 8]
    assert "poter{lo/piu}ancorafortificarepiu" in rows[1]["raw"]
    assert rows[-1]["raw"] == "luppiustuus"
    assert key["p2"] == "lu" and key["zz"] == "pu"
    assert "luicon" in rows[0]["raw"] and "dilugo" in rows[2]["raw"]
    assert context(rows) == report["context"]
    assert {m["query"]["nearer"] for m in report["sensitivity"]} == {"lo", "piu"}
    assert report["verdict"] == "UNRESOLVED"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--images", nargs=2, type=Path, help="I/3 1r and 1v, original JPEGs")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    saved = HERE/"i3.json"
    if args.write and not args.images:
        parser.error("--write requires images")
    if args.images:
        result = compare(args.images)
        verify(result)
        if args.write:
            saved.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
        assert result == json.loads(saved.read_text(encoding="utf-8"))
    report = json.loads(saved.read_text(encoding="utf-8"))
    verify(report)
    for row in report["raw_rows"]:
        print(row["loc"], row["raw"])
    print(report["context"], report["verdict"])
