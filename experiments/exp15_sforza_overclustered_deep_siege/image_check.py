"""Compare sign shapes on the two restricted R5464 scans with the public boxes.

Needs the DECODE PDFs in --pdf-dir. Nothing is written: only label counts are printed.
"""
import argparse
from collections import Counter
import csv
import io
from pathlib import Path
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.exp15_sforza_overclustered_deep_siege.pair_check import paired, read

PDF = {1: "IMG_R5464_I30508_P1.pdf", 2: "IMG_R5464_I30508_P2.pdf"}
SIZE = (1671, 2337)
SCALE = .6
# dx, dy, x scale, y scale, y shear, x shear, about the centre of the scan. Fitted on box centres.
FIT = {1: (3.86758081, 9.29087142, 1.01004708, 1.00989631, .00919942123, -.00904352169),
       2: (3.48557612, 9.38134408, 1.00980492, 1.01015764, .000809927934, -.000318131445)}
SHIFTS = [(x, y) for x in (-6, 0, 6) for y in (-6, 0, 6)]


def register(image, params):
    """Resample a scan into the coordinates of the public boxes."""
    a, b, s, f, i, j = params
    cx, cy = np.array(image.size) / 2
    matrix = (SCALE*s, SCALE*j, cx*(1-s)-j*cy+a, SCALE*i, SCALE*f, cy*(1-f)-i*cx+b)
    return image.transform((2786, 3896), Image.Transform.AFFINE, matrix, Image.Resampling.BICUBIC)


def open_scans(folder):
    import pymupdf
    scans = {}
    for page, name in PDF.items():
        with pymupdf.open(folder / name) as doc:
            data = doc.extract_image(doc[0].get_images()[0][0])["image"]
        image = Image.open(io.BytesIO(data)).convert("L")
        if image.size != SIZE:
            raise ValueError(f"{name}: unexpected size {image.size}")
        scans[page] = register(image, FIT[page])
    return scans


def union(p, q):
    x, y = min(p[0], q[0]), min(p[1], q[1])
    return x, y, max(p[0]+p[2], q[0]+q[2])-x, max(p[1]+p[3], q[1]+q[3])-y


def feature(image, box, shift=(0, 0)):
    """Centred, blurred ink of one box as a unit vector; size is normalised away."""
    x, y, w, h = box
    x, y = x+shift[0], y+shift[1]
    cut = image.crop((round(x)-2, round(y)-2, round(x+w)+2, round(y+h)+2))
    z = 38 / max(cut.size)
    arr = np.asarray(cut.resize([max(1, round(v*z)) for v in cut.size], Image.Resampling.BILINEAR), dtype=float)
    frame = np.zeros((44, 44))
    a, b = arr.shape
    i, j = (44-a)//2, (44-b)//2
    frame[i:i+a, j:j+b] = np.maximum(np.percentile(arr, 85)-arr-12, 0)
    v = ndi.gaussian_filter(frame, 1.7)[1::2, 1::2].ravel()
    return v / max(1e-8, np.linalg.norm(v))


def vote(scores, lines, labels, line, k=9):
    """Labels of the k best references outside the tested row."""
    order = [q for q in np.argsort(-scores, kind="stable") if lines[q] != line][:k]
    return Counter(labels[q] for q in order)


