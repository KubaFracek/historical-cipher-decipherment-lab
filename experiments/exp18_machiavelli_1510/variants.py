"""Exploratory V/125 shape diagnostics. Never modify the frozen input files."""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from experiments.exp18_machiavelli_1510.run import ROOT, report
from src import SEED
from src.lang_models import HistoricalLanguageModel

OUT = ROOT / "data/processed/exp18_variant_checks.json"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def scores(lm, text):
    # Local substitution of a single character. Omit all windows spanning another hole.
    codes = np.array([ALPHABET.find(c) for c in text])
    table = np.tile(lm.quadgram_logp, 26)
    table[lm.fivegram_keys] = lm.fivegram_logp
    result = np.zeros((len(text), 26))
    counts = np.zeros(len(text), dtype=int)
    windows = np.lib.stride_tricks.sliding_window_view(codes, 5)
    for offset in range(5):
        clean = windows.copy()
        clean[:, offset] = 0
        pos = np.flatnonzero(clean.min(axis=1) >= 0)
        base = clean[pos] @ (26 ** np.arange(4, -1, -1))
        keys = base[:, None] + np.arange(26) * 26 ** (4-offset)
        result[pos+offset] += table[keys]
        counts[pos+offset] += 1
    return result / np.maximum(counts[:, None], 1), counts


def evaluate():
    data = report()
    tokens = [s for row in data["targets"]["v125"]["rows"] for s in row["signs"].split()]
    freq = Counter(s for s in tokens if s.startswith('?'))
    labels = [s for s in sorted(freq) if freq[s] >= 4]
    text, owners = "", []
    for sign in tokens:
        part = data['key'].get(sign, '?')
        text += part
        owners.extend([sign]*len(part))
    owners = np.array(owners)
    output = {}
    for language in ("renaissance_italian", "italian"):
        lm = HistoricalLanguageModel.load(language, ROOT/"data/processed/language_models")
        s, counts = scores(lm, text)
        rng = np.random.default_rng(SEED)
        pool = np.flatnonzero((np.array(list(text)) == '?') & (counts > 0))
        results = {}
        # Sum evidence relative to each context's mean across all 26 letters.
        # Null draws retain the maximum over letters and use the same sample size.
        centered = s - s.mean(axis=1, keepdims=True)
        # Also count first-place votes, which do not weight outlier contexts.
        votes = (s == s.max(axis=1, keepdims=True)).astype(int)
        for label in labels:
            pos = np.flatnonzero((owners == label) & (counts > 0))
            observed = centered[pos].sum(axis=0)
            order = np.argsort(-observed)
            draw = rng.random((9999, len(pool))).argsort(axis=1)[:, :len(pos)]
            maxima = centered[pool[draw]].sum(axis=1).max(axis=1)
            p = (1 + int((maxima >= observed.max()).sum())) / 10000
            wins = votes[pos].sum(axis=0)
            peaks = votes[pool[draw]].sum(axis=1).max(axis=1)
            vote_p = (1 + int((peaks >= wins.max()).sum())) / 10000
            results[label] = dict(vote=ALPHABET[wins.argmax()] if len(pos) else '',
                                  wins=int(wins.max()), vote_p=vote_p,
                                  vote_adjusted=min(1., round(vote_p*len(labels)*4, 6)), total=freq[label], informative=len(pos),
                                  top3="".join(ALPHABET[i] for i in order[:3]) if len(pos) else "",
                                  p=p, adjusted=min(1., round(p*len(labels)*4, 6)))
        output[language] = results
    return output


if __name__ == "__main__":
    res = evaluate()
    OUT.write_text(json.dumps(res, indent=2)+"\n", encoding="utf-8", newline="\n")
    for lang, values in res.items():
        print(lang)
        for sign, row in values.items():
            print(sign, row)
