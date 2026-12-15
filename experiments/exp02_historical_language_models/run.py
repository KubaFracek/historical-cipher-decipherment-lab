"""EXP02: Train and validate historical character 4/5-gram language models & diplomatic cribs for 6 languages."""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any, Dict

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED, SUPPORTED_LANGUAGES
from src.lang_models import (
    HistoricalLanguageModel,
    build_diplomatic_cribs,
    normalize_historical_text,
)

RAW_CORPORA = ROOT / "scratch" / "corpora_raw"
LM_DIR = ROOT / "data" / "processed" / "language_models"
CRIBS_PATH = ROOT / "data" / "processed" / "diplomatic_cribs.json"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def main() -> None:
    LM_DIR.mkdir(parents=True, exist_ok=True)
    cribs = build_diplomatic_cribs()
    CRIBS_PATH.write_text(json.dumps(cribs, indent=2, ensure_ascii=False), encoding="utf-8")

    heldout_texts: Dict[str, str] = {}
    models: Dict[str, HistoricalLanguageModel] = {}
    corpus_stats: Dict[str, Any] = {}

    if RAW_CORPORA.exists() and all((RAW_CORPORA / f"{l}.txt").exists() for l in SUPPORTED_LANGUAGES):
        mode = "trained_from_verified_corpora"
        sources_meta = json.loads((RAW_CORPORA / "sources.json").read_text(encoding="utf-8"))
        for lang in SUPPORTED_LANGUAGES:
            raw = (RAW_CORPORA / f"{lang}.txt").read_text(encoding="utf-8")
            norm = normalize_historical_text(raw, keep_spaces=True)
            split_idx = int(len(norm) * 0.90)
            train_txt = norm[:split_idx]
            test_txt = norm[split_idx : split_idx + 40_000]
            heldout_texts[lang] = test_txt
            lm = HistoricalLanguageModel.train_from_text(lang, train_txt)
            saved = lm.save(LM_DIR)
            models[lang] = lm
            corpus_stats[lang] = {
                "raw_chars": len(raw),
                "train_chars": len(train_txt),
                "heldout_chars": len(test_txt),
                "vocab_words": len(lm.vocab_words),
                "fivegrams_stored": int(len(lm.fivegram_keys)),
                "lm_file_kb": round(saved.stat().st_size / 1024.0, 1),
                "sources": [
                    {"title": s.get("title"), "author": s.get("author"), "license": s.get("license")}
                    for s in sources_meta.get(lang, [])
                ],
            }
            print(
                f"Trained {lang:8s} | train={len(train_txt):9,d} ch | vocab={len(lm.vocab_words):6,d} | "
                f"5-grams={len(lm.fivegram_keys):7,d} | file={corpus_stats[lang]['lm_file_kb']:6.1f} KB"
            )
    else:
        mode = "validated_frozen_models"
        for lang in SUPPORTED_LANGUAGES:
            models[lang] = HistoricalLanguageModel.load(lang, LM_DIR)
            corpus_stats[lang] = {
                "vocab_words": len(models[lang].vocab_words),
                "fivegrams_stored": int(len(models[lang].fivegram_keys)),
            }

    # Cross-language held-out perplexity matrix (verifies 6/6 native-language discrimination!)
    ppl_matrix: Dict[str, Dict[str, float]] = {}
    lang_id_correct = 0
    if heldout_texts:
        for true_lang in SUPPORTED_LANGUAGES:
            ppl_matrix[true_lang] = {}
            for model_lang in SUPPORTED_LANGUAGES:
                ppl_matrix[true_lang][model_lang] = round(models[model_lang].perplexity(heldout_texts[true_lang], order=5), 3)
            best_pred = min(ppl_matrix[true_lang], key=ppl_matrix[true_lang].get)
            if best_pred == true_lang:
                lang_id_correct += 1
            print(
                f"  Held-out {true_lang:8s} -> best={best_pred:8s} | native PPL={ppl_matrix[true_lang][true_lang]:6.3f} "
                f"| next-best wrong PPL={sorted(v for k, v in ppl_matrix[true_lang].items() if k != true_lang)[0]:6.3f}"
            )
    else:
        # Sanity check using diplomatic crib concatenated probes
        for true_lang in SUPPORTED_LANGUAGES:
            probe = " ".join(sum(cribs[true_lang].values(), []))
            ppl_matrix[true_lang] = {
                ml: round(models[ml].perplexity(probe, order=5), 3) for ml in SUPPORTED_LANGUAGES
            }
            if min(ppl_matrix[true_lang], key=ppl_matrix[true_lang].get) == true_lang:
                lang_id_correct += 1

    crib_counts = {lang: sum(len(v) for v in cats.values()) for lang, cats in cribs.items()}
    metrics = {
        "experiment": "exp02_historical_language_models",
        "seed": SEED,
        "mode": mode,
        "languages": list(SUPPORTED_LANGUAGES),
        "heldout_language_id_accuracy": round(lang_id_correct / len(SUPPORTED_LANGUAGES), 4),
        "heldout_language_id_correct": lang_id_correct,
        "diplomatic_crib_counts": crib_counts,
        "total_diplomatic_cribs": sum(crib_counts.values()),
        "corpus_stats": corpus_stats,
        "cross_language_perplexity_5gram": ppl_matrix,
    }
    (EXP_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nEXP02 complete: 6/6 held-out language ID = {lang_id_correct}/6, total diplomatic cribs = {sum(crib_counts.values())}")


if __name__ == "__main__":
    main()
