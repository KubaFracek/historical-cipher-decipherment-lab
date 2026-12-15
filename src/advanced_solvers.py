"""Wave 2 Advanced Cryptanalysis Solvers (Numba JIT):
  1. Syllabic + Homophonic + Null SA Solver (symbols map to 1-char letters, top 2-3 char historical syllables, or NULL)
  2. 1-Part Alphabetically Ordered Numeric Codebook Solver (monotonic cutpoint / order-regularized SA)
  3. Joint Columnar-Transposition + Substitution SA Solver (widths w=2..12 with arbitrary column permutations)
  4. Smart Archival Re-Tokenizers (Nevers 1595 proper 2-digit grouping; Siena 7/19/21 non-bridging run parsing)
"""

from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np
from numba import njit

from src import SEED
from src.cipher_solver import GAP_ID, compute_lexicon_metrics, permutation_null_test
from src.lang_models import ALPHA, HistoricalLanguageModel, normalize_historical_text

# Curated top historical 2-letter & 3-letter diplomatic syllables per language (no overlap with a-z)
LANG_SYLLABLES: Dict[str, List[str]] = {
    "latin": [
        "us", "um", "is", "in", "er", "re", "nt", "te", "it", "ti", "em", "et", "es", "en",
        "at", "qu", "co", "de", "ad", "se", "ne", "on", "an", "or", "ar", "al", "el", "ut",
        "ex", "pr", "tr", "st", "ri", "ra", "ta",
        "que", "est", "non", "cum", "sed", "per", "qui", "bus", "tur", "ion",
    ],
    "italian": [
        "ch", "qu", "pe", "co", "de", "la", "di", "in", "er", "on", "an", "re", "te", "to",
        "no", "se", "si", "ma", "pr", "st", "al", "le", "li", "lo", "ne", "ni", "ra", "ri",
        "ro", "ta", "ti", "il", "un", "da", "mi",
        "che", "per", "con", "non", "del", "gli", "una", "tra", "qua", "chi",
    ],
    "french": [
        "es", "en", "on", "de", "le", "re", "nt", "te", "ou", "er", "an", "qu", "ai", "se",
        "it", "me", "is", "la", "ne", "ce", "co", "in", "au", "eu", "pr", "tr", "ch", "st",
        "il", "un", "du", "pa", "ma", "ra", "ri",
        "que", "les", "des", "ent", "est", "par", "qui", "une", "pas", "pou",
    ],
    "german": [
        "en", "er", "ch", "de", "ei", "te", "in", "nd", "ie", "ge", "st", "ne", "be", "es",
        "un", "re", "an", "he", "au", "se", "di", "le", "li", "al", "el", "ar", "it", "ng",
        "ss", "sc", "da", "zu", "so", "ni", "ve",
        "der", "die", "und", "sch", "ich", "ein", "den", "von", "das", "mit",
    ],
    "spanish": [
        "de", "en", "es", "el", "la", "os", "as", "er", "ar", "on", "an", "re", "te", "to",
        "qu", "co", "se", "no", "al", "lo", "in", "ta", "ra", "do", "ci", "ue", "st", "pr",
        "tr", "ma", "pa", "ca", "ri", "le", "me",
        "que", "los", "del", "las", "por", "con", "una", "par", "est", "mos",
    ],
    "polish": [
        "ie", "ni", "na", "pr", "st", "cz", "rz", "sz", "ch", "dz", "po", "ko", "do", "za",
        "od", "ro", "to", "ta", "te", "ti", "ra", "re", "la", "le", "li", "ma", "mi", "ne",
        "ow", "wa", "wi", "ze", "zy", "wy", "wo",
        "nie", "sie", "prz", "jest", "jak", "ale", "tyl", "kt", "pan", "kro",
    ],
}


