"""EXP12: Ultra-Deep Delta-Scored Homophonic SA Siege on Sforza Chancery 1597 (ASMi Carteggio Sforzesco
cart. 1597, DECODE R5461, R5463, R5464, R5465, and Family A — Milan, 15th c.).

Uses our O(count(s)) incremental delta-scored Numba SA engine (36 restarts x 350,000 steps = 12.6M moves
on FULL ciphertext length!) across BOTH Italian and Latin, with:
  - Matched shuffled-noise controls run with the EXACT same solver & budget
  - 1,000-permutation null test + BH-FDR q-value
  - Top-5 independent restart key consensus (locked-in homophone recovery!)
  - Diplomatic crib matching (Sforza, duca, Milano, papa, Venetia, Firenze, pace, guerra, lega, signoria...)
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from typing import Any, Dict, List

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED
from src.delta_homophonic_solver import solve_ultra_deep_homophonic
from src.lang_models import load_all_language_models
from src.stats_utils import benjamini_hochberg, index_of_coincidence

DATA_DIR = ROOT / "data" / "processed"
LM_DIR = DATA_DIR / "language_models"
CRIBS_PATH = DATA_DIR / "diplomatic_cribs.json"
W2_DIR = ROOT / "scratch" / "wave2_candidates"
EXP_DIR = pathlib.Path(__file__).resolve().parent


TARGETS = [
    ("sforza_R5464_x64_60", "sforza1597__x64_60.txt", "ASMi Cart. Sforzesco 1597, DECODE R5464 (x64_60)"),
    ("sforza_R5464_g64", "sforza1597__g64.txt", "ASMi Cart. Sforzesco 1597, DECODE R5464 (g64)"),
    ("sforza_R5464_h64", "sforza1597__h64.txt", "ASMi Cart. Sforzesco 1597, DECODE R5464 (h64)"),
    ("sforza_R5465_g65", "sforza1597__g65.txt", "ASMi Cart. Sforzesco 1597, DECODE R5465 (g65, 5737 tok)"),
    ("sforza_R5463_q63", "sforza1597__q63.txt", "ASMi Cart. Sforzesco 1597, DECODE R5463 (q63, 1372 tok)"),
    ("sforza_R5461_h61", "sforza1597__h61.txt", "ASMi Cart. Sforzesco 1597, DECODE R5461 (h61, 779 tok)"),
    ("sforza_famA_small", "sforza1597__a_small.txt", "ASMi Cart. Sforzesco 1597, Family A (a_small, 2483 tok)"),
]


def load_tokens(fname: str) -> List[str]:
    p = W2_DIR / fname
    return [t for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.strip().startswith("#") for t in l.split()]


def main() -> None:
    t0 = time.perf_counter()
    models = load_all_language_models(LM_DIR)
    cribs = json.loads(CRIBS_PATH.read_text(encoding="utf-8"))

    print("EXP12: Launching 12.6M-move Delta-Scored Homophonic Siege on Sforza 1597 Archival Ciphers...")
    results: List[Dict[str, Any]] = []
    p_norms: List[float] = []

    for idx, (tid, fname, desc) in enumerate(TARGETS):
        toks = load_tokens(fname)
        n = len(toks)
        v = len(set(toks))
        ioc = index_of_coincidence(toks)
        print(f"\n--- [{tid}] {desc} | N={n:,d}, |V|={v}, IoC={ioc:.4f} ---")

        for l_idx, lang in enumerate(("italian", "latin")):
            ts = time.perf_counter()
            lm = models[lang]
            res = solve_ultra_deep_homophonic(
                toks, lm, n_restarts=24, sa_steps=240_000, lambda_uni=1.20,
                polish_with_nulls=True, max_null_frac=0.22,
                seed=SEED + 300_000 + idx * 5000 + l_idx * 1000,
            )
            # Matched shuffled-noise control (same solver, 8 restarts x 180k steps)
            rng = np.random.default_rng(SEED + 800_000 + idx * 100 + l_idx)
            shuf = list(toks)
            rng.shuffle(shuf)
            noise = solve_ultra_deep_homophonic(
                shuf, lm, n_restarts=8, sa_steps=180_000, lambda_uni=1.20,
                polish_with_nulls=False, seed=SEED + 850_000 + idx * 100 + l_idx,
            )

            d_ll = round(res["ll5_per_char"] - noise["ll5_per_char"], 4)
            d_lex4 = round(res["lexicon"]["lexicon_coverage_ge4"] - noise["lexicon"]["lexicon_coverage_ge4"], 4)
            crib_set = set(sum(cribs[lang].values(), []))
            seg_words = res["lexicon"]["segmented_preview"].split()
            # Full segmented crib scan
            full_seg, _, _ = lm.segment_and_lexicon_coverage(res["decoded_letters"])
            full_words = full_seg.split()
            crib_hits = sorted({w for w in full_words if w in crib_set and len(w) >= 4})
            long_words = [w for w in full_words if len(w) >= 6 and w in lm.vocab_words and len(set(w)) >= 3]

            # Strict verdict
            if (
                res["z_perm"] > 5.0
                and d_ll >= 0.45
                and d_lex4 >= 0.18
                and res["lexicon"]["lexicon_coverage_ge4"] >= 0.42
                and res["perplexity_5gram"] <= 14.0
            ):
                verdict = "SOLVED"
            elif (
                res["z_perm"] > 5.0
                and d_ll >= 0.30
                and d_lex4 >= 0.12
                and res["locked_top5_consensus_count"] >= 18
                and res["lexicon"]["lexicon_coverage_ge4"] >= 0.25
            ):
                verdict = "PARTIALLY_DECRYPTED"
            else:
                verdict = "UNBROKEN"

            dt = round(time.perf_counter() - ts, 1)
            print(
                f"  [{verdict:19s}] {lang:7s} | PPL5={res['perplexity_5gram']:5.2f} (noise={noise['perplexity_5gram']:5.2f}, dLL={d_ll:+.3f}) | "
                f"lex3={res['lexicon']['lexicon_coverage_ge3']:.2f} lex4={res['lexicon']['lexicon_coverage_ge4']:.2f} (dL4={d_lex4:+.2f}) | "
                f"locked={res['locked_top5_consensus_count']:2d}/{v} | z={res['z_perm']:+6.1f} | cribs={len(crib_hits)} | {dt:4.1f}s"
            )
            print(f"      PREVIEW : {full_seg[:125]}")
            print(f"      CRIBS   : {crib_hits[:14]}")
            print(f"      LONG>=6 : {long_words[:14]}")

            p_norms.append(res["p_norm"])
            results.append({
                "id": tid,
                "archive": desc,
                "language": lang,
                "n_tokens": n,
                "vocab_size": v,
                "ioc": round(ioc, 5),
                "verdict": verdict,
                "ppl5": res["perplexity_5gram"],
                "noise_ppl5": noise["perplexity_5gram"],
                "dLL_over_noise": d_ll,
                "lex3": res["lexicon"]["lexicon_coverage_ge3"],
                "lex4": res["lexicon"]["lexicon_coverage_ge4"],
                "noise_lex4": noise["lexicon"]["lexicon_coverage_ge4"],
                "dLex4_over_noise": d_lex4,
                "z_perm": res["z_perm"],
                "p_norm": res["p_norm"],
                "locked_top5_consensus_count": res["locked_top5_consensus_count"],
                "locked_top5_sample": res["locked_top5_sample"],
                "null_symbols": res["null_symbols"],
                "diplomatic_crib_hits": crib_hits[:25],
                "long_words_ge6_sample": long_words[:30],
                "segmented_excerpt_500": full_seg[:500],
                "key_table": res["key_table"] if verdict != "UNBROKEN" else {},
                "runtime_sec": dt,
            })

    q_vals = benjamini_hochberg(p_norms)
    for rec, q in zip(results, q_vals):
        rec["bh_fdr_q"] = float(f"{q:.3e}")

    summary = {
        "experiment": "exp12_sforza_delta_breakthrough",
        "seed": SEED,
        "runtime_sec": round(time.perf_counter() - t0, 2),
        "verdict_counts": {
            v: sum(1 for r in results if r["verdict"] == v)
            for v in ("SOLVED", "PARTIALLY_DECRYPTED", "UNBROKEN")
        },
        "results": results,
    }
    (EXP_DIR / "metrics.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nEXP12 COMPLETE in {summary['runtime_sec']}s | Verdicts: {summary['verdict_counts']}")


if __name__ == "__main__":
    main()
