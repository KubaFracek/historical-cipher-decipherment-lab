"""EXP20. Compare the frozen outputs and a separate VI/82-assisted transcript."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import random
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from experiments.exp19_machiavelli_1510 import run as prior

OUT = ROOT / "data/processed/exp20_machiavelli_1510.json"
URL = "https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/"
# Independent source labels. The second field is the location in VI/82.
WITNESS = {
    "p": ("a", "2r A"), "yb": ("b", "2r B"), "j0": ("bu", "2r B series"),
    "kk": ("rr", "2r Duplici"), "qq": ("nn", "2r Duplici"),
    "two": ("tt", "2r Duplici"), "ab": ("qui", "2r QU series"),
    "four": ("go", "2r G series"), "alpha": ("r", "2r R"),
    "Oplain": ("perche", "3v O"), "phiLoop": ("come", "2r Dictioni"),
    "3name": ("ciamonte", "3r Ciamonte, correction by numeral 3"),
    "tri": ("{d/cc}", "2r D and Duplici"),
}
# Mark the EXP19 label, not a new value specific to a word.
LITERAL = prior.LITERALS | {"=14"}


def norm(s):
    return re.sub("[^a-z0-9?]", "", unicodedata.normalize("NFD", s.lower()))


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def printed(source):
    """Select only the spans delimited by asterisks, including intervening numerals."""
    chunks = re.split(r'<span class="numero_paragrafo conta nosearch" id="np-\d+" data-pos="(\d+)/(\d+)">\[\d+\]</span>', source)
    parts = {(int(d), int(p)): html.unescape(re.sub("<[^>]+>", "", s))
             for d, p, s in zip(chunks[1::3], chunks[2::3], chunks[3::3], strict=True)}
    def section(d, a, b):
        body = " ".join(parts[d, p] for p in range(a, b + 1))
        if body.count("*") < 2:
            raise ValueError("Missing edition boundaries")
        return body.split("*", 1)[1].rsplit("*", 1)[0]
    return {"v134": norm(section(270, 3, 3) + section(270, 4, 9)),
            "v125": norm(section(276, 3, 8))}


def metric(ref):
    """Unit-cost Levenshtein distance via Myers' bit vectors."""
    if not ref:
        return len
    masks = {}
    for i, c in enumerate(ref):
        masks[c] = masks.get(c, 0) | 1 << i
    last = 1 << (len(ref)-1)

    def distance(test):
        vp, vn, score = -1, 0, len(ref)
        for c in test:
            x = masks.get(c, 0) | vn
            d = (((x & vp) + vp) ^ vp) | x
            pos, neg = vn | ~(d | vp), vp & d
            score += bool(pos & last) - bool(neg & last)
            shifted = (pos << 1) | 1
            vp, vn = (neg << 1) | ~(d | shifted), shifted & d
        return score
    return distance


def expand(tokens, table):
    def one(t):
        if t in LITERAL:
            return t[1:]
        if t.startswith("?"):
            return "[" + t + "]"
        return table[t]
    return "".join(map(one, tokens))


def flatten(raw):
    # Neither a lacuna nor a fork gets credit for matching a character.
    return norm(re.sub(r"\[\?[^]]+\]|\{[^}]+\}", "?", raw))


def stages():
    frozen = prior.report()
    key = frozen["key"]
    assert not key.keys() & WITNESS.keys()
    rows = {name: {r["line"]: r["signs"].split() for r in target["rows"]}
            for name, target in frozen["targets"].items()}
    yield "exp19", rows, key
    table = {**key, **{k: v[0] for k, v in WITNESS.items()}}
    for phase in ("crosswalk", "review"):
        edits = (HERE / (phase+".txt")).read_text(encoding="utf-8").splitlines()
        prior.revise(rows, [s for s in edits if s and not s.startswith("#")])
        yield phase, rows, table


def triangles(raw):
    """Use only the two pre-existing Italian scorers, without loading the printed reference."""
    from experiments.exp19_machiavelli_1510.contexts import scorer
    models = [scorer(lang) for lang in ("renaissance_italian", "italian")]
    parts = raw.split("{d/cc}")
    rows = []
    for left, right in zip(parts, parts[1:]):
        l, r = left[-4:], right[:4]
        assert re.fullmatch("[a-z]+", l+r)
        # Compare whole windows including the prior cost of an extra letter.
        delta = [f(l+"d"+r)-f(l+"cc"+r) for f in models]
        votes = ["d" if n > 0 else "cc" if n < 0 else "?" for n in delta]
        rows.append(dict(left=l, right=r, votes=votes))
    return rows


def report(refs, trials=200):
    rng = random.Random(prior.SEED)
    result = {}
    for phase, docs, table in stages():
        for name, lines in docs.items():
            ref = refs[name]
            doc = result.setdefault(name, dict(n=len(ref), reference_sha256=digest(ref)))
            distance = metric(ref)
            raw = [dict(line=k, signs=" ".join(v), raw=expand(v, table)) for k, v in lines.items()]
            seq = sum(lines.values(), [])
            text = flatten(expand(seq, table))
            edits = distance(text)
            doc[phase] = dict(edits=edits, agreement=1-edits/len(ref),
                              length=len(text), unknown=text.count("?"), groups=len(seq))
            if phase == "exp19":
                values = list(table.values())
                null = []
                for _ in range(trials):
                    rng.shuffle(values)
                    shuffled = dict(zip(table, values, strict=True))
                    null.append(distance(flatten(expand(seq, shuffled))))
                doc["null"] = dict(trials=trials, best=min(null),
                                   at_least_as_good=sum(n <= edits for n in null))
            if phase == "review":
                doc["rows"] = raw
                if name == "v125":
                    doc["triangles"] = triangles("".join(row["raw"] for row in raw))
    return dict(seed=prior.SEED, source=URL, targets=result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("volume", type=Path, help="Local UTF-8 Portale Machiavelli volume VI HTML")
    args = parser.parse_args()
    saved = report(printed(args.volume.read_text(encoding="utf-8")))
    OUT.write_text(json.dumps(saved, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
    for name, doc in saved["targets"].items():
        print(name, {k: v for k, v in doc.items() if k != "rows"})
