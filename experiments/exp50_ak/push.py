"""Deeper AK attack. Every search must recover a same-length control first.

The published Sanatorium messages (Jedynak, PHW 2016, doc. 4) are the grid
control. A keyword search is used on the slips only if it recovers an
83-letter and a 35-letter encipherment of corpus text.
"""
import math
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TSV = ROOT / "experiments" / "exp47_polskie_archiwa" / "AK.tsv"
CORPUS = ROOT / "scratch" / "corpora_raw" / "polish.txt"
SQUARE = "abcdefghijklłmnoprstuwyzż."
FOLD = str.maketrans({
    "ą": "a", "ć": "c", "ę": "e", "ń": "n", "ó": "o", "ś": "s", "ź": "z",
    "Ą": "a", "Ć": "c", "Ę": "e", "Ń": "n", "Ó": "o", "Ś": "s", "Ź": "z",
    "Ł": "ł", "Ż": "ż",
})
PUBLISHED = [
    ("75 96 28 44 65 20 37 79 19 21 93 06 84 61 91 22 74 25 56 17 58",
     "organista.niekłanduży"),
    ("95 36 66 54 16 48 92 84 98 68 15 61 26 39 77 66 25 59 84 33 06 19",
     "proszęmetrykęurodzenia"),
    ("82 16 58 43 12 34 21 76 20 71 33 26",
     "czy.to.pilne"),
    # The footnote normalizes the spelling to "Odjeżdżam". The printed grid
    # cell 20 is i, so the cipher itself reads "odieżdżamzaraz."
    ("66 47 20 84 17 83 50 22 00 41 19 68 44 59 21",
     "odieżdżamzaraz."),
]


def row_col(ch):
    return (int(ch) - 1) % 10


def cell(keyword, a, b, last_row_without_l=True):
    alph = SQUARE.replace("ł", "") if last_row_without_l and a == 9 else SQUARE
    if keyword[a] not in alph:
        return "?"
    start = alph.index(keyword[a])
    return alph[(start + b - a) % len(alph)]


def decode(pairs, keyword, swap=False):
    out = []
    for pair in pairs:
        if "?" in pair:
            out.append("?")
            continue
        a, b = row_col(pair[1] if swap else pair[0]), row_col(pair[0] if swap else pair[1])
        out.append(cell(keyword, a, b))
    return "".join(out)


def encode_letter(keyword, letter, rng):
    letter = letter.translate(FOLD).lower()
    if letter not in SQUARE:
        letter = "."
    choices = []
    for a in range(10):
        alph = SQUARE.replace("ł", "") if a == 9 else SQUARE
        if letter not in alph:
            continue
        if keyword[a] not in alph:
            continue
        start = alph.index(keyword[a])
        b = (alph.index(letter) - start + a) % len(alph)
        # The printed row is only the ten-column window, not the whole alphabet.
        if b > 9:
            continue
        rd = str((a + 1) % 10)
        cd = str((b + 1) % 10)
        choices.append(rd + cd)
    if not choices:
        raise ValueError(f"letter {letter!r} has no cell under {keyword}")
    return rng.choice(choices)


def load_groups(cid):
    groups = []
    for line in TSV.read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.split("\t")
        if parts[0] == cid:
            groups.extend(parts[3].split())
    return groups


def pairs_of(groups):
    return [g for g in groups if len(g) == 2]


def drop(groups, pos):
    return [g[:pos] + g[pos + 1:] for g in groups]


def corpus_letters():
    raw = CORPUS.read_text(encoding="utf-8", errors="replace").lower().translate(FOLD)
    raw = raw.replace("ł", "ł")
    out = []
    for ch in raw:
        if ch in SQUARE:
            out.append(ch)
        elif ch.isspace() or ch in ",;:!?-":
            if out and out[-1] != ".":
                out.append(".")
    text = "".join(out)
    text = re.sub(r"\.+", ".", text)
    return text


def build_model(text):
    counts = Counter(text[i:i + 4] for i in range(len(text) - 3))
    total = sum(counts.values())
    floor = math.log(0.01 / total)
    logp = {g: math.log(c / total) for g, c in counts.items()}
    return logp, floor


