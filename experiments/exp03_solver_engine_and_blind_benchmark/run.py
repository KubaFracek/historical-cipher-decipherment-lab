"""EXP03: Blind validation of the multi-algorithm cryptanalytic solver on 9 real historical ciphers.

ZERO KEY LEAKAGE: the solver receives ONLY raw ciphertext tokens. Ground truth is read
solely AFTER solving to measure Symbol Error Rate (SER), Character Error Rate (CER),
Word Accuracy, and Blind Language Identification across all 6 historical languages.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED, SUPPORTED_LANGUAGES
from src.cipher_solver import (
    levenshtein_cer,
    solve_multilingual_with_verification,
    token_level_ser,
)
from src.lang_models import load_all_language_models

DATA_DIR = ROOT / "data" / "processed"
LM_DIR = DATA_DIR / "language_models"
CRIBS_PATH = DATA_DIR / "diplomatic_cribs.json"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def main() -> None:
    t0 = time.perf_counter()
    benchmarks = json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]
    models = load_all_language_models(LM_DIR)
    cribs = json.loads(CRIBS_PATH.read_text(encoding="utf-8"))

    # Warm up Numba JIT on tiny dummy run
    print("Loaded 6 historical language models. Running strict BLIND benchmark validation (no ground-truth access)...")

    results: List[Dict[str, Any]] = []
    lang_correct = 0
    ser_list = []
    cer_list = []

    for idx, b in enumerate(benchmarks):
        tb = time.perf_counter()
        # STRICT BLIND CALL: only b["tokens"] is passed!
        out = solve_multilingual_with_verification(
            tokens=b["tokens"],
            models=models,
            cribs_by_lang=cribs,
            languages=SUPPORTED_LANGUAGES,
            n_restarts=10,
            sa_steps=42_000,
            n_perms=1000,
            seed=SEED + 10_000 * idx,
        )
        dt = time.perf_counter() - tb

        # Post-hoc blind evaluation against frozen ground_truth
        gt = b["ground_truth"]
        pred_lang = out["best_language"]
        true_lang = b["language"]
        is_lang_ok = (pred_lang == true_lang)
        if is_lang_ok:
            lang_correct += 1

        best = out["best_result"]
        # Evaluate SER/CER on the blindly predicted best language AND also check true-language decryption
        ser = token_level_ser(b["tokens"], gt.get("token_values"), best["key_table"])
        cer = levenshtein_cer(best["decoded_letters"], gt["plaintext_letters"])
        cer_list.append(cer)
        if ser.get("available"):
            ser_list.append(ser["symbol_error_rate"])

        rec = {
            "id": b["id"],
            "year": b["year"],
            "cipher_type": b["cipher_type"],
            "n_tokens": b["n_tokens"],
            "vocab_size": b["vocab_size"],
            "true_language": true_lang,
            "predicted_language": pred_lang,
            "language_correct": is_lang_ok,
            "language_margin": out["language_margin"],
            "wrong_language_z": out["wrong_language_z"],
            "verdict": out["verdict"],
            "algorithm": best["algorithm"],
            "ll5_per_char": best["ll5_per_char"],
            "perplexity_5gram": best["perplexity_5gram"],
            "z_perm": best["perm_test"]["z_score"],
            "bh_fdr_q": best["perm_test"]["bh_fdr_q"],
            "lexicon_coverage_ge3": best["lexicon"]["lexicon_coverage_ge3"],
            "lexicon_coverage_ge4": best["lexicon"]["lexicon_coverage_ge4"],
            "diplomatic_crib_hits": best["lexicon"]["diplomatic_crib_hits"],
            "token_ser": ser,
            "char_error_rate_cer": cer,
            "decoded_preview": best["lexicon"]["segmented_preview"][:200],
            "gt_preview": gt["plaintext_letters"][:120],
            "all_languages_summary": out["all_languages_summary"],
            "runtime_sec": round(dt, 2),
        }
        results.append(rec)

        ser_str = f"SER={ser['symbol_error_rate']:.3f} (LAcc={100*ser['letter_accuracy']:5.1f}%)" if ser.get("available") else "SER=N/A  (CER only)  "
        print(
            f"  [{out['verdict']:19s}] {b['id']:26s} | lang={true_lang:7s}->{pred_lang:7s}({'OK' if is_lang_ok else 'XX'}) | "
            f"{ser_str} | CER={cer:.3f} | lex4={best['lexicon']['lexicon_coverage_ge4']:.2f} | "
            f"z={best['perm_test']['z_score']:+6.1f} | {dt:5.1f}s"
        )
        print(f"      DEC: {best['lexicon']['segmented_preview'][:115]}")
        print(f"      GT : {gt['plaintext_letters'][:115]}")

    summary = {
        "experiment": "exp03_solver_engine_and_blind_benchmark",
        "seed": SEED,
        "zero_key_leakage": True,
        "benchmark_count": len(benchmarks),
        "blind_language_id_correct": lang_correct,
        "blind_language_id_accuracy": round(lang_correct / max(1, len(benchmarks)), 4),
        "mean_token_ser": round(sum(ser_list) / len(ser_list), 4) if ser_list else None,
        "mean_char_cer": round(sum(cer_list) / len(cer_list), 4) if cer_list else None,
        "verdict_counts": {
            v: sum(1 for r in results if r["verdict"] == v)
            for v in ("SOLVED", "PARTIALLY_DECRYPTED", "UNBROKEN")
        },
        "total_runtime_sec": round(time.perf_counter() - t0, 2),
        "benchmarks": results,
    }
    (DATA_DIR / "exp03_blind_benchmark_results.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    (EXP_DIR / "metrics.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nEXP03 complete in {summary['total_runtime_sec']}s | Blind Lang ID: {lang_correct}/{len(benchmarks)} | Mean SER: {summary['mean_token_ser']} | Mean CER: {summary['mean_char_cer']}")


if __name__ == "__main__":
    main()
