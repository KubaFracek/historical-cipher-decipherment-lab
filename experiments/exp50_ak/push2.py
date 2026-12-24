"""Two systems that actually broke other AK numeric texts.

1. Sanatorium kept as the square (the 1943 order says the key stays "S...")
   with a short digit additive, the camouflage described for numeric codes.
2. A first-column window, the construction recovered for Iskra-Dog, here
   widened to ten digits so a zero is legal.

Each system is accepted only after it recovers a same-length control.
"""
import importlib.util
import itertools
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("push", HERE / "push.py")
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


def shift_pair(pair, k, which="both"):
    if "?" in pair or not pair.isdigit():
        return pair
    out = []
    for i, ch in enumerate(pair):
        add = k if which == "both" or (which == "first" and i == 0) or (which == "second" and i == 1) else 0
        out.append(str((int(ch) + add) % 10))
    return "".join(out)


def cell_column(keyword, a, b):
    alph = p.SQUARE
    if keyword[a] not in alph:
        return "?"
    start = alph.index(keyword[a])
    return alph[(start + b) % len(alph)]


def decode_column(pairs, keyword, swap=False):
    out = []
    for pair in pairs:
        if "?" in pair or len(pair) != 2 or not pair.isdigit():
            out.append("?")
            continue
        a = p.row_col(pair[1] if swap else pair[0])
        b = p.row_col(pair[0] if swap else pair[1])
        out.append(cell_column(keyword, a, b))
    return "".join(out)


def encode_column(keyword, letter, rng):
    letter = letter.translate(p.FOLD).lower()
    if letter not in p.SQUARE:
        letter = "."
    choices = []
    for a in range(10):
        start = p.SQUARE.index(keyword[a])
        b = (p.SQUARE.index(letter) - start) % len(p.SQUARE)
        if b <= 9:
            choices.append(str((a + 1) % 10) + str((b + 1) % 10))
    if not choices:
        raise ValueError(letter)
    return rng.choice(choices)


def climb_column(pairs, logp, floor, swap, restarts, seed):
    rng = random.Random(seed)
    best = None
    for _ in range(restarts):
        key = [rng.choice(p.SQUARE) for _ in range(10)]
        cur = p.score(decode_column(pairs, key, swap), logp, floor)
        improved = True
        while improved:
            improved = False
            for pos in range(10):
                old = key[pos]
                local, pick = cur, old
                for letter in p.SQUARE:
                    key[pos] = letter
                    sc = p.score(decode_column(pairs, key, swap), logp, floor)
                    if sc > local:
                        local, pick = sc, letter
                key[pos] = pick
                if pick != old:
                    cur = local
                    improved = True
        if best is None or cur > best[0]:
            best = (cur, "".join(key), decode_column(pairs, key, swap))
    return best


def slips():
    out = {"4891": [g for g in p.load_groups("4891") if len(g) == 2]}
    for cid in ("4889", "4890"):
        groups = p.load_groups(cid)
        for pos in range(3):
            out[f"{cid}-d{pos}"] = p.drop(groups, pos)
        digits = "".join(groups)
        out[cid + "-pair0"] = [digits[i:i + 2] for i in range(0, len(digits) - 1, 2)]
        out[cid + "-pair1"] = [digits[i:i + 2] for i in range(1, len(digits) - 1, 2)]
    return out


def additive_control(logp, floor, text):
    rng = random.Random(3)
    sample = text[42000:42083]
    pairs = [p.encode_letter("sanatorium", ch, rng) for ch in sample]
    shifted = [shift_pair(pair, 4) for pair in pairs]
    found = None
    for k in range(10):
        got = p.decode([shift_pair(pair, -k) for pair in shifted], "sanatorium")
        if got == sample:
            found = k
    print("additive control recovered k", found, "expect 4")
    if found != 4:
        raise SystemExit("additive control failed")
    return sample


def column_control(logp, floor, text):
    rng = random.Random(5)
    key = "sanatorium"
    sample = text[43000:43083]
    try:
        pairs = [encode_column(key, ch, rng) for ch in sample]
    except ValueError as err:
        print("column key cannot encode", err)
        raise SystemExit(1)
    best = climb_column(pairs, logp, floor, False, restarts=6, seed=9)
    print("column control match", best[2] == sample, "score", round(best[0], 3), "key", best[1])
    print(" ", best[2])
    if best[2] != sample:
        raise SystemExit("column control failed")


def best_additive(pairs, logp, floor):
    best = None
    for which in ("both", "first", "second"):
        span = range(10) if which != "both" else range(10)
        # period 1
        for k in span:
            got = p.decode([shift_pair(pair, -k, which) for pair in pairs], "sanatorium")
            sc = p.score(got, logp, floor)
            if best is None or sc > best[0]:
                best = (sc, f"p1-{which}-{k}", got)
        # period 2 and 3 on both digits only
        if which == "both":
            for period in (2, 3):
                for key in itertools.product(range(10), repeat=period):
                    shifted = []
                    for i, pair in enumerate(pairs):
                        shifted.append(shift_pair(pair, -key[i % period]))
                    got = p.decode(shifted, "sanatorium")
                    sc = p.score(got, logp, floor)
                    if best is None or sc > best[0]:
                        best = (sc, f"p{period}-{key}", got)
    return best


def main():
    text = p.corpus_letters()
    logp, floor = p.build_model(text)
    additive_control(logp, floor, text)
    column_control(logp, floor, text)
    data = slips()
    print("polish reference", round(p.score(text[44000:44083], logp, floor), 3))
    rng = random.Random(1)
    noise = [f"{rng.randrange(10)}{rng.randrange(10)}" for _ in range(83)]
    null = p.climb(noise, logp, floor, False, restarts=4, seed=2)
    print("null hillclimb 83", round(null[0], 3), null[2][:40])

    for name, pairs in data.items():
        add = best_additive(pairs, logp, floor)
        col = climb_column(pairs, logp, floor, False, restarts=4, seed=4)
        print(f"{name} additive {add[0]:.3f} {add[1]}")
        if add[0] > -11:
            print(" ", add[2])
        print(f"{name} column {col[0]:.3f} {col[1]}")
        if col[0] > -11:
            print(" ", col[2])


if __name__ == "__main__":
    main()
