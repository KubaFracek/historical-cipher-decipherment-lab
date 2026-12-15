"""Deterministic statistical utilities: BH-FDR, permutation tests, and information theory."""

from __future__ import annotations

import math
from collections import Counter
from typing import Dict, Iterable, List, Sequence, Tuple

import numpy as np


def benjamini_hochberg(p_values: Sequence[float]) -> List[float]:
    """Compute Benjamini-Hochberg FDR-adjusted q-values preserving input order."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda x: x[1])
    q_sorted = [0.0] * m
    running_min = 1.0
    for rank_idx in range(m - 1, -1, -1):
        orig_idx, p = indexed[rank_idx]
        rank = rank_idx + 1
        val = min(1.0, (p * m) / rank)
        running_min = min(running_min, val)
        q_sorted[rank_idx] = running_min
    q_out = [0.0] * m
    for rank_idx, (orig_idx, _) in enumerate(indexed):
        q_out[orig_idx] = q_sorted[rank_idx]
    return q_out


def empirical_p_and_z(observed: float, null_samples: np.ndarray) -> Tuple[float, float, float, float]:
    """Return (z_score, one_sided_p_value, null_mean, null_std) for higher-is-better statistic."""
    arr = np.asarray(null_samples, dtype=np.float64)
    if arr.size == 0:
        raise ValueError("null_samples must be non-empty")
    mean = float(np.mean(arr))
    std = float(np.std(arr, ddof=1)) if arr.size > 1 else 0.0
    if std < 1e-12:
        z = 0.0 if abs(observed - mean) < 1e-12 else (99.0 if observed > mean else -99.0)
    else:
        z = float((observed - mean) / std)
    ge_count = int(np.sum(arr >= observed))
    p_emp = float((ge_count + 1) / (arr.size + 1))
    # Combine conservative empirical tail with parametric normal tail only when reported separately;
    # here return standard Phipson-Smyth empirical p-value (minimum 1/(B+1)).
    return z, p_emp, mean, std


def normal_one_sided_p(z: float) -> float:
    """One-sided upper-tail normal p-value via complementary error function."""
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def index_of_coincidence(tokens: Sequence[str]) -> float:
    """Friedman Index of Coincidence: sum n_i(n_i-1) / (N(N-1))."""
    n = len(tokens)
    if n < 2:
        return 0.0
    counts = Counter(tokens)
    num = sum(c * (c - 1) for c in counts.values())
    return num / (n * (n - 1))


def periodic_ioc(tokens: Sequence[str], max_period: int = 20) -> Dict[int, float]:
    """Average Index of Coincidence across cosets for periods k = 1..max_period."""
    n = len(tokens)
    out: Dict[int, float] = {}
    for k in range(1, max_period + 1):
        if n < 2 * k:
            out[k] = 0.0
            continue
        coset_iocs = []
        for offset in range(k):
            coset = tokens[offset::k]
            if len(coset) >= 2:
                coset_iocs.append(index_of_coincidence(coset))
        out[k] = float(np.mean(coset_iocs)) if coset_iocs else 0.0
    return out


def unigram_entropy(tokens: Sequence[str]) -> float:
    """Shannon entropy H1 in bits per symbol."""
    n = len(tokens)
    if n == 0:
        return 0.0
    counts = Counter(tokens)
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c > 0)


def bigram_entropy(tokens: Sequence[str]) -> float:
    """Joint bigram Shannon entropy H2 in bits."""
    n = len(tokens)
    if n < 2:
        return 0.0
    pairs = list(zip(tokens[:-1], tokens[1:]))
    total = len(pairs)
    counts = Counter(pairs)
    return -sum((c / total) * math.log2(c / total) for c in counts.values() if c > 0)


def conditional_entropy(tokens: Sequence[str]) -> float:
    """Conditional entropy H(X_t | X_{t-1}) = H2 - H1 (bits per symbol)."""
    if len(tokens) < 2:
        return 0.0
    h1 = unigram_entropy(tokens)
    h2 = bigram_entropy(tokens)
    return max(0.0, h2 - h1)


def repeated_ngram_stats(tokens: Sequence[str], ns: Iterable[int] = (2, 3, 4)) -> Dict[str, float]:
    """Compute fraction of repeated n-grams for each n in ns."""
    stats: Dict[str, float] = {}
    length = len(tokens)
    for n in ns:
        if length < n:
            stats[f"repeat_rate_{n}gram"] = 0.0
            stats[f"unique_{n}grams"] = 0
            continue
        grams = [tuple(tokens[i : i + n]) for i in range(length - n + 1)]
        counts = Counter(grams)
        repeated = sum(c for c in counts.values() if c > 1)
        stats[f"repeat_rate_{n}gram"] = repeated / len(grams)
        stats[f"unique_{n}grams"] = len(counts)
    return stats
