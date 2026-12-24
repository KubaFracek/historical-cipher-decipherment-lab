"""Local transcription QA. Run from HistoricalCiphers. No network or model calls."""
import argparse
import csv
import json
import math
import random
import re
from collections import Counter
from pathlib import Path


def read(path):
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as src:
        for r in csv.DictReader(src, delimiter="\t"):
            key = int(r["page"]), int(r["line"])
            if key in rows:
                raise ValueError(f"{path}: duplicate {key}")
            rows[key] = r["tokens"]
    return rows


def write(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, delimiter="\t", lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def digits(raw):
    s = re.sub(r"\{[^{}]*\}|\s+", "", raw)
    if not re.fullmatch(r"[0-9?]+", s):
        raise ValueError(f"unrecognised numeric row: {raw!r}")
    return s


def distance(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        curr = [i]
        for j, y in enumerate(b, 1):
            curr.append(min(prev[j]+1, curr[-1]+1, prev[j-1]+(x != y)))
        prev = curr
    return prev[-1]


def pairs(s, offset):
    return re.findall("..", s[offset:])


def fit(rows):
    # No key or language input. Estimate which alignment concentrates the pairs.
    counts = Counter(t for s in rows for i in (0, 1) for t in pairs(s, i) if "?" not in t)
    for _ in range(10):
        def score(seq):
            return sum(math.log(counts[t]+.4) for t in seq) / max(1, len(seq))
        counts = Counter(t for s in rows for t in max((pairs(s, i) for i in (0, 1)), key=score)
                         if "?" not in t)
    return counts


def pair_table(working):
    rows = {k: digits(r) for k, r in working.items()}
    counts = fit(list(rows.values()))
    tail = ""
    for k, s in rows.items():
        def score(i):
            seq = pairs(s, i)
            return sum(math.log(counts[t]+.4) for t in seq)/max(1, len(seq))
        i = max((0, 1), key=score)
        join = tail+s[:i]
        seq = pairs(s, i)
        tail = s[i+2*len(seq):]
        rare = [t for t in seq if counts[t] < 3]
        if join and (len(join) != 2 or counts[join] < 3):
            rare.insert(0, "join="+join)
        yield (*k, s[:i], " ".join(seq), tail, join, " ".join(rare))


def align(s, vocab):
    def rank(i):
        seq = pairs(s, i)
        return sum(t in vocab for t in seq), -sum(t not in vocab for t in seq)
    i = max((0, 1), key=rank)
    return i, pairs(s, i)


def coverage(rows, vocab):
    c = Counter(t in vocab for s in rows for t in align(s, vocab)[1])
    return c[True], sum(c.values())


def control(rows, seed=7531, n=500):
    # Freeze on page 3 alone. The real and shuffled rows get identical phase search.
    freq = fit([s for (p, _), s in rows.items() if p == 3])
    vocab = {t for t, f in freq.items() if f >= 2}
    test = [s for (p, _), s in rows.items() if p in (1, 2)]
    rng = random.Random(seed)
    scores = []
    for _ in range(n):
        hits, total = coverage(["".join(rng.sample(s, len(s))) for s in test], vocab)
        scores.append(hits/total)
    return dict(p3_vocabulary=sorted(vocab), p1_p2_hits_total=coverage(test, vocab),
                trials=n, seed=seed, shuffled_mean=sum(scores)/n, shuffled_max=max(scores))


def queue(rows):
    """Select rows from ONE reading. The second reading is used only for evaluation."""
    vocab = {t for t, f in fit(list(rows.values())).items() if f >= 3}
    flags = {k: [] for k in rows}
    previous = None
    tail = ""
    for k, s in rows.items():
        i, seq = align(s, vocab)
        if "?" in s:
            flags[k].append("uncertain")
        if any(t not in vocab for t in seq):
            flags[k].append("rare")
        if previous and previous[0] == k[0] and previous[1]+1 == k[1]:
            if bool(tail) != bool(i) or (tail and tail+s[0] not in vocab):
                flags[k].append("join")
                flags[previous].append("join")
        tail = s[-1] if (len(s)-i) % 2 else ""
        previous = k
    return flags


def audit(a, b, out):
    if a.keys() != b.keys():
        raise ValueError(f"unmatched lines: {a.keys() ^ b.keys()}")
    aa = {k: digits(a[k]) for k in sorted(a)}
    bb = {k: digits(b[k]) for k in aa}
    flags = queue(aa)
    diff = {k for k in aa if aa[k] != bb[k]}
    selected = {k for k in aa if flags[k]}
    write(out/"review.tsv", "page line first_pass_flags edit_distance A B",
          ((*k, ",".join(flags[k]), distance(aa[k], bb[k]), a[k], b[k])
           for k in aa if k in selected | diff))
    write(out/"second_pass.tsv", "page line", sorted(selected))
    return dict(rows=len(aa), lengths=[sum(map(len, x.values())) for x in (aa, bb)],
                matching=len(aa)-len(diff), differences=len(diff),
                edits=sum(distance(aa[k], bb[k]) for k in aa),
                flagged=len(selected), flagged_differences=len(diff & selected),
                missed=sorted(diff - selected))


def pilot(root):
    a, b, c = [read(root / name / "rows.tsv") for name in ("sol7531", "check7531", "sol7512")]
    stats = audit(a, b, root)
    stats.update(A=control({k: digits(r) for k, r in a.items()}),
                 B=control({k: digits(r) for k, r in b.items()}))
    decisions = read(Path(__file__).with_name("reviewed.tsv"))
    if not decisions.keys() <= a.keys():
        raise ValueError("reviewed row absent from source")
    order = sorted(a, key=lambda k: ((3, 1, 2).index(k[0]), k[1]))
    working = {k: decisions.get(k, a[k]) for k in order}
    write(root/"working7531.tsv", "page line tokens source",
          ((*k, v, "review" if k in decisions else "A") for k, v in working.items()))
    write(root/"pairs7531.tsv", "page line head pairs tail join_from_previous check", pair_table(working))
    stats["working"] = control({k: digits(v) for k, v in working.items()})
    for line in (8, 13):
        k = 3, line
        if c[k].split().count("96") != 1:
            raise ValueError(f"check R7512 line {line}")
        c[k] = c[k].replace("96", "46")
    write(root/"working7512.tsv", "page line tokens source",
          ((*k, v, "review" if k in [(3, 8), (3, 13)] else "A") for k, v in c.items() if v))
    groups = [t for row in c.values() for t in row.split() if t != "/"]
    stats["R7512"] = dict(rows=sum(bool(v) for v in c.values()), groups=len(groups),
                           above_100=sum(int(t.replace("?", "0"))>100 for t in groups),
                           uncertain=sum("?" in t for t in groups))
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("scratch/exp44"))
    parser.add_argument("--first", type=Path, help="single numeric TSV for a fresh second-pass queue")
    parser.add_argument("--second", type=Path, help="optional full control TSV for the same lines")
    args = parser.parse_args()
    if args.second and not args.first:
        parser.error("--second requires --first")
    if args.first:
        if args.root == Path("scratch/exp44"):
            parser.error("use --root with a separate output directory for new material")
        rows = read(args.first)
        first = {k: digits(rows[k]) for k in sorted(rows)}
        flags = queue(first)
        args.root.mkdir(parents=True, exist_ok=True)
        write(args.root/"second_pass.tsv", "page line", (k for k in first if flags[k]))
        result = dict(rows=len(rows), flagged=sum(bool(x) for x in flags.values()))
        if args.second:
            result = audit(rows, read(args.second), args.root)
    else:
        result = pilot(args.root)
    report = json.dumps(result, indent=2)
    (args.root/"report.json").write_text(report+"\n", encoding="utf-8")
    print(report)
