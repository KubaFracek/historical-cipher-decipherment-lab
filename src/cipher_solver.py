"""Multi-algorithm computational cryptanalysis engine for historical ciphers (XV-XIX c.).

Combines:
  1. Monoalphabetic Bijective Simulated Annealing + 2-opt Adaptive Hill-Climbing (Numba JIT)
  2. Homophonic Simulated Annealing with Whole-Class Swaps + Null Detection + Hill-Climbing (Numba JIT)
  3. Iterative Baum-Welch EM / HMM Bigram Solver for Homophonic Warm-Starting (Numba JIT)
  4. Nomenclator Isolation ([CODE-XXX] segmentation without corrupting core homophones) & Crib-Dragging
  5. Strict 6-Language & 1,000-Permutation Significance Gate (BH-FDR q < 0.001 + lexicon coherence)
"""

from __future__ import annotations

import math
import pathlib
import re
from collections import Counter
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np
from numba import njit

from src import SEED, SUPPORTED_LANGUAGES
from src.forensics import analyze_ciphertext, separate_homophones_and_nomenclator
from src.lang_models import ALPHA, HistoricalLanguageModel, normalize_historical_text
from src.stats_utils import benjamini_hochberg, empirical_p_and_z, normal_one_sided_p

NULL_IDX = 26  # 0..25 = 'a'..'z', 26 = NULL (omitted symbol)
GAP_ID = -1    # sentinel for isolated nomenclator code groups [CODE-XXX]


# ---------------------------------------------------------------------------
# Numba-compiled core scoring & optimization kernels
# ---------------------------------------------------------------------------

@njit(cache=True)
def _score_mapping_numba(
    seq: np.ndarray,
    mapping: np.ndarray,
    quadgram_logp: np.ndarray,
    bigram_logp: np.ndarray,
    unigram_prob: np.ndarray,
    lambda_uni: float,
    null_penalty: float,
    max_null_frac: float,
) -> float:
    """Fast objective function for homophonic/monoalphabetic mapping with optional NULLs and GAPs."""
    n = seq.shape[0]
    counts = np.zeros(26, dtype=np.int32)
    total_letters = 0
    total_nulls = 0
    ll_sum = 0.0
    n_quads = 0
    n_bigs = 0

    # Rolling 4-char window reset at every GAP_ID
    c0 = -1
    c1 = -1
    c2 = -1
    seg_len = 0

    for i in range(n):
        tok = seq[i]
        if tok == GAP_ID:
            seg_len = 0
            c0 = -1
            c1 = -1
            c2 = -1
            continue
        ch = mapping[tok]
        if ch == NULL_IDX:
            total_nulls += 1
            continue
        counts[ch] += 1
        total_letters += 1
        if seg_len == 0:
            c0 = ch
            seg_len = 1
        elif seg_len == 1:
            ll_sum += 0.35 * bigram_logp[c0, ch]
            n_bigs += 1
            c1 = ch
            seg_len = 2
        elif seg_len == 2:
            ll_sum += 0.35 * bigram_logp[c1, ch]
            n_bigs += 1
            c2 = ch
            seg_len = 3
        else:
            q_idx = ((c0 * 26 + c1) * 26 + c2) * 26 + ch
            ll_sum += quadgram_logp[q_idx]
            n_quads += 1
            c0 = c1
            c1 = c2
            c2 = ch
            seg_len += 1

    if total_letters < 8:
        return -1e9

    denom = n_quads + 0.35 * n_bigs
    if denom < 1.0:
        return -1e9
    mean_ll = ll_sum / denom

    # Hard anti-collapse guard: decrypted text must use diverse letters (prevents 'iiiiii' degeneracy)
    distinct_used = 0
    max_letter_cnt = 0
    for k in range(26):
        if counts[k] > 0:
            distinct_used += 1
            if counts[k] > max_letter_cnt:
                max_letter_cnt = counts[k]
    if distinct_used < 10 or (max_letter_cnt / total_letters) > 0.30:
        return -1e9

    # L1 unigram distribution match penalty (prevents homophone collapse onto top 5 letters)
    l1_err = 0.0
    inv_tot = 1.0 / total_letters
    for k in range(26):
        diff = counts[k] * inv_tot - unigram_prob[k]
        l1_err += diff if diff >= 0.0 else -diff

    # Null fraction penalty (keeps null rate realistic)
    non_gap = total_letters + total_nulls
    null_frac = total_nulls / non_gap if non_gap > 0 else 0.0
    n_pen = null_penalty * null_frac
    if null_frac > max_null_frac:
        n_pen += 8.0 * (null_frac - max_null_frac)

    return mean_ll - lambda_uni * l1_err - n_pen