def bridge(image, left, right):
    """Weakest column between two boxes, as darkness against the local paper (0 means a blank column)."""
    x0, x1 = round(left[0]+left[2])-3, round(right[0])+4
    mid = (left[1]+left[3]/2+right[1]+right[3]/2)/2
    strip = np.asarray(image.crop((x0, round(mid)-14, max(x1, x0+3), round(mid)+15)), dtype=float)
    return float((np.percentile(strip, 85)-strip.min(0)).min())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, default=ROOT / "scratch/e22")
    parser.add_argument("--pdf-dir", type=Path, required=True)
    args = parser.parse_args()
    data = read(args.folder, False)
    rows = [s.split() for s in data["tokens_s37split.txt"]]
    key = {a["sign"]: a["value"].replace("(null)", ".")
           for a in csv.DictReader(data["r5464_key_v3.tsv"], delimiter="\t")}
    flat = [(p, tuple(map(float, s.split()[:4]))) for p in PDF
            for s in data[f"R5464_P{p}_positions.txt"] if s.strip()]
    sites = [(i, j) for i, r in enumerate(rows, 1) for j in range(1, len(r)+1)]
    box = dict(zip(sites, flat, strict=True))
    sign = {(i, j): rows[i-1][j-1] for i, j in sites}
    scans = open_scans(args.pdf_dir)
    # References exclude the stamp, the marks read as null and both halves of the proposed pairs.
    # Unpaired s07 boxes stay in as examples of m; without them every wide shape goes to t.
    s07 = [p for p in sites if sign[p] == "s07" and p[0] != 50]
    pair = [p for p in s07 if paired(rows[p[0]-1], p[1]-1)]
    single = [p for p in s07 if p not in pair]
    pool = [p for p in sites if p[0] != 50 and p not in pair and sign[p] not in ("s15", "s37x")]
    refs = np.array([feature(scans[box[p][0]], box[p][1]) for p in pool])
    lines, labels = [p[0] for p in pool], [key[sign[p]] for p in pool]

    def top(site, b):
        totals = [vote(refs @ feature(scans[box[site][0]], b, s), lines, labels, site[0]) for s in SHIFTS]
        return totals[SHIFTS.index((0, 0))], sum(totals, Counter())

    follow = [p for p in single if (p[0], p[1]+1) in box]
    merged = lambda p: union(box[p][1], box[p[0], p[1]+1][1])
    for name, group, shape in (("pair, both boxes", pair, merged),
                               ("pair, s07 box alone", pair, lambda p: box[p][1]),
                               ("single s07, own box", single, lambda p: box[p][1]),
                               ("single s07 joined to next sign", follow, merged)):
        votes = {p: top(p, shape(p)) for p in group}
        for kind, n in (("unshifted", 0), ("nine shifts", 1)):
            print(name, len(group), kind, "majority", dict(Counter(v[n].most_common(1)[0][0] for v in votes.values())))
        odd = [f"{i}.{j:02}" for (i, j), v in votes.items() if v[0].most_common(1)[0][0] == "t"]
        if shape is not merged:
            print("   t wins at", odd)
        gaps = [box[i, j+1][1][0]-sum(box[i, j][1][::2]) for i, j in group if shape is merged]
        if gaps:
            print("   median gap", np.median(gaps), "range", min(gaps), max(gaps))
    for name, group in (("pairs", pair), ("single s07 and next sign", follow)):
        ink = [bridge(scans[box[p][0]], box[p][1], box[p[0], p[1]+1][1]) for p in group]
        print("bridge", name, "quartiles", np.percentile(ink, [0, 25, 50, 75, 100]).round(1))
        strong = [f"{i}.{j:02}+{sign[i, j+1]}" for v, (i, j) in zip(ink, group) if v > 20]
        print("    above 20:", len(strong), strong if group is follow else "")
    # Can the second box be the right end of a t? Compare it with real right ends and with whole signs.
    ends = [p for p in pool if key[sign[p]] == "t" and box[p][1][2] > 45]
    right_end = lambda b: (b[0]+b[2]-24, b[1], 24, b[3])
    more = np.vstack([refs, [feature(scans[box[p][0]], right_end(box[p][1])) for p in ends]])
    for name, group in (("pairs", pair), ("single s07", follow)):
        got, hits = Counter(), []
        for i, j in group:
            f = feature(scans[box[i, j+1][0]], box[i, j+1][1])
            best = vote(more @ f, lines+[p[0] for p in ends], labels+["t-end"]*len(ends), i).most_common(1)[0][0]
            got[best] += 1
            hits += [f"{i}.{j:02}+{sign[i, j+1]}"] * (best == "t-end")
        print("second box", name, dict(got), hits if group is follow else "")
    own = [p for p in pool if key[sign[p]] == "t"]
    print("known t", len(own), dict(Counter(top(p, box[p][1])[0].most_common(1)[0][0] for p in own)))
    print("75.24", *(dict(v) for v in top((75, 24), box[75, 24][1])))


if __name__ == "__main__":
    main()
