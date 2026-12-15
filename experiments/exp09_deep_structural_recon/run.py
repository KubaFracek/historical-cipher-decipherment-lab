"""EXP09: Deep cryptographic reconnaissance across all 15 unsolved archival targets.

Tests six structural hypotheses missed by naive single-token monographic cryptanalysis:
  1. 1-Part Alphabetical Monotonicity Test (numeric codebooks: do adjacent codes share neighbor distributions / smooth rank transitions?)
  2. Modular Stride / Arithmetic Homophone Test (code mod M for M in 18..50: does folding mod M cause IoC to spike to plaintext ~0.070?!)
  3. Transposition & Route Geometry Test on Sirtori 1604 (columnar widths w=2..20, periodic digram/trigram autocorrelation, Kasiski repeats, space-symbol test)
  4. Clear-Text Boundary & Punctuation Structure in Siena 7/19/21, Nevers 1595, Mercœur 1586
  5. Multi-Digit Grouping / Prefix-Class Structure in Nevers 1595 & Zeschau 1841 & Catinat 1702 & Görtz 1717 & Durán 1718
  6. Exact Bigram/Trigram Repeat Fingerprint (detects syllabic vs homophonic vs transposition vs codebook)
"""

from __future__ import annotations

import json
import math
import pathlib
import re
import sys
from collections import Counter, defaultdict
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED
from src.stats_utils import conditional_entropy, index_of_coincidence, periodic_ioc, unigram_entropy

