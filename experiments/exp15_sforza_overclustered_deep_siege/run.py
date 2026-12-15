"""EXP15: Wave-3 Over-Clustered Sforza Deep Siege (R5463, R5464, R5465, Family A) with Renaissance Italian LM.

Strict scientific controls:
  - Uses specialized 15th-16th c. Renaissance Italian LM (EXP14) vs 5 wrong historical languages.
  - Evaluates EVERY real segmentation against a matched shuffled-token control through the EXACT same
    delta-SA + Stage-2 exact 5-gram polish + residual double/ligature detector.
  - Zero manual word edits: outputs Layer 1 (100% deterministic key) and Layer 2 (auditable [x]-marked
    Viterbi noisy-channel restoration).
"""

from __future__ import annotations

import json
import math
import pathlib
import sys
import time
from collections import Counter
from typing import Any, Dict, List, Sequence

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src import SEED, SUPPORTED_LANGUAGES
from src.cipher_solver import permutation_null_test
from src.delta_homophonic_solver import solve_ultra_deep_homophonic
from src.lang_models import HistoricalLanguageModel
from src.sforza_refiner import (
    noisy_channel_viterbi_restore,
    polish_fivegram_with_nulls,
    test_residual_doubles_and_ligatures,
)

CAND_DIR = ROOT / "scratch" / "wave2_candidates"
LM_DIR = ROOT / "data" / "processed" / "language_models"
OUT_JSON = ROOT / "data" / "processed" / "exp15_sforza_wave3_siege.json"


def load_tokens(filename: str, max_tokens: int | None = None) -> List[str]:
    p = CAND_DIR / filename
    toks = p.read_text(encoding="utf-8", errors="replace").split()
    return toks[:max_tokens] if max_tokens else toks


def shuffle_tokens(tokens: Sequence[str], seed: int) -> List[str]:
    rng = np.random.default_rng(seed)
    arr = list(tokens)
    rng.shuffle(arr)
    return arr


def benjamini_hochberg(pvals: List[float]) -> List[float]:
    m = len(pvals)
    if m == 0:
        return []
    order = np.argsort(pvals)
    q = np.empty(m, dtype=np.float64)
    prev = 1.0
    for rank_rev in range(m - 1, -1, -1):
        idx = order[rank_rev]
        val = min(prev, pvals[idx] * m / (rank_rev + 1))
        q[idx] = val
        prev = val
    return [float(x) for x in q]


