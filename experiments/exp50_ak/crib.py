"""Crib drag for a Sanatorium-style square.

The published control (Jedynak, documents 3-4) fixes the coordinate rule.
A known word forces the diagonal letters of the rows it touches. The same
rows then decipher the rest of the slip. A control sentence taken from the
local Polish corpus is enciphered with the keyword sanatorium; the crib must
recover those letters before any real slip is believed.
"""
from __future__ import annotations

import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "scratch" / "corpora_raw" / "polish.txt"
AK = Path(__file__).resolve().parent.parent / "exp47_polskie_archiwa" / "AK.tsv"
SQUARE = "abcdefghijklłmnoprstuwyzż."
SQUARE_NOL = SQUARE.replace("ł", "")
FOLD = str.maketrans({
    "ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o",
    "ś": "s", "ź": "z", "ż": "z",
})
CRIBS = [
    "meldunek", "rozkaz", "obywatel", "donosze", "zawiadamiam", "prosze",
    "stop", "brak", "niemcy", "akcja", "inspektor", "czestochowa", "oddzial",
    "kompania", "pluton", "alarm", "haslo", "odpowiedz", "punkt", "spotkanie",
    "jutro", "dzisiaj", "dworzec", "gestapo", "zolnierz", "dowodca", "kryptonim",
    "fabryka", "granit", "sanatorium", "organista", "nieklanduzy",
]


def load_groups():
    rows = {}
    for line in AK.read_text(encoding="utf-8-sig").splitlines()[1:]:
        target, _scan, _lineno, groups = line.split("\t")
        rows.setdefault(target, []).extend(groups.split())
    return rows


def row_col(pair, swap):
    a, b = [(int(c) - 1) % 10 for c in pair]
    return (b, a) if swap else (a, b)


def cell(pair, keyword, swap, drop_l):
    if "?" in pair or len(pair) != 2 or not pair.isdigit():
        return "?"
    a, b = row_col(pair, swap)
    alph = SQUARE_NOL if (drop_l and a == 9) else SQUARE
    start = keyword[a]
    if not start or start not in alph:
        return "?"
    return alph[(alph.index(start) + b - a) % len(alph)]


def decode(pairs, keyword, swap, drop_l):
    return "".join(cell(p, keyword, swap, drop_l) for p in pairs)


def force(pair, plain, swap, drop_l):
    if "?" in pair or len(pair) != 2 or not pair.isdigit() or plain not in SQUARE:
        return None
    a, b = row_col(pair, swap)
    alph = SQUARE_NOL if (drop_l and a == 9) else SQUARE
    if plain not in alph:
        return None
    return a, alph[(alph.index(plain) - (b - a)) % len(alph)]


def fit(pairs, crib, offset, swap, drop_l):
    key = [None] * 10
    for i, ch in enumerate(crib):
        got = force(pairs[offset + i], ch, swap, drop_l)
        if got is None:
            return None
        row, letter = got
        if key[row] is None:
            key[row] = letter
        elif key[row] != letter:
            return None
    return key


def encrypt(plain, keyword, rng, swap=False, drop_l=True):
    out = []
    for ch in plain:
        options = []
        for a in range(10):
            for b in range(10):
                pair = f"{(a + 1) % 10}{(b + 1) % 10}"
                if cell(pair, list(keyword), swap, drop_l) == ch:
                    options.append(pair)
        if not options:
            raise SystemExit(f"cannot encipher {ch!r}")
        out.append(rng.choice(options))
    return out


def corpus_sample(n, rng):
    text = CORPUS.read_text(encoding="utf-8", errors="replace").lower().translate(FOLD)
    text = text.replace("ł", "l").replace("ż", "z")
    text = re.sub(r"[^a-z. ]", "", text)
    text = re.sub(r"\s+", ".", text)
    text = re.sub(r"\.+", ".", text)
    start = rng.randrange(1000, max(1001, len(text) - n - 1))
    sample = text[start:start + n]
    sample = "".join(ch if ch in SQUARE.replace("ł", "l").replace("ż", "z") else "" for ch in sample)
    return sample[:n]


def drag(pairs, swap, drop_l, cribs):
    hits = []
    for crib in cribs:
        if len(crib) >= len(pairs):
            continue
        for offset in range(0, len(pairs) - len(crib) + 1):
            key = fit(pairs, crib, offset, swap, drop_l)
            if key is None:
                continue
            known = sum(k is not None for k in key)
            if known < 4:
                continue
            plain = decode(pairs, key, swap, drop_l)
            outside = []
            crib_span = set(range(offset, offset + len(crib)))
            for i, ch in enumerate(plain):
                if i in crib_span or ch == "?":
                    continue
                outside.append(ch)
            extra = "".join(outside)
            if len(extra) < 8:
                continue
            words = re.findall(r"[a-złż]{4,}", plain.replace("?", "."))
            hits.append((known, len(extra), crib, offset, "".join(k or "_" for k in key), plain, extra))
    hits.sort(key=lambda row: (row[0], row[1]), reverse=True)
    return hits


def show(title, hits, limit=8):
    print(f"\n{title} hits={len(hits)}")
    for row in hits[:limit]:
        known, extra_n, crib, offset, key, plain, extra = row
        print(f"  rows={known} extra={extra_n} crib={crib}@{offset} key={key}")
        print(f"    {plain}")
        print(f"    outside={extra}")


def main():
    assert decode(
        "75 96 28 44 65 20 37 79 19 21 93 06 84 61 91 22 74 25 56 17 58".split(),
        list("sanatorium"), False, True,
    ) == "organista.niekłanduży"
    print("published control ok")
    rng = random.Random(20261218)
    sample = corpus_sample(60, rng)
    # Keep only the square after folding ł/ż, which corpus_sample already did.
    pairs = encrypt(sample, "sanatorium", rng)
    crib = sample[:9]
    key = fit(pairs, crib, 0, False, True)
    got = decode(pairs, key, False, True)
    print("CONTROL sample", sample)
    print("CONTROL crib  ", crib)
    print("CONTROL key   ", "".join(k or "_" for k in key))
    print("CONTROL out   ", got)
    agree = all(a == b or b == "?" for a, b in zip(sample, got))
    print("CONTROL letters agree where determined:", agree)

    groups = load_groups()
    real = {
        "4891": [g for g in groups["4891"] if "?" not in g and len(g) == 2],
    }
    for target in ("4889", "4890"):
        gs = [g for g in groups[target] if len(g) == 3 and g.isdigit()]
        for drop in (0, 1, 2):
            real[f"{target}/drop{drop}"] = [g[:drop] + g[drop + 1:] for g in gs]
    for name, pairs in real.items():
        for swap in (False, True):
            for drop_l in (True, False):
                hits = drag(pairs, swap, drop_l, CRIBS)
                show(f"{name} swap={swap} drop_l={drop_l}", hits, limit=5)


if __name__ == "__main__":
    main()
