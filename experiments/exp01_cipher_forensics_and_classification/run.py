"""EXP01: Statistical forensics, null/nomenclator detection, and cipher-type classification."""

from __future__ import annotations

import json
import pathlib
import sys
from collections import Counter
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED
from src.forensics import analyze_ciphertext

DATA_DIR = ROOT / "data" / "processed"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def map_coarse_gt(ctype: str) -> str:
    if ctype == "monoalphabetic":
        return "monoalphabetic"
    if ctype in ("homophonic", "homophonic_with_nulls"):
        return "homophonic"
    if ctype == "nomenclator":
        return "nomenclator"
    return "polyalphabetic_or_transposition"


def main() -> None:
    benchmarks = json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]
    unsolved = json.loads((DATA_DIR / "unsolved_targets.json").read_text(encoding="utf-8"))["ciphers"]

    bench_profiles: List[Dict[str, Any]] = []
    correct = 0
    for b in benchmarks:
        prof = analyze_ciphertext(b["tokens"], cipher_id=b["id"])
        gt_coarse = map_coarse_gt(b["cipher_type"])
        prof["true_cipher_type"] = b["cipher_type"]
        prof["true_coarse_class"] = gt_coarse
        prof["language"] = b["language"]
        prof["correct_classification"] = (prof["predicted_class"] == gt_coarse)
        if prof["correct_classification"]:
            correct += 1
        # Evaluate null detector precision/recall if ground truth has explicit null symbols
        gt_nulls = set(b.get("ground_truth", {}).get("null_symbols") or [])
        pred_nulls = {c["symbol"] for c in prof["candidate_nulls"]}
        if gt_nulls:
            hits = gt_nulls & pred_nulls
            prof["null_eval"] = {
                "gt_null_count": len(gt_nulls),
                "pred_null_count": len(pred_nulls),
                "hits": sorted(hits),
                "recall": round(len(hits) / len(gt_nulls), 3),
            }
        bench_profiles.append(prof)

    unsolved_profiles: List[Dict[str, Any]] = []
    for u in unsolved:
        prof = analyze_ciphertext(u["tokens"], cipher_id=u["id"])
        prof["year"] = u["year"]
        prof["region"] = u["region"]
        prof["status_2026"] = u["verified_status_2026"]
        prof["suspected_languages"] = u["suspected_languages"]
        unsolved_profiles.append(prof)

    accuracy = correct / len(benchmarks) if benchmarks else 0.0
    out = {
        "experiment": "exp01_cipher_forensics_and_classification",
        "seed": SEED,
        "benchmark_classification_accuracy": round(accuracy, 4),
        "benchmark_correct": correct,
        "benchmark_total": len(benchmarks),
        "unsolved_predicted_class_counts": dict(Counter(p["predicted_class"] for p in unsolved_profiles)),
        "benchmarks": bench_profiles,
        "unsolved_targets": unsolved_profiles,
    }
    (DATA_DIR / "exp01_forensic_profiles.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    (EXP_DIR / "metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"EXP01 Forensic Classification | Benchmark accuracy: {correct}/{len(benchmarks)} ({100*accuracy:.1f}%)")
    print("\n--- BENCHMARKS ---")
    for p in bench_profiles:
        mark = "OK  " if p["correct_classification"] else "MISS"
        print(
            f"  [{mark}] {p['id']:26s} | N={p['n_tokens']:4d} | |V|={p['vocab_size']:3d} | "
            f"IoC={p['ioc']:.4f} | H1={p['h1_entropy']:.2f} | Hc={p['h_cond_entropy']:.2f} | "
            f"pR={p['periodic_ioc_ratio']:.2f}(k={p['best_period']:2d}) | true={p['true_coarse_class']:14s} -> pred={p['predicted_class']}"
        )
    print("\n--- UNSOLVED ARCHIVAL TARGETS ---")
    for p in unsolved_profiles:
        print(
            f"  [{p['status_2026'][:4]}] {p['id']:28s} | N={p['n_tokens']:4d} | |V|={p['vocab_size']:3d} | "
            f"IoC={p['ioc']:.4f} | H1={p['h1_entropy']:.2f} | Hc={p['h_cond_entropy']:.2f} | "
            f"pR={p['periodic_ioc_ratio']:.2f}(k={p['best_period']:2d}) | core={p['nomenclator_split']['core_symbol_count']:2d} | pred={p['predicted_class']}"
        )


if __name__ == "__main__":
    main()
