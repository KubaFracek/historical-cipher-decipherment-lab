"""AK slips 4889, 4890, 4891.

Tests the published Sanatorium square (Jedynak 2016) and the only
reduction that could make the three-digit slips the same kind of square:
one fixed digit dropped. A control of the same length is enciphered with
a known keyword and attacked by the same search. If that control fails,
a lucky-looking keyword on the real slip is not a reading.
"""
from __future__ import annotations

import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "scratch" / "corpora_raw" / "polish.txt"
AK = Path(__file__).resolve().parent.parent / "exp47_polskie_archiwa" / "AK.tsv"

FOLD = str.maketrans({
    "ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o",
    "ś": "s", "ź": "z", "ż": "z", "Ą": "a", "Ć": "c", "Ę": "e",
    "Ł": "l", "Ń": "n", "Ó": "o", "Ś": "s", "Ź": "z", "Ż": "z",
})
# Printed square alphabet, including the period used as a separator.
SQUARE = "abcdefghijklłmnoprstuwyzż."
SQUARE_NOL = SQUARE.replace("ł", "")
KEY_ALPH = "abcdefghijklmnoprstuwyz"


def load_groups():
    rows = {}
    for line in AK.read_text(encoding="utf-8-sig").splitlines()[1:]:
        target, _scan, _lineno, groups = line.split("\t")
        rows.setdefault(target, []).extend(groups.split())
    return rows


def san_letter(pair, keyword, drop_l_on_last=True):
    if "?" in pair or len(pair) != 2 or not pair.isdigit():
        return "?"
    a, b = [(int(c) - 1) % 10 for c in pair]
    alph = SQUARE_NOL if (drop_l_on_last and a == 9) else SQUARE
    start = keyword[a % len(keyword)]
    if start not in alph:
        return "?"
    return alph[(alph.index(start) + b - a) % len(alph)]


def decode(pairs, keyword, drop_l_on_last=True):
    return "".join(san_letter(p, keyword, drop_l_on_last) for p in pairs)


def build_model(text):
    text = re.sub(r"[^a-z.]", "", text.lower().translate(FOLD))
    text = text.replace("ł", "l").replace("ż", "z")
    counts = Counter(text[i:i + 4] for i in range(len(text) - 3))
    total = sum(counts.values())
    vocab = set(counts)
    log = {g: __import__("math").log((n + 0.01) / (total + 0.01 * len(vocab))) for g, n in counts.items()}
    floor = __import__("math").log(0.01 / (total + 0.01 * len(vocab)))
    words = Counter(w for w in re.findall(r"[a-z]{3,}", text) if len(w) >= 4)
    common = {w for w, n in words.items() if n >= 8}
    return log, floor, common


def score(plain, model):
    log, floor, common = model
    letters = plain.replace("ł", "l").replace("ż", "z").replace("?", "")
    letters = re.sub(r"[^a-z.]", "", letters)
    if len(letters) < 4:
        return -1e9
    s = 0.0
    body = letters.replace(".", "")
    for i in range(len(body) - 3):
        s += log.get(body[i:i + 4], floor)
    s /= max(1, len(body) - 3)
    hits = 0
    for part in letters.split("."):
        if part in common:
            hits += 1
    s += 0.15 * hits / max(1, letters.count(".") + 1)
    return s


def encrypt(plain, keyword, rng):
    pairs = []
    for ch in plain:
        options = []
        for a in range(10):
            for b in range(10):
                pair = f"{(a + 1) % 10}{(b + 1) % 10}"
                if san_letter(pair, keyword) == ch:
                    options.append(pair)
        if not options:
            raise SystemExit(f"no cell for {ch!r}")
        pairs.append(rng.choice(options))
    return pairs


def climb(pairs, model, rng, drop_l=True, passes=12):
    key = [rng.choice(KEY_ALPH) for _ in range(10)]

    def fit(k):
        return score(decode(pairs, "".join(k), drop_l), model)

    best = fit(key)
    for _ in range(passes):
        moved = False
        order = list(range(10))
        rng.shuffle(order)
        for i in order:
            current = key[i]
            choice = current
            choice_score = best
            for letter in KEY_ALPH:
                key[i] = letter
                nxt = fit(key)
                if nxt > choice_score:
                    choice_score = nxt
                    choice = letter
            key[i] = choice
            if choice != current:
                moved = True
                best = choice_score
        if not moved:
            break
    word = "".join(key)
    return word, best, decode(pairs, word, drop_l)


