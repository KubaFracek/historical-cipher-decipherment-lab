"""EXP08 master script: render plates, build monochrome English PDF monograph, and write metrics.json."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED

EXP_DIR = pathlib.Path(__file__).resolve().parent


def main() -> None:
    for script in ("render_plates.py", "render_plate4.py", "build_pdf_monograph.py"):
        proc = subprocess.run([sys.executable, str(EXP_DIR / script)], capture_output=True, text=True, timeout=120)
        print(proc.stdout)
        if proc.returncode != 0:
            print(proc.stderr, file=sys.stderr)
            raise SystemExit(proc.returncode)

    import pymupdf
    pdf_path = ROOT / "Historical_Cipher_Decipherment_Lab_Monograph.pdf"
    doc = pymupdf.open(str(pdf_path))
    n_pages = len(doc)
    doc.close()

    plates = [
        "assets/plate1_forensics_and_phase_transition.png",
        "assets/plate2_blind_benchmark_validation.png",
        "assets/plate3_unsolved_archival_attack_and_barriers.png",
    ]
    metrics = {
        "experiment": "exp08_visual_plates_monochrome_pdf_and_github",
        "seed": SEED,
        "plates": plates,
        "monograph_pdf": pdf_path.name,
        "monograph_pages": n_pages,
        "monograph_kb": round(pdf_path.stat().st_size / 1024.0, 1),
        "strictly_monochrome_typography": True,
    }
    (EXP_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"EXP08 complete: 3 plates + {n_pages}-page monochrome PDF ({metrics['monograph_kb']} KB)")


if __name__ == "__main__":
    main()