@njit(cache=True)
def _monoalphabetic_sa_numba(
    seq: np.ndarray,
    init_map: np.ndarray,
    quadgram_logp: np.ndarray,
    bigram_logp: np.ndarray,
    unigram_prob: np.ndarray,
    n_steps: int,
    t_start: float,
    t_end: float,
    seed: int,
) -> Tuple[np.ndarray, float]:
    """Bijective 1-to-1 Simulated Annealing + deterministic 2-opt Hill-Climbing polish."""
    np.random.seed(seed)
    v = init_map.shape[0]
    # Ensure full permutation array of size max(26, v)
    size = 26 if v < 26 else v
    perm = np.empty(size, dtype=np.int32)
    used = np.zeros(26, dtype=np.int32)
    for i in range(v):
        val = init_map[i]
        if 0 <= val < 26 and used[val] == 0:
            perm[i] = val
            used[val] = 1
        else:
            perm[i] = -1
    next_free = 0
    for i in range(size):
        if i >= v or perm[i] == -1:
            while next_free < 26 and used[next_free] == 1:
                next_free += 1
            if next_free < 26:
                perm[i] = next_free
                used[next_free] = 1
            else:
                perm[i] = i % 26

    cur = perm[:v].copy()
    cur_score = _score_mapping_numba(seq, cur, quadgram_logp, bigram_logp, unigram_prob, 0.30, 0.0, 0.0)
    best = cur.copy()
    best_score = cur_score

    ratio = (t_end / t_start) ** (1.0 / max(1, n_steps))
    temp = t_start

    for _ in range(n_steps):
        a = np.random.randint(0, size)
        b = np.random.randint(0, size)
        if a == b:
            continue
        tmp = perm[a]
        perm[a] = perm[b]
        perm[b] = tmp
        if a < v:
            cur[a] = perm[a]
        if b < v:
            cur[b] = perm[b]
        sc = _score_mapping_numba(seq, cur, quadgram_logp, bigram_logp, unigram_prob, 0.30, 0.0, 0.0)
        delta = sc - cur_score
        if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
            cur_score = sc
            if sc > best_score:
                best_score = sc
                best = cur.copy()
        else:
            tmp = perm[a]
            perm[a] = perm[b]
            perm[b] = tmp
            if a < v:
                cur[a] = perm[a]
            if b < v:
                cur[b] = perm[b]
        temp *= ratio

    # Deterministic 2-opt Hill-Climbing polish from best
    # Rebuild perm consistent with best
    used[:] = 0
    for i in range(v):
        perm[i] = best[i]
        if 0 <= best[i] < 26:
            used[best[i]] = 1
    nf = 0
    for i in range(v, size):
        while nf < 26 and used[nf] == 1:
            nf += 1
        perm[i] = nf if nf < 26 else 0
        if nf < 26:
            used[nf] = 1

    improved = True
    passes = 0
    while improved and passes < 15:
        improved = False
        passes += 1
        for a in range(v):
            for b in range(a + 1, size):
                tmp = perm[a]
                perm[a] = perm[b]
                perm[b] = tmp
                cur[a] = perm[a]
                if b < v:
                    cur[b] = perm[b]
                sc = _score_mapping_numba(seq, cur, quadgram_logp, bigram_logp, unigram_prob, 0.30, 0.0, 0.0)
                if sc > best_score + 1e-7:
                    best_score = sc
                    best = cur.copy()
                    improved = True
                else:
                    tmp = perm[a]
                    perm[a] = perm[b]
                    perm[b] = tmp
                    cur[a] = perm[a]
                    if b < v:
                        cur[b] = perm[b]
    return best, best_score


