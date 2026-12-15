"""EXP19. Local context test over recurring unassigned shapes on V/125."""
import sys
from pathlib import Path
from collections import Counter
import json

import numpy as np
from scipy.stats import rankdata

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from experiments.exp18_machiavelli_1510.run import ROOT, report
from src.lang_models import ALPHA, HistoricalLanguageModel
from src import SEED

OUT = ROOT / 'data/processed/exp19_context.json'


def scorer(name):
    lm = HistoricalLanguageModel.load(name, ROOT / "data/processed/language_models")
    five = dict(zip(lm.fivegram_keys.tolist(), lm.fivegram_logp.tolist()))
    tables = [None, lm.unigram_logp, lm.bigram_logp.ravel(), lm.trigram_logp, lm.quadgram_logp]

    def score(s):
        acc = code = 0
        for i, c in enumerate(s):
            code = (code * 26 + ord(c) - 97) % (26**5)
            acc += float(tables[i+1][code] if i < 4 else five.get(code, tables[4][code % (26**4)]))
        return acc
    return score


def contexts(tokens, key):
    labels, spans = [], []
    for i, t in enumerate(tokens):
        if t in key:
            continue
        left = ''.join(key.get(x, '?') for x in tokens[max(i-4, 0):i])
        right = ''.join(key.get(x, '?') for x in tokens[i+1:i+5])
        labels.append(t)
        spans.append((left.split('?')[-1][-4:], right.split('?')[0][:4]))
    return np.array(labels), spans


def evaluate(n=19999, letters=False):
    if letters:
        from experiments.exp19_machiavelli_1510.run import report as recollated
        data = recollated(second=False)
    else:
        data = report()
    tokens = [s for row in data["targets"]["v125"]["rows"] for s in row["signs"].split()]
    labels, spans = contexts(tokens, data['key'])
    candidates = list(ALPHA) if letters else sorted(set(ALPHA) | set(data['key'].values()))
    tests = [t for t, count in sorted(Counter(labels).items()) if count >= 4]
    scores = []
    for language in ("renaissance_italian", "italian"):
        score = scorer(language)
        fit = np.array([[score(l+c+r) - score(c) - score(l) - score(r)
                         for c in candidates] for l, r in spans])
        # Normalize across candidates per context and across contexts per candidate.
        if letters:
            logp = fit + np.array([score(c) for c in candidates])
            weight = np.exp(logp - logp.max(axis=1, keepdims=True))
            votes = weight / weight.sum(axis=1, keepdims=True)
            scores.append(votes - votes.mean(axis=0))
            continue
        ranks = rankdata(fit, axis=1)
        scores.append((ranks - ranks.mean(axis=0)) / np.maximum(ranks.std(axis=0), 1))
    mean = np.mean(scores, axis=0)
    rng = np.random.default_rng(SEED)
    result = {}
    for label in tests:
        index = np.flatnonzero(labels == label)
        obs = mean[index].sum(axis=0)
        order = np.argsort(-obs)
        count = len(index)
        hits = 0
        for start in range(0, n, 500):
            draw = rng.random((min(500, n-start), len(labels))).argsort(axis=1)[:, :count]
            maximum = mean[draw].sum(axis=1).max(axis=1)
            hits += int((maximum >= obs.max()-1.e-9).sum())
        p = (1 + hits)/(1+n)
        result[str(label)] = dict(n=count, top=[candidates[i] for i in order[:4]],
                                  models=[candidates[s[index].sum(axis=0).argmax()] for s in scores],
                                  p=p, adjusted=min(1., round(p*len(tests), 8)),
                                  sensitivity=min(1., round(p*(80+5), 8)))
    return dict(seed=SEED, draws=n, candidates=candidates, results=result)


if __name__ == "__main__":
    result = {"ranks": evaluate(), "letters": evaluate(99999, True)}
    OUT.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
    for label, item in result["letters"]["results"].items():
        print(label, item)