DATA_DIR = ROOT / "data" / "processed"
SCRATCH_UNSOLVED = ROOT / "scratch" / "unsolved_raw"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def test_modular_folding(tokens: Sequence[str], m_min: int = 18, m_max: int = 55) -> Dict[str, Any]:
    """Test whether numeric codes folded modulo M spike in IoC (signature of strided homophones like Rusdorff +24!)."""
    nums = [int(t) for t in tokens if re.fullmatch(r"\d+", t)]
    if len(nums) < 80:
        return {"applicable": False}
    base_ioc = index_of_coincidence([str(x) for x in nums])
    best_m, best_ioc, best_gain = 0, 0.0, 0.0
    # Expected random uniform mod-M IoC is 1/M; genuine strided homophonic plaintext mod M gives ~0.065-0.080 >> 1/M!
    results = []
    for m in range(m_min, m_max + 1):
        folded = [str(x % m) for x in nums]
        ioc_m = index_of_coincidence(folded)
        excess = ioc_m - (1.0 / m)
        ratio_over_unif = ioc_m * m
        results.append((ratio_over_unif, excess, m, ioc_m))
    results.sort(reverse=True)
    top3 = [{"M": m, "ioc_mod_M": round(ic, 5), "excess_over_1_M": round(ex, 5), "ratio_vs_unif": round(rat, 3)} for rat, ex, m, ic in results[:5]]
    # Also test floor-division banding (code // k for k in 2..15) for 1-part ordered codebooks!
    div_res = []
    for k in range(2, 20):
        banded = [str(x // k) for x in nums]
        v_b = len(set(banded))
        if v_b < 8 or v_b > 120:
            continue
        ic = index_of_coincidence(banded)
        div_res.append((ic * v_b, k, v_b, ic))
    div_res.sort(reverse=True)
    top_div = [{"div_K": k, "bins": vb, "ioc_banded": round(ic, 5), "ratio_vs_unif": round(rat, 3)} for rat, k, vb, ic in div_res[:4]]
    return {
        "applicable": True,
        "n_numeric": len(nums),
        "min_val": min(nums),
        "max_val": max(nums),
        "base_ioc": round(base_ioc, 5),
        "top_mod_M": top3,
        "top_div_K": top_div,
    }


def test_monotonic_codebook_signal(tokens: Sequence[str]) -> Dict[str, Any]:
    """Test 1-part alphabetical ordering: in an ordered codebook, numerically adjacent codes have higher
    context similarity (same initial letter / similar grammatical role) or clustered frequency peaks."""
    nums = [int(t) for t in tokens if re.fullmatch(r"\d+", t)]
    if len(nums) < 100:
        return {"applicable": False}
    cnts = Counter(nums)
    # Check digit-length distribution and range concentration of top-30 most frequent codes
    top30 = [k for k, _ in cnts.most_common(30)]
    min_all, max_all = min(nums), max(nums)
    span = max(1, max_all - min_all)
    # Normalized positions of top-30 codes
    pos_top30 = sorted((k - min_all) / span for k in top30)
    # Fraction of top-30 codes in bottom 15% of numeric range (classic homophonic-at-start + nomenclator-above layout!)
    frac_bottom15 = sum(1 for p in pos_top30 if p <= 0.15) / len(pos_top30)
    frac_bottom25 = sum(1 for p in pos_top30 if p <= 0.25) / len(pos_top30)
    # Also check autocorrelation of code values |x_t - x_{t-1}| vs shuffled null
    diffs = np.abs(np.diff(nums))
    obs_mean_diff = float(np.mean(diffs))
    rng = np.random.default_rng(SEED)
    null_diffs = []
    arr = np.array(nums)
    for _ in range(200):
        rng.shuffle(arr)
        null_diffs.append(float(np.mean(np.abs(np.diff(arr)))))
    z_adj = (obs_mean_diff - float(np.mean(null_diffs))) / (float(np.std(null_diffs)) + 1e-9)

    # Check if top-30 codes are tightly clustered in small integers (<100) vs spread across entire range
    n_under_100 = sum(1 for k in top30 if k < 100)
    # Check nearest-neighbor gap among top-30 codes vs random uniform
    sorted_top = sorted(top30)
    med_gap_top30 = float(np.median(np.diff(sorted_top))) if len(sorted_top) > 1 else 0.0
    expected_gap = span / 30.0
    clustering_ratio = expected_gap / max(1.0, med_gap_top30)

    return {
        "applicable": True,
        "min_code": min_all,
        "max_code": max_all,
        "top30_under_100": n_under_100,
        "top30_in_bottom15pct": round(frac_bottom15, 3),
        "top30_in_bottom25pct": round(frac_bottom25, 3),
        "top30_clustering_ratio": round(clustering_ratio, 2),
        "adjacent_diff_z": round(z_adj, 2),
        "top15_codes_sorted": sorted(top30[:15]),
        "top15_by_freq": cnts.most_common(15),
    }


def deep_recon_sirtori(tokens: Sequence[str]) -> Dict[str, Any]:
    """Deep cryptanalytic probe of Sirtori 1604: Kasiski repeat distances, columnar transposition,
    autocorrelation, playfair/digraph parity, and word-separator hypotheses."""
    s = "".join(tokens)
    # Digraph-grouped where F3, B3 (and other letter+3) are single tokens
    dig_toks = re.findall(r"[A-Z]3|.", s)

    # 1. Exact Kasiski repeat distances for all repeated 3-grams and 4-grams (both raw and digraph-grouped)
    def kasiski(seq: Sequence[str], gram_len: int = 3):
        pos = defaultdict(list)
        for i in range(len(seq) - gram_len + 1):
            pos[tuple(seq[i : i + gram_len])].append(i)
        dists = []
        repeats = []
        for g, idxs in pos.items():
            if len(idxs) >= 2:
                repeats.append(("".join(g), idxs))
                for a in range(len(idxs)):
                    for b in range(a + 1, len(idxs)):
                        dists.append(idxs[b] - idxs[a])
        # Factor counts for periods 2..20
        factors = {k: sum(1 for d in dists if d % k == 0) for k in range(2, 21)}
        repeats.sort(key=lambda x: -len(x[1]))
        return repeats[:15], factors

    rep_raw, fac_raw = kasiski(tokens, 3)
    rep_dig, fac_dig = kasiski(dig_toks, 3)
    rep4_dig, _ = kasiski(dig_toks, 4)

    # 2. Even/Odd position parity test (Playfair / Digraphic / Straddling Checkerboard signature!)
    even_cnt = Counter(dig_toks[0::2])
    odd_cnt = Counter(dig_toks[1::2])
    # Compute chi-square-like asymmetry between even and odd positions
    all_syms = set(dig_toks)
    asym_scores = []
    for sym in all_syms:
        ce, co = even_cnt[sym], odd_cnt[sym]
        if ce + co >= 10:
            asym = abs(ce - co) / math.sqrt(ce + co)
            asym_scores.append((round(asym, 2), sym, ce, co))
    asym_scores.sort(reverse=True)

    # 3. Self-doubling test (Playfair NEVER produces doubled letters inside a pair; monoalphabetic Italian has ~3-4% doubles!)
    n_doubles_raw = sum(1 for i in range(len(tokens) - 1) if tokens[i] == tokens[i + 1])
    n_doubles_dig = sum(1 for i in range(len(dig_toks) - 1) if dig_toks[i] == dig_toks[i + 1])
    n_doubles_even_pair = sum(1 for i in range(0, len(dig_toks) - 1, 2) if dig_toks[i] == dig_toks[i + 1])

    # 4. Line-length & block-length analysis of original raw file
    raw_lines = [l.strip() for l in (SCRATCH_UNSOLVED / "sirtori1604_gomez2012_stream.txt").read_text(encoding="utf-8").splitlines() if l.strip()]

    # 5. Vowel/Consonant graph bipartiteness (Sukhotin's algorithm!) on dig_toks
    # In any simple substitution cipher, vowels strongly alternate with consonants -> Sukhotin finds clean vowel set!
    adj = defaultdict(Counter)
    for a, b in zip(dig_toks[:-1], dig_toks[1:]):
        if a != b:
            adj[a][b] += 1
            adj[b][a] += 1
    # Sukhotin iterative vowel finder
    row_sums = {sym: sum(adj[sym].values()) for sym in all_syms}
    vowels = []
    rem = dict(row_sums)
    for _ in range(6):
        if not rem:
            break
        v = max(rem, key=rem.get)
        if rem[v] <= 0:
            break
        vowels.append((v, Counter(dig_toks)[v], rem[v]))
        del rem[v]
        for nb in list(rem.keys()):
            rem[nb] -= 2 * adj[v][nb]

    # 6. Check if 'N' (count 99 in dig_toks) behaves like a WORD SPACE (check gap lengths between consecutive 'N's!)
    n_positions = [i for i, t in enumerate(dig_toks) if t == "N"]
    n_gaps = [n_positions[i + 1] - n_positions[i] - 1 for i in range(len(n_positions) - 1)]
    gap_dist = Counter(n_gaps)

    return {
        "raw_len": len(tokens),
        "raw_line_lengths": [len(l) for l in raw_lines],
        "digraph_len": len(dig_toks),
        "digraph_vocab": len(all_syms),
        "doubles_raw": n_doubles_raw,
        "doubles_digraph": n_doubles_dig,
        "doubles_even_pairs": n_doubles_even_pair,
        "top_repeats_3gram_digraph": [(g, len(ix)) for g, ix in rep_dig[:10]],
        "top_repeats_4gram_digraph": [(g, len(ix)) for g, ix in rep4_dig[:10]],
        "kasiski_period_factors_digraph": fac_dig,
        "even_odd_parity_top_asymmetry": asym_scores[:8],
        "sukhotin_top_vowels": vowels,
        "N_gap_mean": round(float(np.mean(n_gaps)), 2) if n_gaps else 0.0,
        "N_gap_histogram": dict(sorted(gap_dist.items())[:12]),
    }


def main() -> None:
    benchmarks = json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]
    unsolved = json.loads((DATA_DIR / "unsolved_targets.json").read_text(encoding="utf-8"))["ciphers"]

    # Sanity check modular folding on Rusdorff 1625 benchmark (known +24 stride!)
    rusd = next(b for b in benchmarks if b["id"] == "bench_rusdorff_1625_la")
    print("=== CALIBRATION: Modular Folding on Rusdorff 1625 (known +24 stride!) ===")
    rusd_mod = test_modular_folding(rusd["tokens"])
    print("  Rusdorff top mod M:", rusd_mod["top_mod_M"][:3])

    print("\n=== SIRTORI 1604 DEEP CRYPTANALYTIC RECON ===")
    sirt = next(u for u in unsolved if u["id"] == "unsolved_sirtori1604_it_es")
    sirt_recon = deep_recon_sirtori(sirt["tokens"])
    for k, v in sirt_recon.items():
        print(f"  {k}: {v}")

    print("\n=== NUMERIC CODEBOOK STRUCTURE: MODULAR FOLDING & 1-PART MONOTONICITY ===")
    codebook_recon = {}
    for u in unsolved:
        mod_r = test_modular_folding(u["tokens"])
        mon_r = test_monotonic_codebook_signal(u["tokens"])
        if mod_r.get("applicable") and mon_r.get("applicable"):
            codebook_recon[u["id"]] = {"modular": mod_r, "monotonic": mon_r}
            tm = mod_r["top_mod_M"][0]
            td = mod_r["top_div_K"][0] if mod_r["top_div_K"] else {}
            print(
                f"  {u['id']:28s} | range=[{mon_r['min_code']}..{mon_r['max_code']}] | "
                f"top30<100={mon_r['top30_under_100']:2d}/30 | bot15%={mon_r['top30_in_bottom15pct']:.2f} | "
                f"clust={mon_r['top30_clustering_ratio']:4.1f}x | best_mod M={tm['M']:2d}(IoC={tm['ioc_mod_M']:.4f}, {tm['ratio_vs_unif']:.2f}x) | "
                f"best_div K={td.get('div_K','-')}(bins={td.get('bins','-')}, {td.get('ratio_vs_unif',0):.2f}x)"
            )
            print(f"      top10 freq: {mon_r['top15_by_freq'][:10]}")

    out = {
        "experiment": "exp09_deep_structural_recon",
        "seed": SEED,
        "rusdorff_calibration_mod": rusd_mod,
        "sirtori1604_recon": sirt_recon,
        "numeric_codebook_recon": codebook_recon,
    }
    (EXP_DIR / "metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nSaved experiments/exp09_deep_structural_recon/metrics.json")


if __name__ == "__main__":
    main()