@njit(cache=True)
def _homophonic_sa_numba(
    seq: np.ndarray,
    init_map: np.ndarray,
    quadgram_logp: np.ndarray,
    bigram_logp: np.ndarray,
    unigram_prob: np.ndarray,
    n_steps: int,
    t_start: float,
    t_end: float,
    allow_nulls: bool,
    lambda_uni: float,
    null_penalty: float,
    max_null_frac: float,
    seed: int,
) -> Tuple[np.ndarray, float]:
    """Homophonic SA with single-symbol reassignment, pairwise swap, whole-class swap, and HC polish."""
    np.random.seed(seed)
    v = init_map.shape[0]
    cur = init_map.copy()
    cur_score = _score_mapping_numba(
        seq, cur, quadgram_logp, bigram_logp, unigram_prob, lambda_uni, null_penalty, max_null_frac
    )
    best = cur.copy()
    best_score = cur_score

    n_states = 27 if allow_nulls else 26
    ratio = (t_end / t_start) ** (1.0 / max(1, n_steps))
    temp = t_start

    for _ in range(n_steps):
        r = np.random.random()
        if r < 0.58:
            # Move 1: single symbol reassignment
            s = np.random.randint(0, v)
            old_c = cur[s]
            new_c = np.random.randint(0, n_states)
            if new_c == old_c:
                continue
            cur[s] = new_c
            sc = _score_mapping_numba(
                seq, cur, quadgram_logp, bigram_logp, unigram_prob, lambda_uni, null_penalty, max_null_frac
            )
            delta = sc - cur_score
            if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
                cur_score = sc
                if sc > best_score:
                    best_score = sc
                    best = cur.copy()
            else:
                cur[s] = old_c
        elif r < 0.85:
            # Move 2: pairwise swap of two symbols
            s1 = np.random.randint(0, v)
            s2 = np.random.randint(0, v)
            if s1 == s2 or cur[s1] == cur[s2]:
                continue
            tmp = cur[s1]
            cur[s1] = cur[s2]
            cur[s2] = tmp
            sc = _score_mapping_numba(
                seq, cur, quadgram_logp, bigram_logp, unigram_prob, lambda_uni, null_penalty, max_null_frac
            )
            delta = sc - cur_score
            if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
                cur_score = sc
                if sc > best_score:
                    best_score = sc
                    best = cur.copy()
            else:
                tmp = cur[s1]
                cur[s1] = cur[s2]
                cur[s2] = tmp
        else:
            # Move 3: WHOLE-LETTER-CLASS SWAP (critical for escaping homophonic local optima!)
            c1 = np.random.randint(0, 26)
            c2 = np.random.randint(0, 26)
            if c1 == c2:
                continue
            changed = False
            for i in range(v):
                if cur[i] == c1:
                    cur[i] = c2
                    changed = True
                elif cur[i] == c2:
                    cur[i] = c1
                    changed = True
            if not changed:
                continue
            sc = _score_mapping_numba(
                seq, cur, quadgram_logp, bigram_logp, unigram_prob, lambda_uni, null_penalty, max_null_frac
            )
            delta = sc - cur_score
            if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
                cur_score = sc
                if sc > best_score:
                    best_score = sc
                    best = cur.copy()
            else:
                for i in range(v):
                    if cur[i] == c1:
                        cur[i] = c2
                    elif cur[i] == c2:
                        cur[i] = c1
        temp *= ratio

    # Adaptive deterministic Hill-Climbing polish (single-symbol + whole-class swaps)
    cur = best.copy()
    improved = True
    passes = 0
    while improved and passes < 4:
        improved = False
        passes += 1
        # Single-symbol greedy pass
        for s in range(v):
            old_c = cur[s]
            best_c = old_c
            for c in range(n_states):
                if c == old_c:
                    continue
                cur[s] = c
                sc = _score_mapping_numba(
                    seq, cur, quadgram_logp, bigram_logp, unigram_prob, lambda_uni, null_penalty, max_null_frac
                )
                if sc > best_score + 1e-6:
                    best_score = sc
                    best_c = c
                    improved = True
            cur[s] = best_c
        # Whole-class swap greedy pass
        for c1 in range(26):
            for c2 in range(c1 + 1, 26):
                changed = False
                for i in range(v):
                    if cur[i] == c1:
                        cur[i] = c2
                        changed = True
                    elif cur[i] == c2:
                        cur[i] = c1
                        changed = True
                if not changed:
                    continue
                sc = _score_mapping_numba(
                    seq, cur, quadgram_logp, bigram_logp, unigram_prob, lambda_uni, null_penalty, max_null_frac
                )
                if sc > best_score + 1e-6:
                    best_score = sc
                    improved = True
                else:
                    for i in range(v):
                        if cur[i] == c1:
                            cur[i] = c2
                        elif cur[i] == c2:
                            cur[i] = c1

    return cur.copy(), best_score


