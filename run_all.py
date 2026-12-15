"""Master reproducible pipeline runner for historical-cipher-decipherment-lab (EXP00-EXP08).

Usage:
  python run_all.py          # Full end-to-end reproduction (~10 min on single CPU)
  python run_all.py --fast   # Fast validation (EXP00, EXP01, EXP02, EXP05, EXP07, EXP08; <30s)
"""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent

ALL_EXPERIMENTS = [
    ("exp00_research_and_target_catalog", True),
    ("exp01_cipher_forensics_and_classification", True),
    ("exp02_historical_language_models", True),
    ("exp03_solver_engine_and_blind_benchmark", False),
    ("exp04_homophone_null_and_nomenclator_stress_test", False),
    ("exp05_key_matching_and_archive_cross_check", True),
    ("exp06_attack_unsolved_archival_ciphers", False),
    ("exp07_cli_tool_and_test_suite", True),
    ("exp08_visual_plates_monochrome_pdf_and_github", True),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Run historical-cipher-decipherment-lab EXP00-EXP08.")
    parser.add_argument("--fast", action="store_true", help="Skip long SA sweeps (EXP03/04/06) and verify frozen pipeline + tests + plates/PDF.")
    args = parser.parse_args()

    t0 = time.perf_counter()
    for name, in_fast in ALL_EXPERIMENTS:
        if args.fast and not in_fast:
            print(f"[SKIP --fast] {name}")
            continue
        script = ROOT / "experiments" / name / "run.py"
        print(f"\n==================== {name} ====================")
        ts = time.perf_counter()
        proc = subprocess.run([sys.executable, "-u", str(script)], cwd=str(ROOT))
        if proc.returncode != 0:
            print(f"FAILED: {name} (exit code {proc.returncode})", file=sys.stderr)
            return proc.returncode
        print(f"[OK] {name} finished in {time.perf_counter() - ts:.1f}s")

    print(f"\nALL REQUESTED EXPERIMENTS SUCCEEDED in {time.perf_counter() - t0:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
