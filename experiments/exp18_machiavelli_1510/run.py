"""EXP18. Replay a local manuscript collation. No inference from target text."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import MappingProxyType

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'data/processed/exp18_machiavelli_1510.json'


def records(name):
    for line in (HERE / name).read_text(encoding="utf-8-sig").splitlines():
        if line and not line.startswith("#"):
            yield line


def compile_key(anchors):
    key, evidence = {}, {}
    for line in anchors:
        ref, signs, values = line.split("|")
        if ref.split(":")[0] not in {"130", "136"}:
            raise ValueError(ref)
        for token, value in zip(signs.split(), values.split(), strict=True):
            if token.startswith("?") or key.setdefault(token, value) != value:
                raise ValueError(f"{ref}: inconsistent sign {token}")
            evidence.setdefault(token, []).append(ref)
    return MappingProxyType(key), evidence


def decode(sequence, key):
    parts = []
    for token in sequence.split():
        if token.startswith("?"):
            parts.append(f"[{token}]")
        else:
            parts.append(key[token])
    return "".join(parts)


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, row = row, [i]
        for j, cb in enumerate(b, 1):
            row.append(min(prev[j] + 1, row[-1] + 1, prev[j - 1] + (ca != cb)))
    return row[-1]


def measure(key):
    blocks = []
    for line in records("control.txt"):
        loc, signs, gold = line.split("|")
        tokens = signs.replace("/", " ").split()
        pred = "".join("?" if t.startswith("?") else key[t] for t in tokens)
        ref = gold.replace(" ", "")
        blocks.append(dict(loc=loc, decoded=pred, reference=ref, n=len(ref),
                           errors=distance(pred, ref), uncertain=pred.count("?")))
    n = sum(b['n'] for b in blocks)
    errors = sum(b['errors'] for b in blocks)
    return dict(design="retrospective, locally frozen, no registry timestamp",
                blocks=blocks, n=n, errors=errors, cer=errors/n, accuracy=1-errors/n)


def transcribe(lines, key):
    rows = []
    for line in lines:
        label, signs = line.split(maxsplit=1)
        if any(row['line'] == label for row in rows):
            raise ValueError(label)
        rows.append(dict(line=label, signs=signs, raw=decode(signs, key)))
    tokens = " ".join(row['signs'] for row in rows).split()
    return dict(rows=rows, signs=len(tokens), uncertain=sum(t.startswith('?') for t in tokens),
                unresolved=sorted({t for t in tokens if t.startswith('?')}),
                status="PARTIALLY_DECRYPTED", words_read_fraction=None)


def digest(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def report():
    for line in records("FREEZE.sha256"):
        checksum, name = line.split()
        if digest(name) != checksum:
            raise ValueError(f"Local freeze mismatch: {name}")
    key, evidence = compile_key(records("anchors.txt"))
    return dict(experiment="EXP18", seed=20261215, key=dict(sorted(key.items())),
                evidence=evidence, freeze=digest("FREEZE.sha256"), control=measure(key),
                targets={doc: transcribe(records(doc+".txt"), key) for doc in ("v134", "v125")})


if __name__ == "__main__":
    result = report()
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    print(len(result['key']), "signs", result["control"])
    for name, target in result['targets'].items():
        print(name, target['signs'], target['uncertain'])
        for row in target["rows"]:
            print(row['line'], row['raw'])