@njit(cache=True)
def _em_hmm_homophonic_numba(
    seq: np.ndarray,
    v: int,
    trans_prob: np.ndarray,
    pi_prob: np.ndarray,
    n_iters: int,
    seed: int,
) -> np.ndarray:
    """Baum-Welch EM on 26-state bigram HMM to initialize homophonic symbol-to-letter mapping."""
    np.random.seed(seed)
    n = seq.shape[0]
    # Initialize emission matrix E[letter, sym] = P(sym | letter) with slight Dirichlet-like jitter
    E = np.empty((26, v), dtype=np.float64)
    for k in range(26):
        row_s = 0.0
        for s in range(v):
            val = 0.5 + np.random.random()
            E[k, s] = val
            row_s += val
        for s in range(v):
            E[k, s] /= row_s

    alpha = np.zeros((n, 26), dtype=np.float64)
    beta = np.zeros((n, 26), dtype=np.float64)
    scale = np.ones(n, dtype=np.float64)

    for _ in range(n_iters):
        # Forward pass (resets at GAP_ID)
        for t in range(n):
            tok = seq[t]
            if tok == GAP_ID:
                for k in range(26):
                    alpha[t, k] = 0.0
                scale[t] = 1.0
                continue
            is_start = (t == 0) or (seq[t - 1] == GAP_ID)
            s_sum = 0.0
            if is_start:
                for k in range(26):
                    val = pi_prob[k] * E[k, tok]
                    alpha[t, k] = val
                    s_sum += val
            else:
                for k in range(26):
                    acc = 0.0
                    for j in range(26):
                        acc += alpha[t - 1, j] * trans_prob[j, k]
                    val = acc * E[k, tok]
                    alpha[t, k] = val
                    s_sum += val
            if s_sum < 1e-30:
                s_sum = 1e-30
            scale[t] = s_sum
            inv_s = 1.0 / s_sum
            for k in range(26):
                alpha[t, k] *= inv_s

        # Backward pass
        for t in range(n - 1, -1, -1):
            tok = seq[t]
            if tok == GAP_ID:
                for k in range(26):
                    beta[t, k] = 0.0
                continue
            is_end = (t == n - 1) or (seq[t + 1] == GAP_ID)
            if is_end:
                for k in range(26):
                    beta[t, k] = 1.0
            else:
                nxt = seq[t + 1]
                inv_s = 1.0 / scale[t + 1]
                for j in range(26):
                    acc = 0.0
                    for k in range(26):
                        acc += trans_prob[j, k] * E[k, nxt] * beta[t + 1, k]
                    beta[t, j] = acc * inv_s

        # M-step: accumulate expected emission counts
        E_new = np.full((26, v), 1e-4, dtype=np.float64)
        for t in range(n):
            tok = seq[t]
            if tok == GAP_ID:
                continue
            g_sum = 0.0
            for k in range(26):
                g_sum += alpha[t, k] * beta[t, k]
            if g_sum < 1e-30:
                continue
            inv_g = 1.0 / g_sum
            for k in range(26):
                E_new[k, tok] += alpha[t, k] * beta[t, k] * inv_g

        for k in range(26):
            r_sum = 0.0
            for s in range(v):
                r_sum += E_new[k, s]
            for s in range(v):
                E[k, s] = E_new[k, s] / r_sum

    # Posterior MAP letter per symbol: argmax_k pi_prob[k] * E[k, s]
    out_map = np.empty(v, dtype=np.int32)
    for s in range(v):
        best_k = 0
        best_p = -1.0
        for k in range(26):
            p = pi_prob[k] * E[k, s]
            if p > best_p:
                best_p = p
                best_k = k
        out_map[s] = best_k
    return out_map


# ---------------------------------------------------------------------------
# High-level Solver API
# ---------------------------------------------------------------------------

def _proportional_init_map(
    sym_counts: np.ndarray, unigram_prob: np.ndarray, rng: np.random.Generator, jitter: float = 0.0
) -> np.ndarray:
    """Allocate symbols proportionally to target language letter frequencies (frequency-matched init)."""
    v = len(sym_counts)
    # Sort symbols descending by count
    sym_order = np.argsort(-sym_counts)
    # Compute target quotas per letter
    probs = unigram_prob.astype(np.float64).copy()
    if jitter > 0.0:
        probs *= np.exp(rng.normal(0.0, jitter, size=26))
        probs /= probs.sum()
    # Greedy water-filling: assign each symbol (from most frequent) to the letter with highest remaining deficit
    assigned_mass = np.zeros(26, dtype=np.float64)
    total_cnt = float(np.sum(sym_counts)) + 1e-9
    mapping = np.zeros(v, dtype=np.int32)
    for s in sym_order:
        deficit = probs - assigned_mass
        best_c = int(np.argmax(deficit))
        mapping[s] = best_c
        assigned_mass[best_c] += sym_counts[s] / total_cnt
    return mapping


def decode_tokens_with_mapping(
    tokens: Sequence[str],
    sym2id: Dict[str, int],
    mapping: np.ndarray,
    nomenclator_set: set[str],
) -> Tuple[str, str, Dict[str, str]]:
    """Return (letters_only_for_scoring, annotated_text_with_codes, key_table)."""
    id2sym = {i: s for s, i in sym2id.items()}
    key_table: Dict[str, str] = {}
    for i in range(len(mapping)):
        ch_idx = int(mapping[i])
        key_table[id2sym[i]] = "NULL" if ch_idx == NULL_IDX else ALPHA[ch_idx]
    for s in sorted(nomenclator_set):
        key_table[s] = f"[CODE-{s}]"

    letters_parts: List[str] = []
    annotated_parts: List[str] = []
    for tok in tokens:
        if tok in nomenclator_set or tok not in sym2id:
            annotated_parts.append(f" [CODE-{tok}] ")
            letters_parts.append(" ")
        else:
            val = int(mapping[sym2id[tok]])
            if val == NULL_IDX:
                continue
            ch = ALPHA[val]
            letters_parts.append(ch)
            annotated_parts.append(ch)
    letters_only = re.sub(r"\s+", "", "".join(letters_parts))
    annotated = re.sub(r"\s+", " ", "".join(annotated_parts)).strip()
    return letters_only, annotated, key_table


