"""EXP05: Structural key-matching, chancery family clustering, and archive cross-check.

Compares all 15 unsolved archival targets against each other and against the 9 known
historical benchmark keys across:
  1. Normalized rank-frequency Zipf spectrum cosine & Jensen-Shannon similarity
  2. Token-morphology signature (1-digit, 2-digit, 3-digit, 4-digit, alphabetic, symbolic)
  3. Direct symbol-inventory Jaccard overlap (especially meaningful for numeric nomenclators and regional archives)
  4. Forensic feature-vector similarity (IoC, H1, H_cond, hapax fraction, n-gram repetition)
"""

from __future__ import annotations

import json
import math
import pathlib
import re
import sys
from collections import Counter
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED

DATA_DIR = ROOT / "data" / "processed"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def token_morphology_vec(tokens: Sequence[str]) -> np.ndarray:
    """6-dim normalized profile: [1-dig, 2-dig, 3-dig, 4+-dig, single-alpha, multi-char-non-digit]."""
    n = max(1, len(tokens))
    c = np.zeros(6, dtype=np.float64)
    for t in tokens:
        if re.fullmatch(r"\d", t):
            c[0] += 1
        elif re.fullmatch(r"\d{2}", t):
            c[1] += 1
        elif re.fullmatch(r"\d{3}", t):
            c[2] += 1
        elif re.fullmatch(r"\d{4,}", t):
            c[3] += 1
        elif len(t) == 1 and t.isalpha():
            c[4] += 1
        else:
            c[5] += 1
    return c / n


def rank_freq_spectrum(tokens: Sequence[str], k: int = 40) -> np.ndarray:
    """Normalized top-k rank-frequency vector (padding with 0 if |V| < k)."""
    n = max(1, len(tokens))
    cnts = [c / n for _, c in Counter(tokens).most_common(k)]
    arr = np.zeros(k, dtype=np.float64)
    arr[: len(cnts)] = cnts
    norm = np.linalg.norm(arr)
    return arr / norm if norm > 1e-12 else arr


def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    na = float(np.linalg.norm(a))
    nb = float(np.linalg.norm(b))
    if na < 1e-12 or nb < 1e-12:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


def jaccard_sim(s1: set[str], s2: set[str]) -> float:
    if not s1 or not s2:
        return 0.0
    return len(s1 & s2) / len(s1 | s2)


def forensic_vec(prof: Dict[str, Any]) -> np.ndarray:
    return np.array([
        prof["ioc"] * 12.0,
        prof["h1_entropy"] / 8.0,
        prof["h_cond_entropy"] / 4.5,
        prof["hapax_token_fraction"] * 3.0,
        min(prof["vocab_size"], 400) / 400.0,
        prof["repeated_ngrams"]["repeat_rate_2gram"] * 2.0,
    ], dtype=np.float64)


def pair_similarity(
    a_rec: Dict[str, Any],
    b_rec: Dict[str, Any],
    prof_map: Dict[str, Dict[str, Any]],
) -> Dict[str, float]:
    toks_a, toks_b = a_rec["tokens"], b_rec["tokens"]
    morph_sim = cosine_sim(token_morphology_vec(toks_a), token_morphology_vec(toks_b))
    spec_sim = cosine_sim(rank_freq_spectrum(toks_a), rank_freq_spectrum(toks_b))
    forensic_sim = cosine_sim(forensic_vec(prof_map[a_rec["id"]]), forensic_vec(prof_map[b_rec["id"]]))
    vocab_a, vocab_b = set(toks_a), set(toks_b)
    jacc = jaccard_sim(vocab_a, vocab_b)

    # Top-20 most frequent symbol overlap (strong indicator of shared key when >= 0.45 on non-trivial alphabets)
    top20_a = {s for s, _ in Counter(toks_a).most_common(20)}
    top20_b = {s for s, _ in Counter(toks_b).most_common(20)}
    top20_jacc = jaccard_sim(top20_a, top20_b)

    # Composite structural chancery similarity
    composite = 0.30 * morph_sim + 0.25 * spec_sim + 0.25 * forensic_sim + 0.20 * jacc
    return {
        "composite_similarity": round(composite, 4),
        "morphology_cosine": round(morph_sim, 4),
        "rank_spectrum_cosine": round(spec_sim, 4),
        "forensic_cosine": round(forensic_sim, 4),
        "vocab_jaccard": round(jacc, 4),
        "top20_symbol_jaccard": round(top20_jacc, 4),
        "shared_symbols_count": len(vocab_a & vocab_b),
    }


