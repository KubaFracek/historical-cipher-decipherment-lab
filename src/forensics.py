"""Statistical cryptanalytic forensics: IoC, entropies, null detection, nomenclator separation, and cipher classification."""

from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

from src.stats_utils import (
    bigram_entropy,
    conditional_entropy,
    index_of_coincidence,
    periodic_ioc,
    repeated_ngram_stats,
    unigram_entropy,
)


def detect_candidate_nulls(tokens: Sequence[str], min_count: int = 5) -> List[Dict[str, Any]]:
    """Score frequent symbols for null-like behavior (high context entropy, low adjacency selectivity, low doubling).

    A true null inserted freely between letters exhibits:
      1. High left/right neighbor diversity (normalized context entropy close to uniform over neighbors),
      2. Low self-bigram (rarely doubled unless scribe clusters nulls),
      3. Low mutual information with immediate left/right symbols.
    """
    n = len(tokens)
    if n < 40:
        return []
    counts = Counter(tokens)
    left_ctx: Dict[str, Counter] = defaultdict(Counter)
    right_ctx: Dict[str, Counter] = defaultdict(Counter)
    self_double: Counter = Counter()

    for i, tok in enumerate(tokens):
        if i > 0:
            left_ctx[tok][tokens[i - 1]] += 1
            if tokens[i - 1] == tok:
                self_double[tok] += 1
        if i + 1 < n:
            right_ctx[tok][tokens[i + 1]] += 1

    # Compute average normalized neighbor entropy across all symbols with count >= min_count
    scores = []
    for sym, cnt in counts.items():
        if cnt < min_count:
            continue
        # Left & right neighbor diversity (unique neighbors / count) and entropy
        lc = left_ctx[sym]
        rc = right_ctx[sym]
        l_tot = sum(lc.values())
        r_tot = sum(rc.values())
        if l_tot == 0 or r_tot == 0:
            continue
        l_ent = -sum((c / l_tot) * math.log2(c / l_tot) for c in lc.values())
        r_ent = -sum((c / r_tot) * math.log2(c / r_tot) for c in rc.values())
        max_l = math.log2(min(l_tot, len(counts))) if min(l_tot, len(counts)) > 1 else 1.0
        max_r = math.log2(min(r_tot, len(counts))) if min(r_tot, len(counts)) > 1 else 1.0
        norm_ctx_ent = 0.5 * (l_ent / max_l + r_ent / max_r)
        uniq_ratio = 0.5 * (len(lc) / l_tot + len(rc) / r_tot)
        double_rate = self_double[sym] / cnt
        # Nullness score: high neighbor entropy + high neighbor uniqueness + low doubling + moderate frequency
        freq = cnt / n
        freq_penalty = 1.0 if 0.004 <= freq <= 0.065 else 0.75
        null_score = freq_penalty * (0.55 * norm_ctx_ent + 0.45 * uniq_ratio - 0.50 * double_rate)
        scores.append({
            "symbol": sym,
            "count": cnt,
            "freq": round(freq, 5),
            "norm_ctx_entropy": round(norm_ctx_ent, 4),
            "neighbor_uniqueness": round(uniq_ratio, 4),
            "double_rate": round(double_rate, 4),
            "null_score": round(null_score, 4),
        })

    if not scores:
        return []
    vals = np.array([s["null_score"] for s in scores], dtype=np.float64)
    med = float(np.median(vals))
    mad = float(np.median(np.abs(vals - med))) + 1e-6
    for s in scores:
        s["null_z"] = round((s["null_score"] - med) / (1.4826 * mad), 3)
    scores.sort(key=lambda x: x["null_score"], reverse=True)
    return [s for s in scores if s["null_score"] >= 0.86 and s["null_z"] >= 1.2][:12]