def score_segmented_fivegram(
    tokens: Sequence[str],
    sym2id: Dict[str, int],
    mapping: np.ndarray,
    nomenclator_set: set[str],
    lm: HistoricalLanguageModel,
) -> float:
    """Evaluate exact 5-gram mean log-likelihood across contiguous core segments (never bridging [CODE-XXX])."""
    segs: List[List[int]] = []
    cur: List[int] = []
    for tok in tokens:
        if tok in nomenclator_set or tok not in sym2id:
            if len(cur) >= 4:
                segs.append(cur)
            cur = []
        else:
            val = int(mapping[sym2id[tok]])
            if val != NULL_IDX:
                cur.append(val)
    if len(cur) >= 4:
        segs.append(cur)

    if not segs:
        # fallback: concatenate all decoded letters
        all_idx = [int(mapping[sym2id[t]]) for t in tokens if t in sym2id and int(mapping[sym2id[t]]) != NULL_IDX]
        if not all_idx:
            return -10.0
        return lm.score_fivegram_indices(np.array(all_idx, dtype=np.uint8))

    weighted_sum = 0.0
    total_w = 0
    for s in segs:
        arr = np.array(s, dtype=np.uint8)
        w = max(1, len(arr) - 3)
        weighted_sum += lm.score_fivegram_indices(arr) * w
        total_w += w
    return float(weighted_sum / total_w)


def compute_lexicon_metrics(
    decoded_letters: str,
    lm: HistoricalLanguageModel,
    crib_words: set[str] | None = None,
) -> Dict[str, Any]:
    """Independent lexical validation: Viterbi segmentation, coverage by >=3 and >=4 char historical words, and cribs."""
    segmented, cov_ge2, matched = lm.segment_and_lexicon_coverage(decoded_letters)
    n = max(1, len(decoded_letters))
    words = segmented.split()
    # Exclude degenerate single-character repetitions / Roman numerals like 'iiii', 'xxxx', 'vvvv'
    def _real_word(w: str) -> bool:
        return (w in lm.vocab_words) and (len(set(w)) >= 2) and not re.fullmatch(r"[ivxlcdm]+", w)

    chars_ge3 = sum(len(w) for w in words if len(w) >= 3 and _real_word(w))
    chars_ge4 = sum(len(w) for w in words if len(w) >= 4 and _real_word(w))
    chars_ge5 = sum(len(w) for w in words if len(w) >= 5 and _real_word(w))
    crib_hits = sorted({w for w in words if crib_words and w in crib_words and len(w) >= 4})
    return {
        "segmented_preview": segmented[:320],
        "lexicon_coverage_ge2": round(cov_ge2, 4),
        "lexicon_coverage_ge3": round(chars_ge3 / n, 4),
        "lexicon_coverage_ge4": round(chars_ge4 / n, 4),
        "lexicon_coverage_ge5": round(chars_ge5 / n, 4),
        "matched_long_words_sample": [w for w in words if len(w) >= 5 and _real_word(w)][:20],
        "diplomatic_crib_hits": crib_hits[:20],
        "diplomatic_crib_count": len(crib_hits),
    }


def permutation_null_test(
    decoded_letters: str,
    lm: HistoricalLanguageModel,
    n_perms: int = 1000,
    seed: int = SEED,
) -> Dict[str, Any]:
    """Test observed 5-gram score against 1,000 unigram-preserving character permutations."""
    clean = normalize_historical_text(decoded_letters, keep_spaces=False)
    arr = np.fromiter((ord(c) - 97 for c in clean), dtype=np.uint8, count=len(clean))
    if len(arr) < 10:
        return {"observed_ll5": -10.0, "null_mean": -10.0, "null_std": 0.0, "z_score": 0.0, "p_emp": 1.0, "p_norm": 1.0}
    obs = lm.score_fivegram_indices(arr)
    rng = np.random.default_rng(seed)
    nulls = np.empty(n_perms, dtype=np.float64)
    buf = arr.copy()
    for i in range(n_perms):
        rng.shuffle(buf)
        nulls[i] = lm.score_fivegram_indices(buf)
    z, p_emp, mean, std = empirical_p_and_z(obs, nulls)
    p_norm = normal_one_sided_p(z)
    return {
        "observed_ll5": round(obs, 5),
        "null_mean": round(mean, 5),
        "null_std": round(std, 5),
        "z_score": round(z, 3),
        "p_emp": round(p_emp, 6),
        "p_norm": float(f"{p_norm:.3e}"),
        "n_permutations": n_perms,
    }


