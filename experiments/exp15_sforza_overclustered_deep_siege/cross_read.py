"""EXP15 follow-up. Audit the November edits and transfer clean labels to mixed s29."""
import argparse
import csv
from io import StringIO
import json
from pathlib import Path
import re
from string import ascii_lowercase
import sys
from collections import Counter, defaultdict
from math import log

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.exp15_sforza_overclustered_deep_siege.pair_check import SOURCE, read
from experiments.exp19_machiavelli_1510.contexts import scorer

INPUTS = {
    **SOURCE,
    "ctts/w70.txt": "b164f114cbf43008a115f89a296ffc07aae4ce49de8402b0c11e14632ef16e63",
    "ctts/w80.txt": "2e5a2682742db63dad4184ccdfb94b044a80b1f44921f43a6a68640d00898d69",
    "ctts/w100.txt": "3de06c30725b5a39dfe7469b6020657c8256b7657431a6408a00cef9042567c0",
    "ctts/hand_edits.json": "2870059545ca92673081db6be133fe202d4e1128703babea711bfe389550408b",
    "ctts/hfin_rules.txt": "7eda20561461ed540a061775a625cd656c27981723862d661778f9a55fbd8f09",
}
OUT = ROOT / "data/processed/r5464_s29.tsv"
# CypherSolver token_rules.py, 7 November (commit f0a26511f58e).
RULES = {("s15", "s15"): "s04", ("s07", "s15"): "s00",
         ("s37", "s46"): "s46", ("s57", "s15"): "s00"}


def november(rows, data, key):
    """Replay box edits (zero based within each row) and the historical rule order."""
    edits = json.loads("\n".join(data["hand_edits.json"]))
    earlier, merges, uses = [], [], Counter()

    def label(t):
        return f"s{int(t[1:]):02d}"

    for i, row in enumerate(rows, 1):
        edit = edits.get(f"P1:{i}" if i <= 50 else f"P2:{i-50}", {})
        assert set(edit) <= {"del", "merge", "split", "lab"}
        slots = [[s.removesuffix("x")] for s in row]
        for j in edit.get("del", []):
            slots[j] = []
        for j, t in edit.get("lab", {}).items():
            slots[int(j)] = [label(t)]
        for j, (_, a, b) in edit.get("split", {}).items():
            slots[int(j)] = [label(a), label(b)]
        for j, end, t in edit.get("merge", []):
            assert end == j+1
            if row[j:end+1] == ["s07", "s15"] and label(t) == "s00":
                merges.append((i, j+1))
            slots[j], slots[end] = [label(t)], []
        tokens = [t for slot in slots for t in slot]
        final = []
        j = 0
        while j < len(tokens):
            pair = tuple(tokens[j:j+2])
            if pair in RULES:
                uses[pair] += 1
                final.append(RULES[pair])
                j += 2
            else:
                final.append(tokens[j])
                j += 1
        earlier.append(final)
    assert earlier == [s.split() for s in data["hfin_rules.txt"]]
    assert sum(map(len, earlier)) == 3169 and not earlier[49]
    assert len(merges) == 5 and uses["s07", "s15"] == 19
    print("Hand merges", merges, "then", uses)
    return ["".join(key[t] for t in row) for row in earlier]


def align(a, b, pairs):
    # Each box takes 1..3 consecutive symbols. At s29 no child label is favoured.
    ca, cb = Counter(), Counter()
    for (x, y), n in pairs.items():
        ca[x] += n
        cb[y] += n
    if len(a) == len(b):
        return [[y] for y in b]
    extra = len(b) - len(a)
    paths = {0: (0, [])}
    for j, x in enumerate(a):
        new = {}
        for used, (score, prefix) in paths.items():
            for n in range(1, min(3, extra - used + 1)+1):
                group = b[j+used:j+used+n]
                end = used+n-1
                gain = -3*(n-1)
                if n == 1 and x != 's29':
                    y = group[0]
                    gain = log((pairs[x, y]+0.04)*3000 / ((ca[x]+1)*(cb[y]+1)))
                if end not in new or score+gain > new[end][0]:
                    new[end] = score+gain, prefix+[group]
        paths = new
    return paths[extra][1]


def fit(v, w, k, omit, first_leaf=False):
    train = [(a,b) for i,(a,b) in enumerate(zip(v,w,strict=True),1) if i not in (omit,50)
             and (not first_leaf or i < 50)]
    pairs = Counter((x,y) for a,b in train if len(a)==len(b) for x,y in zip(a,b) if x!='s29')
    for _ in range(4):
        pairs = Counter((x,ys[0]) for a,b in train for x,ys in zip(a,align(a,b,pairs))
                        if len(ys)==1 and x!='s29')
    counts = defaultdict(Counter)
    for (x,y),n in pairs.items():
        counts[y][k[x]] += n
    return align(v[omit-1],w[omit-1],pairs), counts


def transfer(group, counts, minimum=10):
    letters = []
    for y in group:
        if len(counts[y]) != 1 or sum(counts[y].values()) < minimum:
            return ''
        letters.append(next(iter(counts[y])))
    return ''.join(letters)