def known_keys(pairs, model):
    words = [
        "sanatorium", "fabrykaaa", "granitgran", "uranusuran", "walawalawa",
        "jodlajodla", "termitterm", "kedywkedyw", "rolnikroln", "czestochow",
        "inspektor", "burzaburza", "nurtanurta", "ponuryporu", "wajdelotaa",
    ]
    out = []
    for word in words:
        key = (word + "a" * 10)[:10]
        if any(c not in KEY_ALPH for c in key):
            continue
        plain = decode(pairs, key)
        out.append((score(plain, model), key, plain))
    return sorted(out, reverse=True)[:5]


def checksums(groups):
    rows = []
    for name, pred in [
        ("last=sum", lambda a, b, c: (a + b) % 10 == c),
        ("last=diff", lambda a, b, c: (a - b) % 10 == c),
        ("mid=sum", lambda a, b, c: (a + c) % 10 == b),
        ("first=sum", lambda a, b, c: (b + c) % 10 == a),
        ("allzero", lambda a, b, c: (a + b + c) % 10 == 0),
    ]:
        ok = n = 0
        for g in groups:
            if "?" in g or len(g) != 3 or not g.isdigit():
                continue
            a, b, c = (int(x) for x in g)
            n += 1
            ok += pred(a, b, c)
        rows.append((name, ok, n))
    return rows


def digit_stats(groups):
    cols = [Counter() for _ in range(3)]
    for g in groups:
        if len(g) == 3 and g.isdigit():
            for i, ch in enumerate(g):
                cols[i][ch] += 1
    return cols


def main():
    raw = CORPUS.read_text(encoding="utf-8", errors="replace")
    model = build_model(raw)
    groups = load_groups()
    control_src = (
        "organista.nieklanduzy."
        "meldunek.inspektoratu.czestochowa.stop.brak.zmian.na.odcinku.aa"
    )
    # The square has no q, v, x. The control uses only letters the square can write.
    assert decode(
        "75 96 28 44 65 20 37 79 19 21 93 06 84 61 91 22 74 25 56 17 58".split(),
        "sanatorium",
    ) == "organista.niekłanduży"
    print("published control: organista.niekłanduży")

    rng = random.Random(20261218)
    for length in (35, 83):
        plain = control_src[:length]
        pairs = encrypt(plain, "sanatorium", rng)
        key, sc, got = climb(pairs, model, rng)
        same = got.replace("ł", "l").replace("ż", "z") == plain.replace("ł", "l")
        print(f"CONTROL len={length} recovered_plain={same} score={sc:.3f}")
        print(f"  keyword={key}")
        print(f"  plain  ={plain}")
        print(f"  output ={got}")

    pair_rows = {
        "4891": [g for g in groups["4891"] if "?" not in g and len(g) == 2],
    }
    print("\n4891 known keywords")
    for sc, key, plain in known_keys(pair_rows["4891"], model):
        print(f"  {sc:.3f} {key} {plain}")
    print("4891 anneal")
    best = None
    for seed in range(8):
        key, sc, plain = climb(pair_rows["4891"], model, random.Random(seed))
        print(f"  seed {seed} {sc:.3f} {key} {plain}")
        if best is None or sc > best[0]:
            best = (sc, key, plain)
    print("4891 best", best)

    for target in ("4889", "4890"):
        gs = [g for g in groups[target] if len(g) == 3 and g.isdigit()]
        print(f"\n{target} n={len(gs)} types={len(set(gs))} repeats={[g for g,n in Counter(gs).items() if n>1]}")
        print(" checksum", checksums(gs))
        print(" digit columns", [dict(c) for c in digit_stats(gs)])
        for drop in (0, 1, 2):
            pairs = [g[:drop] + g[drop + 1:] for g in gs]
            print(f" drop digit {drop}, known")
            for sc, key, plain in known_keys(pairs, model)[:3]:
                print(f"   {sc:.3f} {key} {plain[:90]}")
            local = None
            for seed in range(4):
                key, sc, plain = climb(pairs, model, random.Random(1000 * drop + seed))
                if local is None or sc > local[0]:
                    local = (sc, key, plain)
            print(f"  anneal best {local[0]:.3f} {local[1]} {local[2][:120]}")


if __name__ == "__main__":
    main()
