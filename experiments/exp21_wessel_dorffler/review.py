"""Review the 75 lines of Wessel and test constrained German repairs.

The keys and the earlier transcription are read from hash-checked public inputs.
All proposed changes use 1-based positions in the original rows.
"""
import argparse
from collections import Counter
import csv
from functools import lru_cache

if __package__:
    from . import replay
else:
    import replay


SOURCES = {**replay.SOURCES,
    "decryption.txt": (replay.BASE + "targets/wessel1771/decryption.txt",
                       "29d884048ce919d3bbcd5be0ffcffe567492dc0386515051f514ca577713b7de"),
    "w26.jpg": (replay.PL + "e4a9a8f92d61d1bec9cdafe87f7d064c4a89927b98d562fd00f0470ee329be94_max",
                "47dfe0ef2b1556f726901e36db02ee2971ca752f2f18f96f105475a958a3c1ad"),
    "w27.jpg": (replay.PL + "6ef9f3b77dbdfa14b4c7042dcc7128634b5553e6ce46dea1370ba5a3e86fccca_max",
                "56b80bd124fe3097c6fe3908b0030409ef5cb9e52f73725e2cb597076a34e595"),
    "w28.jpg": (replay.PL + "f76ed07cb22438486ec4bac5be5802d3b7ff9418c7aa3f678fb1b1ca95adca2f_max",
                "c17a458bc673de421e9c679f3e8d4fa41125630ace6b072f4982fcbe566f96f3"),
}

# (scan, row, position, previous, proposed). No additions to the key.
# JOIN is a possible pen stroke joining two letters, HOOK an unexpanded ending.
# Retain the uncertain square at s27-g11.09. No letter forced from context.
REVIEW = [
    (26, 2, 12, "n*", "n**"),
    (26, 13, 18, "n*", "n**"),
    (26, 16, 17, "?", "J*"),
    (26, 17, 3, "?", "O*"),
    (27, 2, 6, "U*", "L*"),
    (27, 3, 3, "V*", "V"),
    (27, 4, 1, "?", "n**"),
    (27, 4, 2, "V*", "V"),
    (27, 8, 1, "?", "7*"),
    (27, 9, 5, "n*", "n**"),
    (27, 9, 14, "U", "HOOK"),
    (27, 11, 14, "?", "J*"),
    (27, 13, 6, "?", "O*"),
    (27, 14, 12, "L**", "L*"),
    (27, 15, 17, "n*", "n**"),
    (27, 17, 17, "r**", "n**"),
    (27, 18, 11, "n*", "n**"),
    (28, 1, 6, "n*", "n**"),
    (28, 13, 7, "?", "HOOK"),
    (28, 13, 13, "?", "JOIN"),
    (28, 16, 12, "n*", "n**"),
    (29, 2, 10, "?", "D"),
    (29, 2, 20, "7*", "7**"),
    (29, 3, 8, "n*", "n**"),
    (29, 10, 1, "?", "r"),
    (29, 12, 3, "n*", "n**"),
    (29, 12, 12, "D", "J"),
    (29, 13, 7, "n*", "n**"),
]
MARKS = {"HOOK": "[…]", "JOIN": "·", "?": "[?]", ">": ","}

# Separate and later cipher beside the March text. Literal groups below the
# April interlinear Polish, transcribed from the right columns.
REPLY = {
    "26 Ad 1 nowiny": "n* L* C O** n* V",
    "28 Ad 4 starosta": "U* n O* n** L* U* n O*",
    "28 Ad 4 Smotrycki": "U* J L* n n** V 7* O O**",
    "29 Ad 6 wcale": "C 7* O* 7** L",
    "29 Ad 6 proiektami": "r* n** L* O** L O n O* J O**",
}


def read_rows(lines, key):
    rows = {}
    for line in lines:
        if not line or line.startswith("#"):
            continue
        label, tokens, original = line.split("\t")
        signs = tokens.split()
        if label in rows or "".join(key.get(t, "_") for t in signs) != original:
            raise ValueError(f"Original transcription mismatch at {label}")
        rows[label] = signs
    return rows


def review(rows, key, proposals=REVIEW):
    revised = {label: row.copy() for label, row in rows.items()}
    for scan, row, i, old, new in proposals:
        label = f"s{scan}-g{row:02}"
        signs = revised[label]
        if i < 1 or i > len(signs) or signs[i-1] != old or new not in key | MARKS:
            raise ValueError(f"Invalid proposal at {label}.{i}")
        signs[i-1] = new
    return revised


def polish():
    key = replay.key_table("wkey.tsv")
    rows = read_rows((replay.CACHE / "decryption.txt").read_text(encoding="utf-8").splitlines(), key)
    revised = review(rows, key)
    legend = key | MARKS
    output = replay.CACHE / "wessel_review.tsv"
    outcomes = Counter()
    with output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["row", "original", "proposed", "changes"])
        for label, signs in revised.items():
            raw = "".join(key.get(t, "_") for t in rows[label])
            result = "".join(legend[t] for t in signs)
            changes = []
            for i, (a, b) in enumerate(zip(rows[label], signs, strict=True), 1):
                if a == "?":
                    outcomes["letter" if b in key else b] += 1
                if a != b:
                    changes.append(f"{i}:{a}->{b}")
            writer.writerow([label, raw, result, " ".join(changes)])
            if changes or "?" in signs:
                print(label, result, *changes)
    print(len(rows), "rows.", sum(outcomes.values()), "question marks:", dict(outcomes))
    print("All rows saved to", output)
    for label, sequence in REPLY.items():
        print("April", label, "=>", replay.decode(sequence, key))


def fits(key, target, pattern, limit):
    """Enumerate spellings with fixed group widths and a digit substitution budget.

    ? means an unseen digit. * means one unseen group of any width. No nulls
    are inserted. Only the supplied gloss is tested, never inferred.
    """
    @lru_cache(None)
    def search(i, rest, budget):
        if i == len(pattern):
            return [(0, ())] if not rest else []
        seen = pattern[i]
        answers = []
        for number, value in key.items():
            if not value or not rest.startswith(value):
                continue
            if seen != "*" and len(seen) != len(number):
                continue
            cost = 0 if seen == "*" else sum(a != "?" and a != b for a, b in zip(seen, number))
            if cost <= budget:
                for extra, tail in search(i+1, rest[len(value):], budget-cost):
                    answers.append((cost+extra, (number,) + tail))
        return answers

    return sorted(search(0, target, limit))


def german():
    key = replay.key_table("key.tsv") | replay.key_table("fix.tsv")
    left1, left2, left3 = [line.split() for line in replay.GERMAN[-3:]]
    if left1[-1] != "10~" or left2[-1] != "~":
        raise ValueError("Check clipped groups")
    cases = [
        ("seinem", left1[-7:-3], 1),
        ("leydet", ["10?"] + left2[:3], 1),
        ("auss", left3[3:4], 1),
        ("he", ["*"], 0),
        ("he", ["*", "*"], 0),
    ]
    for target, groups, limit in cases:
        variants = fits(key, target, groups, limit)
        print(target, groups, "=>", variants)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    replay.prepare(parser.parse_args().fetch, SOURCES)
    polish()
    german()