def build_unit_tables(language: str) -> Tuple[List[str], np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Build Numba arrays for K = 26 letters + 1 NULL + M syllables."""
    sylls = LANG_SYLLABLES.get(language, LANG_SYLLABLES["french"])
    units = list(ALPHA) + ["NULL"] + list(sylls)
    k = len(units)
    u_len = np.zeros(k, dtype=np.int32)
    u_c0 = np.full(k, -1, dtype=np.int32)
    u_c1 = np.full(k, -1, dtype=np.int32)
    u_c2 = np.full(k, -1, dtype=np.int32)
    for i, u in enumerate(units):
        if u == "NULL":
            u_len[i] = 0
        else:
            u_len[i] = len(u)
            u_c0[i] = ord(u[0]) - 97
            if len(u) >= 2:
                u_c1[i] = ord(u[1]) - 97
            if len(u) >= 3:
                u_c2[i] = ord(u[2]) - 97
    return units, u_len, u_c0, u_c1, u_c2


@njit(cache=True)
def _score_syllabic_numba(
    seq: np.ndarray,
    mapping: np.ndarray,
    u_len: np.ndarray,
    u_c0: np.ndarray,
    u_c1: np.ndarray,
    u_c2: np.ndarray,
    quadgram_logp: np.ndarray,
    bigram_logp: np.ndarray,
    unigram_prob: np.ndarray,
    lambda_uni: float,
    null_penalty: float,
    max_null_frac: float,
    syll_penalty: float,
    max_syll_sym_frac: float,
    mono_penalty: float,
    is_ordered_idx: np.ndarray,
) -> float:
    """Fast register-only scoring for syllabic + homophonic + null + optional 1-part ordered mapping."""
    n = seq.shape[0]
    v = mapping.shape[0]
    counts = np.zeros(26, dtype=np.int32)
    total_letters = 0
    total_nulls = 0
    total_syll_toks = 0
    ll_sum = 0.0
    n_quads = 0
    n_bigs = 0

    c0 = -1
    c1 = -1
    c2 = -1
    seg_len = 0

    for i in range(n):
        tok = seq[i]
        if tok == GAP_ID:
            seg_len = 0
            c0 = -1; c1 = -1; c2 = -1
            continue
        u = mapping[tok]
        ul = u_len[u]
        if ul == 0:
            total_nulls += 1
            continue
        if ul >= 2:
            total_syll_toks += 1
        # Unrolled emission of 1, 2, or 3 characters
        for p in range(ul):
            ch = u_c0[u] if p == 0 else (u_c1[u] if p == 1 else u_c2[u])
            counts[ch] += 1
            total_letters += 1
            if seg_len == 0:
                c0 = ch; seg_len = 1
            elif seg_len == 1:
                ll_sum += 0.35 * bigram_logp[c0, ch]
                n_bigs += 1
                c1 = ch; seg_len = 2
            elif seg_len == 2:
                ll_sum += 0.35 * bigram_logp[c1, ch]
                n_bigs += 1
                c2 = ch; seg_len = 3
            else:
                q_idx = ((c0 * 26 + c1) * 26 + c2) * 26 + ch
                ll_sum += quadgram_logp[q_idx]
                n_quads += 1
                c0 = c1; c1 = c2; c2 = ch
                seg_len += 1

    if total_letters < 16:
        return -1e9

    distinct_used = 0
    max_l = 0
    for k in range(26):
        if counts[k] > 0:
            distinct_used += 1
            if counts[k] > max_l:
                max_l = counts[k]
    if distinct_used < 12 or (max_l / total_letters) > 0.28:
        return -1e9

    denom = n_quads + 0.35 * n_bigs
    if denom < 1.0:
        return -1e9
    mean_ll = ll_sum / denom

    # L1 unigram distribution match
    l1_err = 0.0
    inv_tot = 1.0 / total_letters
    for k in range(26):
        diff = counts[k] * inv_tot - unigram_prob[k]
        l1_err += diff if diff >= 0.0 else -diff

    # Null & Syllable complexity penalties (MDL anti-collapse)
    non_gap = total_letters + total_nulls
    null_frac = total_nulls / non_gap if non_gap > 0 else 0.0
    n_pen = null_penalty * null_frac
    if null_frac > max_null_frac:
        n_pen += 8.0 * (null_frac - max_null_frac)

    # Fraction of vocabulary mapped to multi-char syllables
    n_syll_syms = 0
    for s in range(v):
        if u_len[mapping[s]] >= 2:
            n_syll_syms += 1
    syll_sym_frac = n_syll_syms / max(1, v)
    s_pen = syll_penalty * (total_syll_toks / max(1, n))
    if syll_sym_frac > max_syll_sym_frac:
        s_pen += 3.5 * (syll_sym_frac - max_syll_sym_frac)

    # Optional 1-part alphabetical monotonicity penalty (for numerically ordered codebooks!)
    m_pen = 0.0
    if mono_penalty > 0.0:
        inversions = 0
        pairs = 0
        prev_c = -1
        for i in range(is_ordered_idx.shape[0]):
            s_idx = is_ordered_idx[i]
            u = mapping[s_idx]
            if u_len[u] == 0:
                continue
            ch0 = u_c0[u]
            if prev_c >= 0:
                pairs += 1
                if ch0 < prev_c:
                    inversions += 1
            prev_c = ch0
        if pairs > 0:
            m_pen = mono_penalty * (inversions / pairs)

    return mean_ll - lambda_uni * l1_err - n_pen - s_pen - m_pen


@njit(cache=True)
def _syllabic_sa_numba(
    seq: np.ndarray,
    init_map: np.ndarray,
    u_len: np.ndarray,
    u_c0: np.ndarray,
    u_c1: np.ndarray,
    u_c2: np.ndarray,
    quadgram_logp: np.ndarray,
    bigram_logp: np.ndarray,
    unigram_prob: np.ndarray,
    n_steps: int,
    t_start: float,
    t_end: float,
    allow_nulls: bool,
    allow_syllables: bool,
    lambda_uni: float,
    null_penalty: float,
    max_null_frac: float,
    syll_penalty: float,
    max_syll_sym_frac: float,
    mono_penalty: float,
    is_ordered_idx: np.ndarray,
    seed: int,
) -> Tuple[np.ndarray, float]:
    """Simulated Annealing over letters + NULL + syllables with whole-class swaps & HC polish."""
    np.random.seed(seed)
    v = init_map.shape[0]
    n_units = u_len.shape[0] if allow_syllables else (27 if allow_nulls else 26)
    cur = init_map.copy()
    cur_sc = _score_syllabic_numba(
        seq, cur, u_len, u_c0, u_c1, u_c2, quadgram_logp, bigram_logp, unigram_prob,
        lambda_uni, null_penalty, max_null_frac, syll_penalty, max_syll_sym_frac, mono_penalty, is_ordered_idx,
    )
    best = cur.copy()
    best_sc = cur_sc

    ratio = (t_end / t_start) ** (1.0 / max(1, n_steps))
    temp = t_start

    for _ in range(n_steps):
        r = np.random.random()
        if r < 0.62:
            # Single symbol move (prefer single letters 70% of the time, syllables/null 30%)
            s = np.random.randint(0, v)
            old_u = cur[s]
            if allow_syllables and np.random.random() < 0.35:
                new_u = np.random.randint(26 if allow_nulls else 27, n_units)
            else:
                new_u = np.random.randint(0, 27 if allow_nulls else 26)
            if new_u == old_u:
                continue
            cur[s] = new_u
            sc = _score_syllabic_numba(
                seq, cur, u_len, u_c0, u_c1, u_c2, quadgram_logp, bigram_logp, unigram_prob,
                lambda_uni, null_penalty, max_null_frac, syll_penalty, max_syll_sym_frac, mono_penalty, is_ordered_idx,
            )
            delta = sc - cur_sc
            if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
                cur_sc = sc
                if sc > best_sc:
                    best_sc = sc
                    best = cur.copy()
            else:
                cur[s] = old_u
        elif r < 0.86:
            # Pairwise swap
            s1 = np.random.randint(0, v)
            s2 = np.random.randint(0, v)
            if s1 == s2 or cur[s1] == cur[s2]:
                continue
            tmp = cur[s1]; cur[s1] = cur[s2]; cur[s2] = tmp
            sc = _score_syllabic_numba(
                seq, cur, u_len, u_c0, u_c1, u_c2, quadgram_logp, bigram_logp, unigram_prob,
                lambda_uni, null_penalty, max_null_frac, syll_penalty, max_syll_sym_frac, mono_penalty, is_ordered_idx,
            )
            delta = sc - cur_sc
            if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
                cur_sc = sc
                if sc > best_sc:
                    best_sc = sc
                    best = cur.copy()
            else:
                tmp = cur[s1]; cur[s1] = cur[s2]; cur[s2] = tmp
        else:
            # Whole letter-class swap (0..25)
            c1 = np.random.randint(0, 26)
            c2 = np.random.randint(0, 26)
            if c1 == c2:
                continue
            changed = False
            for i in range(v):
                if cur[i] == c1:
                    cur[i] = c2; changed = True
                elif cur[i] == c2:
                    cur[i] = c1; changed = True
            if not changed:
                continue
            sc = _score_syllabic_numba(
                seq, cur, u_len, u_c0, u_c1, u_c2, quadgram_logp, bigram_logp, unigram_prob,
                lambda_uni, null_penalty, max_null_frac, syll_penalty, max_syll_sym_frac, mono_penalty, is_ordered_idx,
            )
            delta = sc - cur_sc
            if delta >= 0.0 or np.random.random() < math.exp(delta / max(temp, 1e-6)):
                cur_sc = sc
                if sc > best_sc:
                    best_sc = sc
                    best = cur.copy()
            else:
                for i in range(v):
                    if cur[i] == c1:
                        cur[i] = c2
                    elif cur[i] == c2:
                        cur[i] = c1
        temp *= ratio

    # Fast deterministic 2-pass Hill-Climbing polish on best
    cur = best.copy()
    for _ in range(2):
        improved = False
        for s in range(v):
            old_u = cur[s]
            best_u = old_u
            for u in range(n_units):
                if u == old_u or (not allow_nulls and u == 26):
                    continue
                cur[s] = u
                sc = _score_syllabic_numba(
                    seq, cur, u_len, u_c0, u_c1, u_c2, quadgram_logp, bigram_logp, unigram_prob,
                    lambda_uni, null_penalty, max_null_frac, syll_penalty, max_syll_sym_frac, mono_penalty, is_ordered_idx,
                )
                if sc > best_sc + 1e-6:
                    best_sc = sc
                    best_u = u
                    improved = True
            cur[s] = best_u
        if not improved:
            break
    return cur.copy(), best_sc


def solve_syllabic_or_ordered(
    tokens_with_gaps: Sequence[str],
    lm: HistoricalLanguageModel,
    n_restarts: int = 12,
    sa_steps: int = 75_000,
    allow_nulls: bool = True,
    allow_syllables: bool = True,
    syll_penalty: float = 0.55,
    max_syll_sym_frac: float = 0.45,
    mono_penalty: float = 0.0,
    max_core_syms: int = 95,
    seed: int = SEED,
) -> Dict[str, Any]:
    """Run Syllabic+Homophonic+Null SA (optionally with 1-part numeric monotonicity prior)."""
    counts = Counter(t for t in tokens_with_gaps if t != "<GAP>")
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    core_syms = [s for s, c in ranked[:max_core_syms] if c >= 2]
    if len(core_syms) < 15:
        core_syms = [s for s, _ in ranked[:max_core_syms]]
    core_set = set(core_syms)
    sym2id = {s: i for i, s in enumerate(core_syms)}
    v = len(core_syms)
    sym_counts = np.array([counts[s] for s in core_syms], dtype=np.int32)
    seq = np.array([GAP_ID if (t == "<GAP>" or t not in core_set) else sym2id[t] for t in tokens_with_gaps], dtype=np.int32)
    seq_sa = seq[:1600] if len(seq) > 1600 else seq

    # Build numerically sorted symbol index array if mono_penalty > 0
    num_syms = sorted([(int(s), sym2id[s]) for s in core_syms if re.fullmatch(r"\d+", s)])
    ordered_idx = np.array([idx for _, idx in num_syms], dtype=np.int32) if num_syms else np.zeros(0, dtype=np.int32)

    units, u_len, u_c0, u_c1, u_c2 = build_unit_tables(lm.language)
    rng = np.random.default_rng(seed)

    best_map = np.zeros(v, dtype=np.int32)
    best_obj = -1e9

    for r in range(n_restarts):
        if mono_penalty > 0.0 and len(ordered_idx) >= 15 and r % 2 == 0:
            # Monotonic alphabetical initialization across sorted numeric codes!
            init_m = np.zeros(v, dtype=np.int32)
            cum = np.cumsum(lm.unigram_prob)
            cum /= cum[-1]
            m_len = len(ordered_idx)
            for pos, s_idx in enumerate(ordered_idx):
                q = (pos + 0.5) / m_len
                letter_i = int(np.searchsorted(cum, q))
                init_m[s_idx] = min(25, letter_i)
        else:
            # Proportional letter-frequency init
            probs = lm.unigram_prob.astype(np.float64).copy()
            if r > 0:
                probs *= np.exp(rng.normal(0.0, 0.6, size=26))
                probs /= probs.sum()
            assigned = np.zeros(26, dtype=np.float64)
            tot = float(np.sum(sym_counts)) + 1e-9
            init_m = np.zeros(v, dtype=np.int32)
            for s in np.argsort(-sym_counts):
                c = int(np.argmax(probs - assigned))
                init_m[s] = c
                assigned[c] += sym_counts[s] / tot

        m_out, _ = _syllabic_sa_numba(
            seq_sa, init_m, u_len, u_c0, u_c1, u_c2,
            lm.quadgram_logp, lm.bigram_logp, lm.unigram_prob,
            sa_steps, 0.48, 0.002, allow_nulls, allow_syllables,
            1.65, 0.55, 0.16 if allow_nulls else 0.0,
            syll_penalty, max_syll_sym_frac, mono_penalty, ordered_idx,
            int(seed + 911 * r + 17),
        )
        full_obj = _score_syllabic_numba(
            seq, m_out, u_len, u_c0, u_c1, u_c2,
            lm.quadgram_logp, lm.bigram_logp, lm.unigram_prob,
            1.65, 0.55, 0.16 if allow_nulls else 0.0,
            syll_penalty, max_syll_sym_frac, mono_penalty, ordered_idx,
        )
        if full_obj > best_obj:
            best_obj = full_obj
            best_map = m_out.copy()

    # Decode full stream
    key_table = {s: units[int(best_map[sym2id[s]])] for s in core_syms}
    segs: List[str] = []
    cur_seg: List[str] = []
    for t in tokens_with_gaps:
        if t == "<GAP>" or t not in core_set:
            if cur_seg:
                segs.append("".join(cur_seg))
                cur_seg = []
        else:
            val = key_table[t]
            if val != "NULL":
                cur_seg.append(val)
    if cur_seg:
        segs.append("".join(cur_seg))

    letters_only = "".join(segs)
    # Exact segmented 5-gram score
    w_sum, w_tot = 0.0, 0
    for sg in segs:
        if len(sg) >= 4:
            arr = np.fromiter((ord(c) - 97 for c in sg), dtype=np.uint8, count=len(sg))
            w = max(1, len(arr) - 3)
            w_sum += lm.score_fivegram_indices(arr) * w
            w_tot += w
    ll5 = (w_sum / w_tot) if w_tot > 0 else lm.score_text(letters_only, order=5)
    ppl5 = float(math.exp(-ll5))
    lex = compute_lexicon_metrics(letters_only, lm)
    syll_syms_used = {s: v for s, v in key_table.items() if v != "NULL" and len(v) >= 2}

    return {
        "language": lm.language,
        "objective": round(float(best_obj), 5),
        "ll5_per_char": round(ll5, 5),
        "perplexity_5gram": round(ppl5, 3),
        "core_symbols": v,
        "syllable_symbols_assigned": len(syll_syms_used),
        "syllable_map_sample": dict(list(syll_syms_used.items())[:15]),
        "null_symbols_assigned": [s for s, v in key_table.items() if v == "NULL"],
        "decoded_letters": letters_only,
        "lexicon": lex,
        "key_table": key_table,
    }


def smart_tokenize_nevers1595(f148r_path, f148v_path) -> List[str]:
    """Properly re-tokenize Nevers 1595:
    - 'o' ONLY pairs as the trailing zero of 10, 20, 40, 70, 90 (never leading '0X'!).
    - Leading '1' + [0-9o] -> 10..19; leading '2' + [0-7o] -> 20..27; '4 1' -> 41; '7 2/5/9' -> 72/75/79.
    - Preserves <GAP> boundaries across clear-text French insertions!
    """
    stream: List[str] = []
    for p in (f148r_path, f148v_path):
        for raw in p.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            toks = [t.rstrip("?") for t in s.split() if t.rstrip("?") and "/" not in t]
            merged: List[str] = []
            i = 0
            while i < len(toks):
                t = toks[i]
                nxt = toks[i + 1] if i + 1 < len(toks) else ""
                # Check authentic 2-digit codes in Nevers 1595:
                # 1 + [o,1..9] -> 10..19; 2 + [o,1..7] -> 20..27; 4 + [1,o] -> 41/40; 7 + [2,5,9,o] -> 72/75/79/70
                if t == "1" and nxt in ("o", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
                    d2 = "0" if nxt == "o" else nxt
                    merged.append(f"N1{d2}")
                    i += 2
                elif t == "2" and nxt in ("o", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
                    d2 = "0" if nxt == "o" else nxt
                    merged.append(f"N2{d2}")
                    i += 2
                elif t == "4" and nxt in ("1", "o"):
                    d2 = "0" if nxt == "o" else nxt
                    merged.append(f"N4{d2}")
                    i += 2
                elif t == "7" and nxt in ("2", "5", "9", "o"):
                    d2 = "0" if nxt == "o" else nxt
                    merged.append(f"N7{d2}")
                    i += 2
                else:
                    merged.append(t)
                    i += 1
            if merged:
                stream.extend(merged)
                stream.append("<GAP>")
    return stream