def separate_homophones_and_nomenclator(tokens: Sequence[str]) -> Dict[str, Any]:
    """Separate core homophonic/letter symbols from rare or structurally distinct nomenclator code groups."""
    n = len(tokens)
    counts = Counter(tokens)
    vocab = len(counts)
    if n == 0 or vocab == 0:
        return {
            "core_symbols": [],
            "nomenclator_symbols": [],
            "core_token_coverage": 0.0,
            "nomenclator_token_fraction": 0.0,
            "numeric_multidigit_split": False,
        }

    # Check if purely numeric with distinct length tiers (e.g. 1-2 digit homophones vs 3-4 digit nomenclator codes)
    num_tokens = [s for s in counts if re.fullmatch(r"\d+", s)]
    numeric_ratio = len(num_tokens) / vocab
    numeric_split = False
    core_syms: List[str] = []
    nomen_syms: List[str] = []

    if numeric_ratio >= 0.80:
        short_nums = [s for s in counts if re.fullmatch(r"\d{1,2}", s)]
        long_nums = [s for s in counts if re.fullmatch(r"\d{3,}", s)]
        short_tok_mass = sum(counts[s] for s in short_nums) / n
        long_tok_mass = sum(counts[s] for s in long_nums) / n
        # Classic 16th-18th c. diplomatic nomenclator: 2-digit homophones + 3/4-digit nomenclator codes
        if len(short_nums) >= 15 and len(long_nums) >= 10 and short_tok_mass >= 0.45 and long_tok_mass >= 0.04:
            numeric_split = True
            for s in counts:
                if re.fullmatch(r"\d{1,2}", s) and counts[s] >= 2:
                    core_syms.append(s)
                else:
                    nomen_syms.append(s)

    if not numeric_split:
        # Frequency-based separation: core symbols carry bulk of text with count >= max(3, 0.003 * N)
        # If vocab <= 45, almost everything is core alphabet unless count == 1 and vocab > 32
        if vocab <= 35:
            core_syms = list(counts.keys())
            nomen_syms = []
        else:
            min_core_cnt = max(3, int(round(0.0025 * n)))
            ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
            for idx, (s, c) in enumerate(ranked):
                if c >= min_core_cnt and idx < 95:
                    core_syms.append(s)
                else:
                    nomen_syms.append(s)

    core_mass = sum(counts[s] for s in core_syms) / n
    nomen_mass = sum(counts[s] for s in nomen_syms) / n
    return {
        "core_symbol_count": len(core_syms),
        "nomenclator_symbol_count": len(nomen_syms),
        "core_token_coverage": round(core_mass, 4),
        "nomenclator_token_fraction": round(nomen_mass, 4),
        "numeric_multidigit_split": numeric_split,
        "core_symbols": sorted(core_syms, key=lambda s: (-counts[s], s)),
        "nomenclator_symbols": sorted(nomen_syms, key=lambda s: (-counts[s], s)),
    }


def classify_cipher(profile: Dict[str, Any]) -> Tuple[str, str]:
    """Rule-based transparent forensic cipher type classifier.

    Returns (predicted_coarse_class, rationale) where predicted_coarse_class is one of:
      - 'monoalphabetic'
      - 'homophonic'
      - 'nomenclator'
      - 'polyalphabetic_or_transposition'
    """
    n = profile["n_tokens"]
    v = profile["vocab_size"]
    ioc = profile["ioc"]
    h1 = profile["h1_entropy"]
    h_cond = profile["h_cond_entropy"]
    p_ratio = profile["periodic_ioc_ratio"]
    best_p = profile["best_period"]
    hapax_tok_frac = profile["hapax_token_fraction"]
    nomen_frac = profile["nomenclator_split"]["nomenclator_token_fraction"]
    nomen_vocab = profile["nomenclator_split"]["nomenclator_symbol_count"]
    numeric_split = profile["nomenclator_split"]["numeric_multidigit_split"]

    # 1. Polyalphabetic check: compact alphabet (|V| <= 32), depressed IoC (< 0.055), strong periodic spike
    if v <= 32 and ioc < 0.055 and p_ratio >= 1.35 and n >= 120:
        return (
            "polyalphabetic_or_transposition",
            f"Compact alphabet |V|={v}, depressed IoC={ioc:.4f}, periodic IoC spike {p_ratio:.2f}x at k={best_p}.",
        )

    # 2. Nomenclator / Codebook check: large vocabulary (> 78) OR clear numeric 2-digit/3-digit split OR heavy rare tail
    if numeric_split and nomen_vocab >= 15:
        return (
            "nomenclator",
            f"Distinct 1-2 digit homophonic core ({profile['nomenclator_split']['core_symbol_count']} syms) + 3+ digit nomenclator tail ({nomen_vocab} syms, {100*nomen_frac:.1f}% tokens).",
        )
    if v >= 100 and (hapax_tok_frac >= 0.06 or ioc < 0.022):
        return (
            "nomenclator",
            f"Large vocabulary |V|={v}, low IoC={ioc:.4f}, heavy rare-symbol tail (hapax tokens={100*hapax_tok_frac:.1f}%, H1={h1:.2f} bits).",
        )
    if v >= 78 and nomen_frac >= 0.08 and h1 >= 5.35:
        return (
            "nomenclator",
            f"Extended vocabulary |V|={v} with H1={h1:.2f} bits and {100*nomen_frac:.1f}% rare code-group tail.",
        )

    # 3. Monoalphabetic vs Homophonic
    # Classic European plaintext IoC ~ 0.065-0.078, H1 ~ 3.9-4.3 bits, |V| <= 30 (or up to ~58 with rare scribal variants/abbreviations like Borg)
    if ioc >= 0.056 and h1 <= 4.55:
        return (
            "monoalphabetic",
            f"Plaintext-like IoC={ioc:.4f} (>=0.056) and H1={h1:.2f} bits (<=4.55) consistent with 1-to-1 monoalphabetic substitution.",
        )

    # 4. Homophonic substitution (with or without nulls)
    if v >= 28 and (ioc < 0.056 or h1 > 4.55):
        return (
            "homophonic",
            f"Flattened frequency profile (IoC={ioc:.4f}, H1={h1:.2f} bits, H_cond={h_cond:.2f} bits) over |V|={v} symbols characteristic of homophonic substitution.",
        )

    return (
        "monoalphabetic",
        f"Compact symbol inventory |V|={v}, IoC={ioc:.4f}, H1={h1:.2f} bits.",
    )