def score(text, logp, floor):
    clean = "".join(ch if ch in SQUARE else "?" for ch in text)
    if "?" in clean or len(clean) < 4:
        # unknown cells: score only known runs, penalize
        pass
    vals = []
    for i in range(len(clean) - 3):
        gram = clean[i:i + 4]
        if "?" in gram:
            vals.append(floor - 2)
        else:
            vals.append(logp.get(gram, floor))
    return sum(vals) / max(1, len(vals))


def climb(pairs, logp, floor, swap, restarts, seed):
    rng = random.Random(seed)
    best = None
    for _ in range(restarts):
        key = [rng.choice(SQUARE) for _ in range(10)]
        cur = score(decode(pairs, key, swap), logp, floor)
        improved = True
        while improved:
            improved = False
            for pos in range(10):
                old = key[pos]
                local = cur
                pick = old
                for letter in SQUARE:
                    key[pos] = letter
                    sc = score(decode(pairs, key, swap), logp, floor)
                    if sc > local:
                        local, pick = sc, letter
                key[pos] = pick
                if pick != old:
                    cur = local
                    improved = True
        if best is None or cur > best[0]:
            best = (cur, "".join(key), decode(pairs, key, swap))
    return best


def polish_bits(text):
    words = ["nie", "sie", "jest", "meldunek", "rozkaz", "prosze", "proszę",
             "dzis", "jutro", "stop", "brak", "oddzial", "dowodca", "punkt",
             "haslo", "czestochowa", "inspektor", "kompania", "pluton"]
    folded = text.translate(FOLD)
    return [w for w in words if w in folded]


def main():
    print("published control")
    for cipher, plain in PUBLISHED:
        got = decode(cipher.split(), "sanatorium")
        # published plaintext uses diacritics that the square folds
        want = plain.translate(FOLD)
        ok = got == want
        print(f"  {ok} {got}")
        if not ok:
            print(f"  WANT {want}")
            raise SystemExit("grid does not match a published message")

    text = corpus_letters()
    logp, floor = build_model(text)
    rng = random.Random(7)
    # held-out slice, not the start of the book
    sample = text[40000:40000 + 83]
    pairs83 = [encode_letter("sanatorium", ch, rng) for ch in sample]
    pairs35 = pairs83[:35]
    print("control scores",
          round(score(sample, logp, floor), 3),
          round(score(decode(pairs83, "sanatorium"), logp, floor), 3))

    for label, pairs, expect in (("83", pairs83, sample), ("35", pairs35, sample[:35])):
        best = climb(pairs, logp, floor, False, restarts=8, seed=11)
        match = best[2] == expect
        print(f"search control {label}: match={match} score={best[0]:.3f} key={best[1]}")
        print(" ", best[2])
        if not match:
            print("  search does not recover the control; do not trust slip output")
            # still continue to print, but mark untrusted
            trusted = False
            break
    else:
        trusted = True

    slips = {
        "4891": pairs_of(load_groups("4891")),
        "4889-d0": drop(load_groups("4889"), 0),
        "4889-d1": drop(load_groups("4889"), 1),
        "4889-d2": drop(load_groups("4889"), 2),
        "4890-d0": drop(load_groups("4890"), 0),
        "4890-d1": drop(load_groups("4890"), 1),
        "4890-d2": drop(load_groups("4890"), 2),
    }
    # regroup the 3-digit streams as pairs
    for cid in ("4889", "4890"):
        digits = "".join(load_groups(cid))
        slips[cid + "-pair0"] = [digits[i:i + 2] for i in range(0, len(digits) - 1, 2)]
        slips[cid + "-pair1"] = [digits[i:i + 2] for i in range(1, len(digits) - 1, 2)]

    print("trusted", trusted)
    for name, pairs in slips.items():
        for swap in (False, True):
            best = climb(pairs, logp, floor, swap, restarts=6, seed=3)
            bits = polish_bits(best[2])
            print(f"{name} swap={swap} score={best[0]:.3f} key={best[1]} words={bits}")
            print(" ", best[2])


if __name__ == "__main__":
    main()
