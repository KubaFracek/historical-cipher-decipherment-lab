"""EXP19. Trace image revisions against the immutable EXP18 transcription."""
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from experiments.exp18_machiavelli_1510 import run as old
from src import SEED

OUT = old.ROOT / "data/processed/exp19_machiavelli_1510.json"
LITERALS = {"=.", "=300", "=xv", "=sua", "=signoria", "=18"}


def records(file):
    for line in (HERE / file).read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            yield line


def revise(rows, changes):
    """Match contiguous whole tokens and reject stale edits."""
    for change in changes:
        doc, line, before, after = change.split("|")
        matches = 0
        for label, sequence in rows[doc].items():
            if line not in ("*", label):
                continue
            start = 0
            src, dst = before.split(), after.split()
            if not src or not dst:
                raise ValueError(change)
            while start < len(sequence):
                if sequence[start:start+len(src)] == src:
                    sequence[start:start+len(src)] = dst
                    matches += 1
                    start += len(dst)
                else:
                    start += 1
        if not matches:
            raise ValueError(change)


def decode(tokens, key, control=False):
    def expand(token):
        if token in LITERALS:
            return "" if control and token == "=." else token[1:]
        if token.startswith("?"):
            return "?" if control else "[" + token + "]"
        return key[token]
    return "".join(map(expand, tokens))


def target(lines, key):
    rows = [dict(line=k, signs=" ".join(v), raw=decode(v, key)) for k, v in lines.items()]
    tokens = sum(lines.values(), [])
    gaps = [t for t in tokens if t.startswith("?")]
    literal = sum(t in LITERALS for t in tokens)
    return dict(rows=rows, signs=len(tokens), literals=literal, uncertain=len(gaps),
                mapped=len(tokens)-len(gaps)-literal, unresolved=sorted(set(gaps)),
                status="PARTIALLY_DECRYPTED", words_read_fraction=None)


def report(second=True):
    prior = old.report()
    inputs = ["anchors.txt", "changes.txt"]
    anchors = [*old.records("anchors.txt"), *records("anchors.txt")]
    if second:
        inputs.extend(["nomenclature.txt", "second.txt"])
        anchors.extend(records("nomenclature.txt"))
    key, evidence = old.compile_key(anchors)
    rows = {name: {r["line"]: r["signs"].split() for r in target["rows"]}
            for name, target in prior["targets"].items()}
    rows["control"] = {loc: signs.replace("/", " ").split()
                       for loc, signs, _ in (r.split("|") for r in old.records("control.txt"))}
    revise(rows, records("changes.txt"))
    if second:
        revise(rows, records("second.txt"))
    blocks = []
    for block in prior["control"]["blocks"]:
        loc, ref = block["loc"], block["reference"]
        tokens = rows["control"][loc]
        pred = decode(tokens, key, control=True)
        blocks.append(dict(loc=loc, signs=" ".join(tokens), decoded=pred, reference=ref,
                           n=len(ref), errors=old.distance(pred, ref), uncertain=pred.count("?")))
    n = sum(b["n"] for b in blocks)
    errors = sum(b["errors"] for b in blocks)
    control = dict(design="retrospective recollation after seeing the reference", blocks=blocks,
                   n=n, errors=errors, cer=errors/n, accuracy=1-errors/n)
    hashes = {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest()
              for name in inputs}
    return dict(experiment="EXP19", seed=SEED, key=dict(sorted(key.items())), evidence=evidence,
                base=prior["freeze"], inputs=hashes, control=control,
                targets={doc: target(rows[doc], key) for doc in prior["targets"]})


if __name__ == "__main__":
    result = report()
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    print(len(result['key']), "signs", result["control"]["errors"], "control errors")
    for block in result["control"]["blocks"]:
        print(block['errors'], block['decoded'])
    for name, doc in result['targets'].items():
        print(name, doc['mapped'], doc['literals'], doc['uncertain'])
        for row in doc["rows"]:
            print(row['line'], row['raw'])