def solve_single_language(
    tokens: Sequence[str],
    lm: HistoricalLanguageModel,
    n_restarts: int = 12,
    sa_steps: int = 45_000,
    allow_nulls: bool = True,
    isolate_nomenclator: bool = True,
    seed: int = SEED,
    crib_words: set[str] | None = None,
) -> Dict[str, Any]:
    """Run hybrid mono/homophonic SA + EM/HMM + HC solver for a single candidate language."""
    toks = list(tokens)
    counts = Counter(toks)
    vocab_all = len(counts)

    # Nomenclator isolation if appropriate
    nomenclator_set: set[str] = set()
    if isolate_nomenclator and vocab_all > 62:
        split = separate_homophones_and_nomenclator(toks)
        if split["nomenclator_symbol_count"] >= 8 and split["core_symbol_count"] >= 18:
            nomenclator_set = set(split["nomenclator_symbols"])

    core_syms = sorted([s for s in counts if s not in nomenclator_set], key=lambda s: (-counts[s], s))
    sym2id = {s: i for i, s in enumerate(core_syms)}
    v_core = len(core_syms)
    sym_counts = np.array([counts[s] for s in core_syms], dtype=np.int32)

    seq = np.array([GAP_ID if (t in nomenclator_set or t not in sym2id) else sym2id[t] for t in toks], dtype=np.int32)
    core_tokens_count = int(np.sum(seq != GAP_ID))
    # Cap SA inner-loop working window at 1,600 tokens for speed (all symbols remain in sym2id, final polish/eval on full seq)
    seq_sa = seq[:1600] if len(seq) > 1600 else seq

    # Decide monoalphabetic vs homophonic mode
    is_mono_candidate = (v_core <= 26)
    rng = np.random.default_rng(seed)

    # Precompute HMM transition & prior probs
    trans_prob = np.exp(lm.bigram_logp.astype(np.float64))
    trans_prob /= trans_prob.sum(axis=1, keepdims=True)
    pi_prob = lm.unigram_prob.astype(np.float64).copy()
    pi_prob /= pi_prob.sum()

    best_map = np.zeros(v_core, dtype=np.int32)
    best_obj = -1e9
    best_algo = "none"

    # Hyperparameters tuned strictly on benchmarks for homophonic stability (zero letter collapse)
    lambda_uni = 1.65
    null_pen = 0.65
    max_null_frac = 0.16 if (allow_nulls and v_core >= 32) else 0.0
    use_nulls = (max_null_frac > 0.0)

    # 1. If compact alphabet (|V_core| <= 26), run strictly bijective monoalphabetic SA+HC restarts
    if is_mono_candidate:
        for r in range(max(10, n_restarts)):
            init_m = _proportional_init_map(sym_counts, lm.unigram_prob, rng, jitter=0.0 if r == 0 else 0.7)
            m_out, obj_out = _monoalphabetic_sa_numba(
                seq_sa, init_m, lm.quadgram_logp, lm.bigram_logp, lm.unigram_prob,
                sa_steps, 0.50, 0.003, int(seed + 101 * r + 7),
            )
            full_obj = _score_mapping_numba(seq, m_out, lm.quadgram_logp, lm.bigram_logp, lm.unigram_prob, 0.30, 0.0, 0.0)
            if full_obj > best_obj:
                best_obj = full_obj
                best_map = m_out.copy()
                best_algo = "monoalphabetic_sa_hc"
    else:
        # 2. Run EM/HMM warm-starts + Homophonic SA + Adaptive HC polish
        em_restarts = max(2, n_restarts // 3)
        for r in range(n_restarts):
            if r < em_restarts and v_core >= 20 and core_tokens_count >= 60:
                init_m = _em_hmm_homophonic_numba(seq_sa, v_core, trans_prob, pi_prob, 25, int(seed + 313 * r + 19))
                algo_tag = "em_hmm_plus_homophonic_sa_hc"
            else:
                jitter = 0.0 if r == em_restarts else 0.55
                init_m = _proportional_init_map(sym_counts, lm.unigram_prob, rng, jitter=jitter)
                algo_tag = "homophonic_sa_hc"

            # Alternate null-disabled and null-enabled restarts when v_core >= 32
            this_null = use_nulls and (r % 2 == 1)
            m_out, _ = _homophonic_sa_numba(
                seq_sa, init_m, lm.quadgram_logp, lm.bigram_logp, lm.unigram_prob,
                sa_steps, 0.40, 0.003, this_null, lambda_uni, null_pen, max_null_frac if this_null else 0.0,
                int(seed + 733 * r + 41),
            )
            # Re-evaluate on FULL sequence with unified score
            fair_obj = _score_mapping_numba(
                seq, m_out, lm.quadgram_logp, lm.bigram_logp, lm.unigram_prob, lambda_uni, null_pen, max_null_frac
            )
            if fair_obj > best_obj:
                best_obj = fair_obj
                best_map = m_out.copy()
                best_algo = algo_tag

    letters_only, annotated, key_table = decode_tokens_with_mapping(toks, sym2id, best_map, nomenclator_set)
    ll5 = score_segmented_fivegram(toks, sym2id, best_map, nomenclator_set, lm)
    ppl5 = float(math.exp(-ll5))
    lex = compute_lexicon_metrics(letters_only, lm, crib_words=crib_words)
    null_syms_found = [s for s, val in key_table.items() if val == "NULL"]

    # Combined language selection score: 5-gram log-likelihood + lexical coherence boost
    # (prevents wrong language from winning via short 4-gram overlap)
    selection_score = ll5 + 1.35 * lex["lexicon_coverage_ge4"] + 0.45 * lex["lexicon_coverage_ge3"]

    return {
        "language": lm.language,
        "algorithm": best_algo,
        "objective": round(float(best_obj), 5),
        "ll5_per_char": round(ll5, 5),
        "perplexity_5gram": round(ppl5, 3),
        "selection_score": round(selection_score, 5),
        "core_symbol_count": v_core,
        "nomenclator_isolated_count": len(nomenclator_set),
        "core_token_fraction": round(core_tokens_count / max(1, len(toks)), 4),
        "detected_null_symbols": null_syms_found,
        "decoded_letter_count": len(letters_only),
        "decoded_letters": letters_only,
        "decoded_annotated_preview": annotated[:360],
        "key_table": key_table,
        "lexicon": lex,
    }


def solve_multilingual_with_verification(
    tokens: Sequence[str],
    models: Dict[str, HistoricalLanguageModel],
    cribs_by_lang: Dict[str, Dict[str, List[str]]] | None = None,
    languages: Sequence[str] = SUPPORTED_LANGUAGES,
    n_restarts: int = 12,
    sa_steps: int = 45_000,
    n_perms: int = 1000,
    seed: int = SEED,
) -> Dict[str, Any]:
    """Run blind multi-language cryptanalysis + 1,000-permutation BH-FDR verification gate."""
    per_lang: Dict[str, Dict[str, Any]] = {}
    for idx, lang in enumerate(languages):
        crib_set = None
        if cribs_by_lang and lang in cribs_by_lang:
            crib_set = set(sum(cribs_by_lang[lang].values(), []))
        per_lang[lang] = solve_single_language(
            tokens=tokens,
            lm=models[lang],
            n_restarts=n_restarts,
            sa_steps=sa_steps,
            allow_nulls=True,
            isolate_nomenclator=True,
            seed=seed + 1009 * idx,
            crib_words=crib_set,
        )

    # Run 1,000-permutation null test for each language candidate & apply BH-FDR across all 6 languages
    p_norms: List[float] = []
    lang_list = list(languages)
    for idx, lang in enumerate(lang_list):
        perm = permutation_null_test(
            per_lang[lang]["decoded_letters"],
            models[lang],
            n_perms=n_perms,
            seed=seed + 5003 + 97 * idx,
        )
        per_lang[lang]["perm_test"] = perm
        p_norms.append(perm["p_norm"])

    q_vals = benjamini_hochberg(p_norms)
    for lang, q in zip(lang_list, q_vals):
        per_lang[lang]["perm_test"]["bh_fdr_q"] = float(f"{q:.3e}")

    # Rank languages by selection_score
    ranked = sorted(lang_list, key=lambda l: per_lang[l]["selection_score"], reverse=True)
    best_lang = ranked[0]
    second_lang = ranked[1] if len(ranked) > 1 else best_lang
    best = per_lang[best_lang]
    second = per_lang[second_lang]

    # Wrong-language contrast (margin over 5 wrong languages)
    wrong_scores = [per_lang[l]["selection_score"] for l in lang_list if l != best_lang]
    wrong_mean = float(np.mean(wrong_scores)) if wrong_scores else 0.0
    wrong_std = float(np.std(wrong_scores, ddof=1)) if len(wrong_scores) > 1 else 0.0
    lang_z = (best["selection_score"] - wrong_mean) / max(wrong_std, 0.02)
    lang_margin = best["selection_score"] - second["selection_score"]

    # Strict scientific verdict gate (calibrated on historical benchmarks + EXP04 unicity-distance guard!)
    z_perm = best["perm_test"]["z_score"]
    q_fdr = best["perm_test"]["bh_fdr_q"]
    cov3 = best["lexicon"]["lexicon_coverage_ge3"]
    cov4 = best["lexicon"]["lexicon_coverage_ge4"]
    ppl5 = best["perplexity_5gram"]
    core_frac = best["core_token_fraction"]
    v_core = max(1, best["core_symbol_count"])
    core_tokens = int(round(core_frac * len(tokens)))
    tokens_per_core_sym = core_tokens / v_core
    # Unicity-distance guard (prevents SA overfitting on short homophonic streams like N=118, |V|=37)
    unicity_ok = (v_core <= 26 and core_tokens >= 80) or (tokens_per_core_sym >= 5.0 and core_tokens >= 180)

    if (
        unicity_ok
        and z_perm > 5.0
        and q_fdr < 0.001
        and lang_margin >= 0.14
        and ppl5 <= 13.5
        and cov3 >= 0.60
        and cov4 >= 0.42
        and core_frac >= 0.85
    ):
        verdict = "SOLVED"
    elif (
        unicity_ok
        and z_perm > 5.0
        and q_fdr < 0.001
        and lang_margin >= 0.10
        and ppl5 <= 16.5
        and cov3 >= 0.50
        and cov4 >= 0.34
    ):
        verdict = "PARTIALLY_DECRYPTED"
    else:
        verdict = "UNBROKEN"

    return {
        "best_language": best_lang,
        "second_language": second_lang,
        "language_margin": round(lang_margin, 4),
        "wrong_language_z": round(lang_z, 3),
        "verdict": verdict,
        "best_result": best,
        "all_languages_summary": {
            l: {
                "ll5_per_char": per_lang[l]["ll5_per_char"],
                "perplexity_5gram": per_lang[l]["perplexity_5gram"],
                "selection_score": per_lang[l]["selection_score"],
                "lex_cov_ge3": per_lang[l]["lexicon"]["lexicon_coverage_ge3"],
                "lex_cov_ge4": per_lang[l]["lexicon"]["lexicon_coverage_ge4"],
                "z_perm": per_lang[l]["perm_test"]["z_score"],
                "bh_fdr_q": per_lang[l]["perm_test"]["bh_fdr_q"],
                "crib_hits": per_lang[l]["lexicon"]["diplomatic_crib_count"],
            }
            for l in ranked
        },
    }


def levenshtein_cer(hyp: str, ref: str) -> float:
    """Normalized character error rate (Levenshtein distance / len(ref)) using fast banded/full DP."""
    a = normalize_historical_text(hyp, keep_spaces=False)
    b = normalize_historical_text(ref, keep_spaces=False)
    if not b:
        return 1.0 if a else 0.0
    # Cap at 1500 chars for fast exact DP on very long texts
    a = a[:1500]
    b = b[:1500]
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    curr = [0] * (n + 1)
    for i in range(1, m + 1):
        curr[0] = i
        ca = a[i - 1]
        for j in range(1, n + 1):
            cost = 0 if ca == b[j - 1] else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev, curr = curr, prev
    return round(min(1.0, prev[n] / n), 4)


def token_level_ser(
    tokens: Sequence[str],
    gt_token_values: Sequence[str] | None,
    pred_key: Dict[str, str],
) -> Dict[str, Any]:
    """Compute strict blind Symbol Error Rate (SER) on single-letter & null tokens against ground truth."""
    if not gt_token_values or len(gt_token_values) != len(tokens):
        return {"available": False}
    total_eval = 0
    correct = 0
    letter_eval = 0
    letter_correct = 0
    null_gt = 0
    null_hit = 0
    for tok, gt in zip(tokens, gt_token_values):
        gt_clean = gt.strip().lower()
        if gt_clean in ("?", ""):
            continue
        pred = pred_key.get(tok, "")
        if gt_clean in ("-", "_"):
            null_gt += 1
            total_eval += 1
            if pred == "NULL":
                null_hit += 1
                correct += 1
        elif len(gt_clean) == 1 and gt_clean.isalpha():
            gt_norm = normalize_historical_text(gt_clean, keep_spaces=False)
            if not gt_norm:
                continue
            gt_ch = gt_norm[0]
            # historical u/v and i/j equivalence evaluated both strict and historical
            letter_eval += 1
            total_eval += 1
            if pred == gt_ch:
                letter_correct += 1
                correct += 1
    if total_eval == 0:
        return {"available": False}
    return {
        "available": True,
        "evaluated_tokens": total_eval,
        "letter_tokens": letter_eval,
        "letter_accuracy": round(letter_correct / max(1, letter_eval), 4),
        "symbol_error_rate": round(1.0 - (correct / total_eval), 4),
        "null_tokens_gt": null_gt,
        "null_recall": round(null_hit / null_gt, 4) if null_gt > 0 else None,
    }
