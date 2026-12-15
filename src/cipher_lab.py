"""Deterministic CLI for historical archival cipher forensics, blind cryptanalysis, and null verification.

Usage examples:
  python src/cipher_lab.py --analyze --input-text "72 70 90 25 ..."
  python src/cipher_lab.py --solve --benchmark-id bench_esp318no95_1497_es
  python src/cipher_lab.py --solve --target-id unsolved_nevers1595_fr --verify-nulls
  python src/cipher_lab.py --solve --input-file path/to/cipher.txt --restarts 10 --steps 40000
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED, SUPPORTED_LANGUAGES
from src.cipher_solver import solve_multilingual_with_verification
from src.forensics import analyze_ciphertext
from src.lang_models import load_all_language_models

DATA_DIR = ROOT / "data" / "processed"
LM_DIR = DATA_DIR / "language_models"
CRIBS_PATH = DATA_DIR / "diplomatic_cribs.json"


def tokenize_input_text(raw: str) -> List[str]:
    """Tokenize space/semicolon-separated cipher tokens or continuous single-char stream."""
    lines = [l.strip() for l in raw.splitlines() if l.strip() and not l.strip().startswith("#")]
    joined = " ".join(lines)
    if ";" in joined:
        toks = [t.strip() for t in joined.replace(";", " ").split() if t.strip()]
    else:
        parts = joined.split()
        # If very few long alphabetic strings (no spaces between symbols), split into characters
        if parts and all(len(p) >= 20 for p in parts):
            toks = [ch for p in parts for ch in p if not ch.isspace()]
        else:
            toks = parts
    return toks


def load_tokens_from_args(args: argparse.Namespace) -> tuple[str, List[str]]:
    if args.benchmark_id:
        data = json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]
        for c in data:
            if c["id"] == args.benchmark_id:
                return c["id"], c["tokens"]
        raise SystemExit(f"Benchmark ID not found: {args.benchmark_id}")
    if args.target_id:
        data = json.loads((DATA_DIR / "unsolved_targets.json").read_text(encoding="utf-8"))["ciphers"]
        for c in data:
            if c["id"] == args.target_id:
                return c["id"], c["tokens"]
        raise SystemExit(f"Unsolved target ID not found: {args.target_id}")
    if args.input_file:
        p = pathlib.Path(args.input_file)
        return p.stem, tokenize_input_text(p.read_text(encoding="utf-8", errors="replace"))
    if args.input_text:
        return "cli_input", tokenize_input_text(args.input_text)
    raise SystemExit("Provide one of: --benchmark-id, --target-id, --input-file, or --input-text")


def format_key_table(key_table: Dict[str, str], max_cols: int = 8) -> str:
    items = [f"{k}->{v}" for k, v in sorted(key_table.items()) if not v.startswith("[CODE-")]
    lines = []
    for i in range(0, len(items), max_cols):
        lines.append("  " + "  |  ".join(f"{x:10s}" for x in items[i : i + max_cols]))
    code_cnt = sum(1 for v in key_table.values() if v.startswith("[CODE-"))
    if code_cnt:
        lines.append(f"  (+ {code_cnt} isolated nomenclator groups preserved as [CODE-XXX])")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="cipher_lab",
        description="Historical Cipher Decipherment Lab CLI: forensic profiling, blind multi-language cryptanalysis, and null verification.",
    )
    p.add_argument("--analyze", action="store_true", help="Compute full forensic statistical profile and classify cipher type.")
    p.add_argument("--solve", action="store_true", help="Run blind multi-language cryptanalysis + 1,000-permutation BH-FDR gate.")
    p.add_argument("--verify-nulls", action="store_true", help="Include strict forensic null-symbol verification report.")
    p.add_argument("--benchmark-id", type=str, help="Load ciphertext by ID from data/processed/benchmarks.json (blind: no ground truth used).")
    p.add_argument("--target-id", type=str, help="Load ciphertext by ID from data/processed/unsolved_targets.json.")
    p.add_argument("--input-file", type=str, help="Path to plaintext ciphertext transcription file.")
    p.add_argument("--input-text", type=str, help="Inline ciphertext tokens string.")
    p.add_argument("--languages", type=str, default=",".join(SUPPORTED_LANGUAGES), help="Comma-separated candidate languages.")
    p.add_argument("--restarts", type=int, default=10, help="Number of SA/EM restarts per language (default: 10).")
    p.add_argument("--steps", type=int, default=40000, help="SA iterations per restart (default: 40000).")
    p.add_argument("--perms", type=int, default=1000, help="Number of permutation null trials (default: 1000).")
    p.add_argument("--seed", type=int, default=SEED, help=f"Deterministic random seed (default: {SEED}).")
    p.add_argument("--json-out", type=str, help="Optional path to write full JSON output.")
    return p


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not (args.analyze or args.solve or args.verify_nulls):
        args.analyze = True

    cid, tokens = load_tokens_from_args(args)
    if not tokens:
        raise SystemExit("Error: empty ciphertext token stream.")

    output: Dict[str, Any] = {"cipher_id": cid, "seed": args.seed, "n_tokens": len(tokens)}
    forensic = analyze_ciphertext(tokens, cipher_id=cid)
    output["forensics"] = forensic

    if args.analyze or args.verify_nulls:
        print(f"=== FORENSIC PROFILE: {cid} ===")
        print(
            f"  Tokens N={forensic['n_tokens']} | Vocab |V|={forensic['vocab_size']} (|V|/26={forensic['v_over_26']}) | "
            f"IoC={forensic['ioc']:.5f} | H1={forensic['h1_entropy']:.3f} bits | H_cond={forensic['h_cond_entropy']:.3f} bits"
        )
        print(
            f"  Periodic IoC max ratio={forensic['periodic_ioc_ratio']:.3f} (k={forensic['best_period']}) | "
            f"Predicted class={forensic['predicted_class']}"
        )
        print(f"  Rationale: {forensic['classification_rationale']}")
        if args.verify_nulls:
            cands = forensic["candidate_nulls"]
            print(f"  Forensic candidate nulls ({len(cands)}):")
            for c in cands[:8]:
                print(
                    f"    sym={c['symbol']:8s} | cnt={c['count']:4d} | ctxH={c['norm_ctx_entropy']:.3f} | "
                    f"uniq={c['neighbor_uniqueness']:.3f} | dbl={c['double_rate']:.3f} | null_z={c['null_z']:+.2f}"
                )

    if args.solve:
        langs = [l.strip().lower() for l in args.languages.split(",") if l.strip()]
        models = load_all_language_models(LM_DIR)
        cribs = json.loads(CRIBS_PATH.read_text(encoding="utf-8"))
        res = solve_multilingual_with_verification(
            tokens=tokens,
            models=models,
            cribs_by_lang=cribs,
            languages=langs,
            n_restarts=args.restarts,
            sa_steps=args.steps,
            n_perms=args.perms,
            seed=args.seed,
        )
        output["solution"] = res
        best = res["best_result"]
        print(f"\n=== BLIND CRYPTANALYSIS EDITION: {cid} ===")
        print(
            f"  Verdict: {res['verdict']} | Best language: {res['best_language']} "
            f"(margin={res['language_margin']:+.4f} vs {res['second_language']}, wrong-lang z={res['wrong_language_z']:+.2f})"
        )
        print(
            f"  Algorithm: {best['algorithm']} | 5-gram PPL={best['perplexity_5gram']:.3f} | "
            f"z_perm={best['perm_test']['z_score']:+.2f} | BH-FDR q={best['perm_test']['bh_fdr_q']:.3e}"
        )
        print(
            f"  Lexicon coverage (>=3 / >=4 chars): {100*best['lexicon']['lexicon_coverage_ge3']:.1f}% / "
            f"{100*best['lexicon']['lexicon_coverage_ge4']:.1f}% | Diplomatic cribs: {best['lexicon']['diplomatic_crib_hits'][:10]}"
        )
        print(f"\n  Segmented edition preview:\n    {best['lexicon']['segmented_preview']}")
        if best["nomenclator_isolated_count"] > 0:
            print(f"\n  Annotated [CODE-XXX] edition preview:\n    {best['decoded_annotated_preview']}")
        print(f"\n  Recovered symbol -> value key table:\n{format_key_table(best['key_table'])}")
        if args.verify_nulls:
            print(f"\n  Solver-assigned NULL symbols: {best['detected_null_symbols']}")

    if args.json_out:
        out_path = pathlib.Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nWrote JSON report to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
