"""Replay provisional readings. No scans, network or external packages required."""
import csv
import hashlib
import json
import math
import random
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS = {"5420": "5420", "5466": "5466", "5551": "H", "5561": "H"}


def rows(record):
    lines = (HERE / f"R{record}.txt").read_text(encoding="utf-8").splitlines()
    return [line.split() for line in lines if line.strip()]


def key_for(record):
    return json.loads((HERE / f"key_{RECORDS[record]}.json").read_text(encoding="utf-8"))


def replay(record):
    key = key_for(record)
    for num, *tokens in rows(record):
        # Braces denote isolated clear insertions. Their function is unresolved.
        result = "".join(" " if t == "/" else t if t.startswith("{") else key[t]
                         for t in tokens)
        yield f"{record}.{num} {result}"


def brandolini():
    with (HERE / "R5505.tsv").open(encoding="utf-8", newline="") as src:
        items = list(csv.DictReader(src, delimiter="\t"))
    assert [int(r["position"]) for r in items] == list(range(25, 41))
    assert [(r["position"], r["before"], r["after"]) for r in items
            if r["before"] != r["after"]] == [("32", "S", "6")]
    table = {r["after"]: r["value"] for r in items}
    return tuple("".join(table[r[version]] for r in items) for version in ("before", "after"))


def bigrams():
    # Earlier editions from the lab. Related material, not a held-out corpus.
    counts = Counter()
    for no in (22, 23, 24, 25, 28, 29, 30, 42):
        source, = HERE.parent.glob(f"exp{no}_*/edition.txt")
        for line in source.read_text(encoding="utf-8").splitlines():
            body = re.sub(r"^\S+\s+", "", line.lower())
            letters = re.sub("[^a-z]", "", body.replace("v", "u"))
            counts.update(zip(letters, letters[1:]))
    return counts


def check(record, counts, trials=500):
    # Fixed adjacent sign pairs only. No scores for editorial additions or gaps.
    key = {t: v for t, v in key_for(record).items() if re.fullmatch("[a-z]", v)}
    pairs = Counter()
    for _, *row in rows(record):
        seq = [t for t in row if t != "/"]
        pairs.update((a, b) for a, b in zip(seq, seq[1:]) if a in key and b in key)
    totals = Counter()
    for (a, b), n in counts.items():
        totals[a] += n
    logp = {(a, b): math.log((counts[a, b] + 1) / (totals[a] + 26))
            for a in set(key.values()) for b in set(key.values())}

    def metric(k):
        return sum(n * logp[k[a], k[b]] for (a, b), n in pairs.items()) / sum(pairs.values())

    rng = random.Random(int(record))
    vals = list(key.values())
    controls = []
    for _ in range(trials):
        rng.shuffle(vals)
        controls.append(metric(dict(zip(key, vals))))
    return len(rows(record)), sum(pairs.values()), metric(key), max(controls)


def main():
    counts = bigrams()
    for record in RECORDS:
        print(*replay(record), sep="\n")
        lines, pairs, score, best = check(record, counts)
        print(f"{lines} lines, {pairs} pairs, mean log P {score:.3f}, best of 500 shuffled {best:.3f}\n")
    print("R5505 p2.1, positions 25–40:", *brandolini())
    print("R5441: no accepted key. Rows:", len(rows("5441")))
    inbox = HERE.parents[1] / "scratch" / "decode_inbox"
    for pdf in sorted(inbox.glob("IMG_R*.pdf")):
        print(pdf.name, hashlib.sha256(pdf.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
