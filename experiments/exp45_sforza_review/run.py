"""EXP45. Read sign samples and check the submitted word counts offline."""
import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP43 = HERE.parent / "exp43_sforza_dec18"


def sample():
    with (HERE/"shapes.tsv").open(encoding="utf-8") as f:
        key = {r["label"]: r["value"] for r in csv.DictReader(f, delimiter="\t")}
    for line in (HERE/"sample.txt").read_text(encoding="utf-8").splitlines():
        n, *signs = line.split()
        yield n, " ".join(w if re.fullmatch(r"\[[^]]+\]", w)
                          else "".join(key[t] for t in w) for w in signs)


def compare_name():
    # R5511 C17. Only the name-shaped run, excluding the two trailing marks.
    src = "AI AS AB AP AP AK AI AJ AC AL AM".split()
    fixed = dict(AI="a", AS="l", AB="i", AP="s", AK="r", AJ="n", AC="d", AL="u", AM="m")
    frozen = "".join(fixed[t] for t in src)
    revised = frozen.replace("ss", "p")
    return frozen, revised, dict(sample())["19"].split()[-1]


def check_edition():
    def fold(s):
        basic = unicodedata.normalize("NFD", s.lower().replace("v", "u"))
        return "".join(ch for ch in basic if ch in "abcdefghijklmnopqrstuvwxyz")

    def lines(lang):
        return (HERE/f"reading_{lang}.txt").read_text(encoding="utf-8").splitlines()

    counts = Counter()
    for (n, raw), it, en in zip(sample(), lines("it"), lines("en"), strict=True):
        if not (it.startswith(n+" ") and en.startswith(n+" ")):
            raise ValueError(f"{n} unmatched translation")
        for token, word in zip(raw.split(), it.split()[1:], strict=True):
            if word.startswith(("[", "{")):
                counts["marked"] += 1
                continue
            if fold(word) != token or not re.fullmatch("[a-z]+", token):
                raise ValueError(f"{n} unmarked change from {token} to {word}")
            counts["unmarked"] += 1
    return dict(counts)


def audit():
    groups = {}
    for line in (HERE/"segmented.txt").read_text(encoding="utf-8").splitlines():
        if line.isdigit():
            record = line
            groups[record] = []
        elif line:
            groups[record].append(line.split())
    result = {}
    for record, lines in groups.items():
        name = "H" if record in ("5551", "5561") else record
        key = json.loads((EXP43/f"key_{name}.json").read_text(encoding="utf-8"))
        suffix = "_first_pass" if record == "5420" else ""
        rows = (EXP43/f"R{record}{suffix}.txt").read_text(encoding="utf-8").splitlines()
        c = Counter()
        for row, words in zip(rows, lines, strict=True):
            n, *tokens = row.split()
            stream = "".join("|" if t.startswith("{") else key[t] for t in tokens if t != "/")
            if stream != "".join(w.lstrip("!^~") for w in words):
                raise ValueError(f"{record}.{n} transcription mismatch")
            for j, w in enumerate(words):
                if w[0] == "^":
                    if j != 0:
                        raise ValueError("continuation must be first")
                    continue
                tag = {"!": "hole", "~": "span", "|": "clear"}.get(w[0], "read")
                c[tag] += 1
        result[record] = dict(c)
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    print("R5512 editorial slots", check_edition())
    print("R5511 published values, paired reading, R5512 candidate", compare_name())
    for label, reading in sample():
        print(label, reading)