def main() -> None:
    benchmarks = json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]
    unsolved = json.loads((DATA_DIR / "unsolved_targets.json").read_text(encoding="utf-8"))["ciphers"]
    exp01 = json.loads((DATA_DIR / "exp01_forensic_profiles.json").read_text(encoding="utf-8"))
    prof_map = {p["id"]: p for p in exp01["benchmarks"] + exp01["unsolved_targets"]}

    # 1. Pairwise similarity among all 15 unsolved targets (detect shared/sister chancery keys)
    unsolved_pairs: List[Dict[str, Any]] = []
    for i in range(len(unsolved)):
        for j in range(i + 1, len(unsolved)):
            sim = pair_similarity(unsolved[i], unsolved[j], prof_map)
            unsolved_pairs.append({
                "target_a": unsolved[i]["id"],
                "target_b": unsolved[j]["id"],
                "year_a": unsolved[i]["year"],
                "year_b": unsolved[j]["year"],
                **sim,
            })
    unsolved_pairs.sort(key=lambda x: x["composite_similarity"], reverse=True)

    # 2. Cross-check each unsolved target against the 9 known benchmark historical keys
    unsolved_vs_bench: List[Dict[str, Any]] = []
    for u in unsolved:
        best_match = None
        for b in benchmarks:
            sim = pair_similarity(u, b, prof_map)
            cand = {
                "unsolved_id": u["id"],
                "closest_benchmark_id": b["id"],
                "benchmark_cipher_type": b["cipher_type"],
                "benchmark_language": b["language"],
                **sim,
            }
            if best_match is None or cand["composite_similarity"] > best_match["composite_similarity"]:
                best_match = cand
        # Assess whether identical key is plausible (requires high top20_symbol_jaccard >= 0.45 AND high vocab_jaccard >= 0.35)
        best_match["same_key_plausible"] = bool(
            best_match["vocab_jaccard"] >= 0.35 and best_match["top20_symbol_jaccard"] >= 0.45
        )
        unsolved_vs_bench.append(best_match)

    # 3. Special archival family checks (e.g., Siena Concistoro 7 vs 19 vs 21; 18th c. French/German numeric nomenclators)
    siena_pairs = [p for p in unsolved_pairs if "siena" in p["target_a"] and "siena" in p["target_b"]]
    high_sim_unsolved = [p for p in unsolved_pairs if p["composite_similarity"] >= 0.80]

    # Check if any two unsolved letters plausibly share the EXACT same key
    exact_key_candidates = [
        p for p in unsolved_pairs if p["vocab_jaccard"] >= 0.35 and p["top20_symbol_jaccard"] >= 0.35
    ]

    out = {
        "experiment": "exp05_key_matching_and_archive_cross_check",
        "seed": SEED,
        "unsolved_pair_count": len(unsolved_pairs),
        "high_structural_similarity_pairs_ge_080": len(high_sim_unsolved),
        "exact_shared_key_candidates_between_unsolved": exact_key_candidates,
        "exact_match_to_known_benchmark_keys": [m for m in unsolved_vs_bench if m["same_key_plausible"]],
        "siena_concistoro_family_check": siena_pairs,
        "top15_unsolved_chancery_pairs": unsolved_pairs[:15],
        "unsolved_to_closest_benchmark": unsolved_vs_bench,
    }
    (DATA_DIR / "exp05_key_matching_results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    (EXP_DIR / "metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    print("EXP05 Structural Key Matching & Chancery Cross-Check complete!")
    print("\n--- Top 10 Structurally Similar Unsolved Chancery Pairs ---")
    for p in unsolved_pairs[:10]:
        print(
            f"  {p['target_a']:26s} <-> {p['target_b']:26s} | comp={p['composite_similarity']:.3f} | "
            f"morph={p['morphology_cosine']:.3f} | spec={p['rank_spectrum_cosine']:.3f} | "
            f"jacc={p['vocab_jaccard']:.3f} | top20={p['top20_symbol_jaccard']:.3f} ({p['shared_symbols_count']} syms)"
        )
    print("\n--- Siena Concistoro 15th c. Family Check (Same Key?) ---")
    for p in siena_pairs:
        print(
            f"  {p['target_a']:26s} <-> {p['target_b']:26s} | comp={p['composite_similarity']:.3f} | "
            f"jacc={p['vocab_jaccard']:.3f} | top20={p['top20_symbol_jaccard']:.3f} ({p['shared_symbols_count']} shared)"
        )
    print("\n--- Closest Known Benchmark Key Structural Analog ---")
    for m in unsolved_vs_bench:
        flag = "SAME-KEY?" if m["same_key_plausible"] else "analog"
        print(
            f"  {m['unsolved_id']:28s} -> {m['closest_benchmark_id']:25s} [{flag:9s}] | "
            f"comp={m['composite_similarity']:.3f} | jacc={m['vocab_jaccard']:.3f} | top20={m['top20_symbol_jaccard']:.3f}"
        )


if __name__ == "__main__":
    main()
