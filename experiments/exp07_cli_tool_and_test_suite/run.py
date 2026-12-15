"""EXP07: Verify CLI tool end-to-end and run the full 28-test unit test suite."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED

EXP_DIR = pathlib.Path(__file__).resolve().parent


def main() -> None:
    t0 = time.perf_counter()

    # 1. Smoke-test CLI on an unsolved target (--analyze --verify-nulls)
    cli_cmd = [
        sys.executable,
        str(ROOT / "src" / "cipher_lab.py"),
        "--analyze",
        "--verify-nulls",
        "--target-id",
        "unsolved_nevers1595_fr",
    ]
    cli_proc = subprocess.run(cli_cmd, capture_output=True, text=True, timeout=30)
    assert cli_proc.returncode == 0, f"CLI smoke test failed: {cli_proc.stderr}"

    # 2. Run full unittest suite
    ut_cmd = [sys.executable, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"]
    ut_proc = subprocess.run(ut_cmd, capture_output=True, text=True, timeout=180)
    combined = ut_proc.stdout + "\n" + ut_proc.stderr
    print(combined)
    assert ut_proc.returncode == 0, "Unit test suite failed!"

    # Parse test count from unittest output ("Ran N tests")
    n_tests = 0
    for line in combined.splitlines():
        if line.startswith("Ran ") and " test" in line:
            n_tests = int(line.split()[1])

    metrics = {
        "experiment": "exp07_cli_tool_and_test_suite",
        "seed": SEED,
        "cli_smoke_test_passed": True,
        "unittest_passed": True,
        "unittest_count": n_tests,
        "runtime_sec": round(time.perf_counter() - t0, 2),
    }
    (EXP_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"EXP07 complete: {n_tests} unit tests PASSED + CLI verified in {metrics['runtime_sec']}s")


if __name__ == "__main__":
    main()