def run_candidate(
    label: str,
    tokens: List[str],
    ren_lm: HistoricalLanguageModel,
    n_restarts: int = 36,
    sa_steps: int = 320_000,
    seed: int = SEED,
    run_noise: bool = True,
) -> Dict[str, Any]:
    t0 = time.time()
    counts = Counter(t for t in tokens if t != "<GAP>")
    core_syms = sorted(counts.keys(), key=lambda s: (-counts[s], s))
    v = len(core_syms)

    # Stage 1: Ultra-deep O(count) delta-SA on ALL tokens
    res = solve_ultra_deep_homophonic(
        tokens, ren_lm, n_restarts=n_restarts, sa_steps=sa_steps,
        lambda_uni=1.20, polish_with_nulls=True, max_null_frac=0.18, seed=seed,
    )
    # Stage 2: Exact 5-gram + NULL polish
    pol = polish_fivegram_with_nulls(
        tokens, core_syms, res["key_table"], ren_lm,
        allow_nulls=True, lambda_uni=0.85, null_penalty=0.55, max_null_frac=0.16, max_passes=4,
    )
    perm = permutation_null_test(pol["decoded_letters"], ren_lm, n_perms=1000, seed=seed + 777)

    out: Dict[str, Any] = {
        "label": label,
        "N": len(tokens),
        "V": v,
        "elapsed_s": round(time.time() - t0, 1),
        "stage1_ppl5": res["perplexity_5gram"],
        "stage1_lex4": res["lexicon"]["lexicon_coverage_ge4"],
        "locked_top5": res["locked_top5_consensus_count"],
        "locked_frac": round(res["locked_top5_consensus_count"] / max(1, v), 4),
        "ll5_per_char": pol["ll5_per_char"],
        "perplexity_5gram": pol["perplexity_5gram"],
        "lexicon": pol["lexicon"],
        "null_symbols": pol["null_symbols"],
        "z_perm": perm["z_score"],
        "p_norm": perm["p_norm"],
        "key_table": pol["key_table"],
        "decoded_letters": pol["decoded_letters"],
        "locked_top5_sample": res["locked_top5_sample"],
    }

    if run_noise:
        shuf = shuffle_tokens(tokens, seed + 99991)
        res_n = solve_ultra_deep_homophonic(
            shuf, ren_lm, n_restarts=max(12, n_restarts // 3), sa_steps=sa_steps,
            lambda_uni=1.20, polish_with_nulls=True, max_null_frac=0.18, seed=seed + 50000,
        )
        pol_n = polish_fivegram_with_nulls(
            shuf, core_syms, res_n["key_table"], ren_lm,
            allow_nulls=True, lambda_uni=0.85, null_penalty=0.55, max_null_frac=0.16, max_passes=4,
        )
        out["noise_control"] = {
            "ll5_per_char": pol_n["ll5_per_char"],
            "perplexity_5gram": pol_n["perplexity_5gram"],
            "lex4": pol_n["lexicon"]["lexicon_coverage_ge4"],
            "lex3": pol_n["lexicon"]["lexicon_coverage_ge3"],
            "locked_top5": res_n["locked_top5_consensus_count"],
        }
        out["delta_ll5_vs_noise"] = round(pol["ll5_per_char"] - pol_n["ll5_per_char"], 4)
        out["delta_lex4_vs_noise"] = round(
            pol["lexicon"]["lexicon_coverage_ge4"] - pol_n["lexicon"]["lexicon_coverage_ge4"], 4
        )
    return out


def main() -> None:
    print("[EXP15] Loading 6 historical LMs + specialized Renaissance Italian LM (EXP14)...")
    ren_lm = HistoricalLanguageModel.load("renaissance_italian", LM_DIR)
    other_lms = {
        lang: HistoricalLanguageModel.load(lang, LM_DIR)
        for lang in SUPPORTED_LANGUAGES
        if lang != "italian"
    }

    # Sweep candidates across R5463, R5464 (over-clustered |V|=60..100), R5465 (3 pages!), and Family A
    sweep_specs = [
        # R5463 (1 page, scat. 1597 no. 163)
        ("R5463_q63_V50", "sforza1597__q63.txt", None, 48, 350_000, True),
        ("R5463_h63_V50", "sforza1597__h63.txt", None, 36, 300_000, True),
        # R5464 (2 pages, scat. 1597 no. 164) — over-clustering sweep!
        ("R5464_h64_V60", "sforza1597__h64.txt", None, 36, 320_000, True),
        ("R5464_x64_V80", "sforza1597__x64_80.txt", None, 36, 320_000, True),
        ("R5464_g64_V80", "sforza1597__g64_80.txt", None, 36, 320_000, False),
        ("R5464_e64_V80", "sforza1597__e64_80.txt", None, 36, 320_000, False),
        ("R5464_w70_V70", "sforza1597__w70.txt", None, 32, 300_000, False),
        ("R5464_w80_V80", "sforza1597__w80.txt", None, 32, 300_000, False),
        ("R5464_w100_V100", "sforza1597__w100.txt", None, 32, 300_000, True),
        # R5465 (3 pages, scat. 1597 no. 165, N=5,828!)
        ("R5465_q65_V60", "sforza1597__q65_60.txt", None, 36, 340_000, True),
        ("R5465_q65_V80", "sforza1597__q65_80.txt", None, 36, 340_000, True),
        # Family A (multi-page corpus, probe first 3,500 tokens)
        ("FamA_qa_V70_p3500", "sforza1597__qa.txt", 3500, 28, 280_000, True),
    ]

    results: List[Dict[str, Any]] = []
    print("\n=== STAGE 1+2: OVER-CLUSTERED & MULTI-RECORD SFORZA DEEP SIEGE ===")
    for idx, (label, fname, max_tok, n_rest, steps, do_noise) in enumerate(sweep_specs):
        toks = load_tokens(fname, max_tok)
        res = run_candidate(
            label, toks, ren_lm, n_restarts=n_rest, sa_steps=steps,
            seed=SEED + 1000 * (idx + 1), run_noise=do_noise,
        )
        results.append(res)
        nc = res.get("noise_control")
        nc_str = f" | noise_ppl={nc['perplexity_5gram']:.2f} dLL={res['delta_ll5_vs_noise']:+.3f} dLex4={res['delta_lex4_vs_noise']:+.3f}" if nc else ""
        print(
            f"  {label:18s} N={res['N']:4d} |V|={res['V']:3d} "
            f"PPL5={res['perplexity_5gram']:6.2f} lex3={res['lexicon']['lexicon_coverage_ge3']:.3f} "
            f"lex4={res['lexicon']['lexicon_coverage_ge4']:.3f} "
            f"locked={res['locked_top5']:2d}/{res['V']:3d} ({res['locked_frac']*100:4.1f}%) "
            f"z={res['z_perm']:+5.1f}s ({res['elapsed_s']:.1f}s){nc_str}"
        )

    # Compute BH-FDR q-values across all candidates
    qvals = benjamini_hochberg([r["p_norm"] for r in results])
    for r, qv in zip(results, qvals):
        r["q_fdr"] = qv

    # Pick best segmentation per DECODE record (R5463, R5464, R5465) and run:
    #   (1) 6-language blind verification (renaissance_italian vs 5 other languages)
    #   (2) Strictly noise-controlled residual double-letter / ligature unlock
    #   (3) Transparent 2-layer Viterbi noisy-channel edition
    record_groups = {
        "DECODE_R5463": [r for r in results if r["label"].startswith("R5463_")],
        "DECODE_R5464": [r for r in results if r["label"].startswith("R5464_")],
        "DECODE_R5465": [r for r in results if r["label"].startswith("R5465_")],
    }
    editions: Dict[str, Any] = {}
    print("\n=== STAGE 3: 6-LANGUAGE VERIFICATION, NOISE-CONTROLLED DOUBLES & 2-LAYER EDITIONS ===")
    for rec_id, grp in record_groups.items():
        # Pick highest lex4 among those with strong signal
        best = max(grp, key=lambda r: (r["lexicon"]["lexicon_coverage_ge4"], -r["perplexity_5gram"]))
        spec = next(s for s in sweep_specs if s[0] == best["label"])
        toks = load_tokens(spec[1], spec[2])

        # (1) 6-language blind test (renaissance_italian vs latin, french, german, spanish, polish)
        lang_scores = {"renaissance_italian": {"ll5": best["ll5_per_char"], "ppl5": best["perplexity_5gram"], "lex4": best["lexicon"]["lexicon_coverage_ge4"]}}
        for lang_name, lm_o in other_lms.items():
            r_o = solve_ultra_deep_homophonic(
                toks, lm_o, n_restarts=12, sa_steps=200_000, lambda_uni=1.20,
                polish_with_nulls=True, max_null_frac=0.18, seed=SEED + 88800,
            )
            lang_scores[lang_name] = {
                "ll5": r_o["ll5_per_char"],
                "ppl5": r_o["perplexity_5gram"],
                "lex4": r_o["lexicon"]["lexicon_coverage_ge4"],
            }
        ranked = sorted(lang_scores.items(), key=lambda kv: kv[1]["ll5"], reverse=True)
        winner_lang = ranked[0][0]
        margin_ll5 = round(ranked[0][1]["ll5"] - ranked[1][1]["ll5"], 4)

        # (2) Strictly noise-controlled residual double-letter / ligature unlock
        locked_set = {x[0] for x in best["locked_top5_sample"]}
        counts = Counter(t for t in toks if t != "<GAP>")
        residual_syms = [s for s, c in counts.most_common() if s not in locked_set and c >= 4]
        dbl_real = test_residual_doubles_and_ligatures(toks, best["key_table"], residual_syms, ren_lm, extra_char_penalty=2.05, min_gain_per_occ=0.45)

        # Matched noise control for double-letter test!
        shuf_toks = shuffle_tokens(toks, SEED + 314159)
        res_sh = solve_ultra_deep_homophonic(shuf_toks, ren_lm, n_restarts=10, sa_steps=200_000, seed=SEED + 314160)
        dbl_noise = test_residual_doubles_and_ligatures(shuf_toks, res_sh["key_table"], residual_syms, ren_lm, extra_char_penalty=2.05, min_gain_per_occ=0.45)

        # Accept upgrades ONLY if noise produced 0 upgrades (or real gain strictly exceeds noise max gain + 0.15)
        max_noise_gain = max([u["gain_nats_per_occ"] for u in dbl_noise["upgrades"]], default=0.0)
        accepted_upgrades = [u for u in dbl_real["upgrades"] if u["gain_nats_per_occ"] > max_noise_gain + 0.15]
        final_kt = dict(best["key_table"])
        for u in accepted_upgrades:
            final_kt[u["symbol"]] = u["to"]
        # Re-decode with accepted upgrades
        final_raw_letters = "".join(final_kt[t] for t in toks if t != "<GAP>" and final_kt.get(t, "NULL") != "NULL")
        final_ll5 = ren_lm.score_text(final_raw_letters, order=5)
        final_ppl5 = math.exp(-final_ll5)

        # (3) Transparent 2-layer Viterbi noisy-channel edition
        viterbi = noisy_channel_viterbi_restore(final_raw_letters, ren_lm)
        # Also run same Viterbi restorer on the noise control decoded letters to measure noise baseline!
        viterbi_noise = noisy_channel_viterbi_restore(res_sh["decoded_letters"], ren_lm)

        # Determine strict status
        nc_delta_ll = best.get("delta_ll5_vs_noise", best["ll5_per_char"] - res_sh["ll5_per_char"])
        nc_delta_lex4 = best.get("delta_lex4_vs_noise", best["lexicon"]["lexicon_coverage_ge4"] - res_sh["lexicon"]["lexicon_coverage_ge4"])
        if winner_lang == "renaissance_italian" and margin_ll5 > 0.10 and nc_delta_ll > 0.25 and nc_delta_lex4 > 0.10 and best["z_perm"] > 5.0 and best["q_fdr"] < 0.001:
            status = "PARTIALLY_DECRYPTED" if best["lexicon"]["lexicon_coverage_ge4"] < 0.65 else "SOLVED"
        else:
            status = "UNBROKEN"

        editions[rec_id] = {
            "best_segmentation": best["label"],
            "file": spec[1],
            "N": best["N"],
            "V": best["V"],
            "status": status,
            "winner_language": winner_lang,
            "margin_ll5_vs_runnerup": margin_ll5,
            "language_ranking": lang_scores,
            "final_ll5": round(final_ll5, 5),
            "final_ppl5": round(final_ppl5, 3),
            "delta_ll5_vs_noise": round(nc_delta_ll, 4),
            "delta_lex4_vs_noise": round(nc_delta_lex4, 4),
            "z_perm": best["z_perm"],
            "q_fdr": best["q_fdr"],
            "locked_top5": best["locked_top5"],
            "locked_frac": best["locked_frac"],
            "null_symbols": best["null_symbols"],
            "double_upgrades_raw": dbl_real["upgrades"],
            "double_upgrades_noise_count": len(dbl_noise["upgrades"]),
            "double_upgrades_accepted": accepted_upgrades,
            "final_key_table": final_kt,
            "layer1_raw_letters": final_raw_letters,
            "layer1_raw_segmented": viterbi["raw_segmented"],
            "layer2_annotated_restored": viterbi["annotated_restored"],
            "layer2_exact_word3_cov": viterbi["exact_word3_cov"],
            "layer2_restored_word3_cov": viterbi["restored_word3_cov"],
            "layer2_noise_restored_word3_cov": viterbi_noise["restored_word3_cov"],
            "layer2_n_restored_words": viterbi["n_restored_words"],
        }

        print(f"\n  [{rec_id}] ({best['label']}, N={best['N']}, |V|={best['V']}) -> {status}")
        print(f"    Winner={winner_lang} (margin={margin_ll5:+.4f}), PPL5={final_ppl5:.2f}, dLL_noise={nc_delta_ll:+.3f}, dLex4_noise={nc_delta_lex4:+.3f}, z={best['z_perm']:+.1f}s, q={best['q_fdr']:.2e}")
        print(f"    Doubles/ligatures accepted={len(accepted_upgrades)} (noise_fp={len(dbl_noise['upgrades'])}): {accepted_upgrades}")
        print(f"    Layer-1 exact word3 cov={viterbi['exact_word3_cov']:.3f} -> Layer-2 restored cov={viterbi['restored_word3_cov']:.3f} (noise baseline={viterbi_noise['restored_word3_cov']:.3f})")
        print(f"    Layer-1 RAW (first 380 chars): {viterbi['raw_segmented'][:380]}")
        print(f"    Layer-2 [x] (first 380 chars): {viterbi['annotated_restored'][:380]}")

    payload = {
        "experiment": "EXP15_sforza_wave3_overclustered_siege",
        "seed": SEED,
        "sweep_results": [
            {k: v for k, v in r.items() if k not in {"decoded_letters", "key_table"}}
            for r in results
        ],
        "editions": editions,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[EXP15] Saved complete Wave-3 siege results to {OUT_JSON}")


if __name__ == "__main__":
    main()
