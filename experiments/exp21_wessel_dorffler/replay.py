"""EXP21. Audit selected glyphs and replay two readings with published keys.

Run with --fetch once. No images or third-party key files are redistributed.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from PIL import Image
import requests
from scipy import ndimage

CACHE = Path(__file__).resolve().parents[2] / "scratch" / "e24"
REV = "13758305bcfa3a4f049748a4cbf8096b5ac0c324"
BASE = f"https://raw.githubusercontent.com/dbourdeau/cyphersolver/{REV}/"
PL = "https://photos.szukajwarchiwach.gov.pl/"
SE = "https://lbiiif.riksarkivet.se/arkis!R0003596_00"
SOURCES = {
    "cat.json": (BASE + "catalogue.json",
                 "6d77ce9a27866a9da86484429cbe5cde1c39801897c24af2b8bdc58339e2f181"),
    "wkey.tsv": (BASE + "targets/wessel1771/key.tsv",
                 "25843215866688b376c0b02435ae0c2dc350171e79720552c655ae20ccd794ab"),
    "key.tsv": (BASE + "targets/dorffler1682/key.tsv",
                "e95ae7aefbe7f8e36df1f8d96859488b3e0a2a0d027ed41f5455ecd528ac78ba"),
    "fix.tsv": (BASE + "targets/dorffler1682/key_corrections.tsv",
                "b5891f0ba116668dedf6b37afbabbad44330c887e44f267f06275f824a2c5a5c"),
    "w29.jpg": (PL + "acf38bb9b20a502996d836fa8e5630f4992bd3cf25cb62c1bbef39d094c9b33c_max",
                "a586a2e4299414e493472f07b6c21e035e9bb23b892c43dab8d46904f933f78f"),
    "w418.jpg": (SE + "418/full/max/0/default.jpg",
                 "4eebd776d1dc69448efe827ea6a12d9fd6ed97cf91e94dd832f606401d30ca2e"),
    "w419.jpg": (SE + "419/full/max/0/default.jpg",
                 "789244b09569e9a8748dbb7679c8f4b4f9f8faa20ba5daab0c09967c62a6dff9"),
}
# Selected spans, using the CypherSolver sign names. The slash is punctuation.
POLISH = {
    "g03.05-10": "D* L* U n** D L",
    "g11.11-18": "D O** O* D D* O* J O**",
    "g12": "O L* n** 7* D V n* U* O O** L J O** V n J* J O* n* O*",
    "g13.01-08": "J O* / O n L* n** L",
}
# The two slashes mark omitted clear bridges. A tilde marks loss at the gutter.
GERMAN = """18 2 3 93 18 128 87 28 16 95 32 15 121 54 157 70 32 21 59 42 92 28 108
113 33 60 123 77 106 32 16 92 59 23 28 156 30 81 25 60 39 21 121 19 188
18 28 126 42 92 219 209 76 16 22 133 21 212 215 224 / 159 33
166 23 48 27 196 87 81 25 102 28 154 156 269 157 303 23 33 42 92
54 108 113 59 132 58 21 121 35 18 26 18 / 33 131 18 27 94 82 10~
38 47 60 215 93 28 87 87 28 33 231 18 54 250 18 28 157 59 116 28 ~
49 27 196 157 301 122 35 29 73 58 34""".splitlines()

# Left, top, right, bottom (exclusive). Hand-selected interiors, not whole signs.
DOTS = {
    "g03.08": (515, 439, 536, 456),
    "g12.03": (259, 1862, 280, 1884),
    "g12.07": (437, 1862, 456, 1884),
    "g12.19": (1121, 1866, 1139, 1886),
    "g13.07": (449, 1971, 467, 1987),
    "g18.04": (269, 2494, 286, 2522),
}
BARS = {"g12.05": (345, 1849), "g12.12": (692, 1846), "g12.17": (983, 1855)}


def prepare(fetch, sources=SOURCES):
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, (url, digest) in sources.items():
        path = CACHE / name
        if not path.exists() and not fetch:
            raise FileNotFoundError(f"{path} missing. Run once with --fetch.")
        if path.exists():
            data = path.read_bytes()
        else:
            response = requests.get(url, timeout=90)
            response.raise_for_status()
            data = response.content
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"{name} differs from reviewed source: {sha256(data).hexdigest()}")
        if not path.exists():
            path.write_bytes(data)


def key_table(name):
    rows = (CACHE / name).read_text(encoding="utf-8").splitlines()
    return {k: v for row in rows if row and not row.startswith(("#", "sign\t", "code\t"))
            for k, v, *_ in [row.split("\t")]}


def component_areas(region, threshold):
    """Count dark pixels per component, ignoring flecks smaller than 8 pixels."""
    labels, _ = ndimage.label(region < threshold, np.ones((3, 3)))
    sizes = np.bincount(labels.ravel())[1:]
    return sorted(sizes[sizes >= 8].tolist(), reverse=True)


def audit():
    with Image.open(CACHE / "w29.jpg") as im:
        a = np.array(im.convert("L"))
    print("Dot areas (8-connected, min 8 px), thresholds 70, 75, 80, 90, 100, 110")
    for name, (x, y, x1, y1) in DOTS.items():
        results = []
        for threshold in (70, 75, 80, 90, 100, 110):
            results.append(component_areas(a[y:y1, x:x1], threshold))
        print(name, *results)
    print("Dark pixels in 23 x 13 top-bar window, threshold 100")
    for name, (x, y) in BARS.items():
        print(name, int((a[y:y + 13, x:x + 23] < 100).sum()))


def decode(sequence, key):
    return "".join(" | " if t == "/" else "[?]" if t.endswith("~") else key[t]
                   for t in sequence.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="download missing public sources")
    prepare(parser.parse_args().fetch)
    entries = json.loads((CACHE / "cat.json").read_text(encoding="utf-8"))["entries"]
    opened = [x for x in entries if (x.get("vetting") or {}).get("verdict") == "open"]
    online = [x for x in opened if x.get("access") == "online"]
    easy = [x for x in online if x.get("difficulty") in (1, 2)]
    print("All / open / online / difficulty 1–2:", *(len(x) for x in (entries, opened, online, easy)))
    if not {4981, 1773} <= {x["id"] for x in easy}:
        raise ValueError("Check catalogue selection")
    audit()
    pl = key_table("wkey.tsv")
    for k, row in POLISH.items():
        print(k, decode(row, pl))
    for sign3 in ("n*", "n**"):
        for sign12 in ("D", "J"):
            word = POLISH["g12"].split()[:13]
            word[2], word[11] = sign3, sign12
            print(sign3, sign12, decode(" ".join(word), pl))
    de = key_table("key.tsv") | key_table("fix.tsv")
    de.update({str(i): "·" for i in range(1, 14)})
    for name, row in zip(("R1", "R2", "R3", "R4", "L1", "L2", "L3"), GERMAN, strict=True):
        print(name, decode(row, de))


if __name__ == "__main__":
    main()
