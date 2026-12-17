"""EXP41: structure of the coded runs in R5485 (Antonio de Leyva, 23 January 1529).

Reads the token transcription and reports how the signs are built: a base sign,
then either a superscript number or one mark (cross above, stroke after, two
ticks below, underline, struck through). It also lists repeated runs.
No decipherment is claimed.
"""
import collections
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
MARKS = ["''", "+", "-", "_", "/"]


def read_tokens(path=HERE / "r5485_p1_tokens.txt"):
    rows = []
    for line in open(path, encoding="utf8"):
        if line.startswith("#") or not line.strip():
            continue
        n, *toks = line.split()
        rows.append((n, toks))
    return rows


def split(tok):
    """Return (base, mark); mark is a number string, one of MARKS, or ''."""
    m = re.fullmatch(r"(.+?)(\d+)", tok)
    if m:
        return m.group(1), m.group(2)
    for mk in MARKS:
        if tok.endswith(mk) and len(tok) > len(mk):
            return tok[: -len(mk)], mk
    return tok, ""


def repeats(toks, least=3):
    """Runs of `least` or more tokens that occur more than once, longest first."""
    found = {}
    for n in range(8, least - 1, -1):
        c = collections.Counter(tuple(toks[i:i + n]) for i in range(len(toks) - n + 1))
        for run, k in c.items():
            if k > 1 and not any(" ".join(run) in f for f in found):
                found[" ".join(run)] = k
    return found


def main():
    rows = read_tokens()
    toks = [t for _, r in rows for t in r]
    kinds = collections.Counter("number" if split(t)[1].isdigit() else (split(t)[1] or "plain") for t in toks)
    numbered = collections.defaultdict(set)
    for t in toks:
        b, m = split(t)
        if m.isdigit():
            numbered[b].add(m)
    print(f"{len(toks)} signs, {len(set(toks))} different")
    print("by kind:", dict(kinds))
    print("numbered signs (base: numbers seen):", {b: sorted(v, key=int) for b, v in sorted(numbered.items())})
    print("repeated runs:")
    for run, k in repeats(toks).items():
        print(f"  {k}x  {run}")


if __name__ == "__main__":
    sys.exit(main())