def analyze_ciphertext(tokens: Sequence[str], cipher_id: str = "unknown") -> Dict[str, Any]:
    """Compute complete forensic statistical profile for a tokenized ciphertext."""
    toks = list(tokens)
    n = len(toks)
    counts = Counter(toks)
    v = len(counts)
    ioc = index_of_coincidence(toks)
    p_iocs = periodic_ioc(toks, max_period=20)
    # Find best period k >= 2
    p_ge2 = {k: val for k, val in p_iocs.items() if k >= 2}
    if p_ge2:
        best_period = max(p_ge2, key=p_ge2.get)
        max_periodic = p_ge2[best_period]
    else:
        best_period = 1
        max_periodic = ioc
    periodic_ratio = (max_periodic / ioc) if ioc > 1e-9 else 1.0

    h1 = unigram_entropy(toks)
    h2 = bigram_entropy(toks)
    h_cond = conditional_entropy(toks)
    norm_h1 = h1 / math.log2(v) if v > 1 else 0.0

    hapax_syms = sum(1 for c in counts.values() if c == 1)
    hapax_vocab_frac = hapax_syms / v if v > 0 else 0.0
    hapax_tok_frac = hapax_syms / n if n > 0 else 0.0

    rep = repeated_ngram_stats(toks, ns=(2, 3, 4))
    cand_nulls = detect_candidate_nulls(toks)
    nom_split = separate_homophones_and_nomenclator(toks)

    top10 = counts.most_common(10)
    top5_mass = sum(c for _, c in counts.most_common(5)) / n if n > 0 else 0.0

    profile: Dict[str, Any] = {
        "id": cipher_id,
        "n_tokens": n,
        "vocab_size": v,
        "v_over_26": round(v / 26.0, 3),
        "type_token_ratio": round(v / n, 4) if n > 0 else 0.0,
        "ioc": round(ioc, 5),
        "best_period": int(best_period),
        "max_periodic_ioc": round(max_periodic, 5),
        "periodic_ioc_ratio": round(periodic_ratio, 3),
        "periodic_ioc_curve": {str(k): round(val, 5) for k, val in p_iocs.items()},
        "h1_entropy": round(h1, 4),
        "h2_entropy": round(h2, 4),
        "h_cond_entropy": round(h_cond, 4),
        "normalized_h1": round(norm_h1, 4),
        "hapax_symbol_count": hapax_syms,
        "hapax_vocab_fraction": round(hapax_vocab_frac, 4),
        "hapax_token_fraction": round(hapax_tok_frac, 4),
        "top5_token_mass": round(top5_mass, 4),
        "top10_symbols": [[s, c] for s, c in top10],
        "repeated_ngrams": {k: (round(val, 5) if isinstance(val, float) else val) for k, val in rep.items()},
        "candidate_nulls": cand_nulls,
        "nomenclator_split": {
            "core_symbol_count": nom_split["core_symbol_count"],
            "nomenclator_symbol_count": nom_split["nomenclator_symbol_count"],
            "core_token_coverage": nom_split["core_token_coverage"],
            "nomenclator_token_fraction": nom_split["nomenclator_token_fraction"],
            "numeric_multidigit_split": nom_split["numeric_multidigit_split"],
        },
    }
    pred_class, rationale = classify_cipher(profile)
    profile["predicted_class"] = pred_class
    profile["classification_rationale"] = rationale
    return profile