def infer(tracks, j, minimum=10, shift=0):
    votes = [transfer(seq[(j+shift) % len(seq)], c, minimum) for seq, c in tracks]
    return votes[0] if len(set(votes)) == 1 else ""


def large_marks(v, key, data, raw):
    """Evaluate every large s15 outside the archive stamp, without changing its key."""
    boxes = iter(line.split() for p in (1, 2) for line in data[f"R5464_P{p}_positions.txt"]
                 if line.strip())
    marks = []
    for i, row in enumerate(v, 1):
        for j, t in enumerate(row):
            x, y, w, h, num = next(boxes)
            assert int(num) == int(t[1:3])
            if t == "s15" and i != 50:
                left = "".join(key[s] for s in row[:j]).replace(".", "")[-4:]
                right = "".join(key[s] for s in row[j+1:]).replace(".", "")[:4]
                marks.append((int(float(w)*float(h)), i, j+1, left, right))
    assert next(boxes, None) is None and len(marks) == 62
    marks.sort(reverse=True)
    assert [r[0] for r in marks[:4]] == [4422, 2891, 2750, 840]
    assert "maese.dovenvtoamilano" in raw[74]+raw[75]
    for model in ["italian", "renaissance_italian"]:
        f = scorer(model)
        for area, i, j, left, right in marks[:3]:
            gains = {c: f(left+c+right)-f(c)-f(left+right) for c in ascii_lowercase}
            ordered = sorted(gains, key=gains.get, reverse=True)
            print(model, i, j, area, left, right, [(c, round(gains[c], 2)) for c in ordered[:3]])
            if i == 75:
                assert ordered.index("n") == (1 if model == "italian" else 0)
        path = ROOT / f"data/processed/language_models/{model}_lexicon.json"
        lex = json.loads(path.read_text(encoding="utf-8"))
        hits = [w for w in lex if re.fullmatch("ese[a-z]?do", re.sub(r"([bcdfghjklmnpqrstvwxz])\1", r"\1", w))]
        assert hits == ["essendo"]
        print(model, {s: lex[s] for s in hits + ["venuto", "milano"]})


def experiment(data):
    v = [s.split() for s in data["tokens_s37split.txt"]]
    views = [[s.split() for s in data[f"w{n}.txt"]] for n in (70, 80, 100)]
    assert len(v) == 84 and sum(map(len, v)) == 3279
    for view in views:
        assert sum(map(len, view)) == 3360
        assert all(len(a) <= len(b) for a,b in zip(v,view,strict=True))
    key = {a["sign"]: a["value"].replace("(null)", ".")
           for a in csv.DictReader(data["r5464_key_v3.tsv"], delimiter="\t")}
    raw = ["".join(key[t] for t in row) for row in v]
    assert [f"{i:02} {line}" for i,line in enumerate(raw,1)] == data["r5464_decryption.txt"]
    previous = november(v, data, key)
    assert "scrivere" in previous[3] and "pvblico" in previous[36]
    assert "defensione" in previous[43] and "secretafintanto" in previous[44]
    large_marks(v, key, data, raw)
    records = []
    for i,row in enumerate(v,1):
        if "s29" not in row:
            continue
        tracks = [fit(v, w, key, i) for w in views]
        one = [fit(v, w, key, i, True) for w in views] if i>50 else None
        for j,t in enumerate(row):
            if t != "s29":
                continue
            left = "".join(key[x] for x in row[:j])[-7:]
            right = "".join(key[x] for x in row[j+1:])[:7]
            rec = dict(line=i, token=j+1, left=left, right=right)
            for size, (seq, counts) in zip([70,80,100],tracks):
                group = seq[j]
                rec[f"w{size}"] = "+".join(group)
                rec[f"support{size}"] = "+".join(
                    ",".join(f"{letter}={n}" for letter,n in sorted(counts[y].items())) or "-"
                    for y in group)
            rec.update(vote=infer(tracks,j) if i!=50 else "STAMP", min20=infer(tracks,j,20),
                       leaf1=infer(one,j) if one else "-", prev=infer(tracks,j,shift=-1),
                       following=infer(tracks,j,shift=1))
            records.append(rec)
    assert len(records) == 48
    voted = {(r["line"], r["token"]): r["vote"] for r in records if r["vote"] not in ("", "STAMP")}
    assert voted == {(1,27): "sa", (2,13): "p", (4,2): "on", (17,41): "p",
                     (18,42): "n", (28,9): "so", (67,6): "sa", (71,34): "p"}
    assert all(r["vote"] == r["min20"] for r in records if r["line"] != 50)
    assert all(r["vote"] == r["leaf1"] for r in records if r["line"] > 50)
    assert all(value not in (r["prev"], r["following"]) for r in records
               if (value := voted.get((r["line"], r["token"]))))
    print("Predictions", voted)
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, default=ROOT / "scratch/r5464_cross_read")
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    records = experiment(read(args.folder, args.fetch, INPUTS))
    buf = StringIO()
    writer = csv.DictWriter(buf, list(records[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows({k: value if value != "" else "-" for k, value in rec.items()} for rec in records)
    if args.write:
        OUT.write_text(buf.getvalue(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != buf.getvalue():
        raise ValueError("Saved site table differs")
