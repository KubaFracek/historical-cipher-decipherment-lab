"""EXP14: Build a specialized 15th-16th century Renaissance & Chancery Italian LM from Italian Wikisource."""

from __future__ import annotations

import html
import json
import pathlib
import re
import sys
import time
from typing import Dict, List

import numpy as np
import requests

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.lang_models import HistoricalLanguageModel, normalize_historical_text

HEADERS = {
    "User-Agent": "HistoricalCipherLab/1.0 (https://github.com/KubaFracek/historical-cipher-decipherment-lab; academic research)"
}
WS_API = "https://it.wikisource.org/w/api.php"
CACHE_DIR = ROOT / "scratch" / "corpora_renaissance_it"
LM_DIR = ROOT / "data" / "processed" / "language_models"
OUT_JSON = ROOT / "data" / "processed" / "exp14_renaissance_italian_lm.json"


def list_subpages(prefix: str, limit: int = 120) -> List[str]:
    params = {
        "action": "query",
        "list": "allpages",
        "apprefix": prefix,
        "aplimit": min(limit, 500),
        "format": "json",
    }
    r = requests.get(WS_API, params=params, headers=HEADERS, timeout=20)
    r.raise_for_status()
    return [p["title"] for p in r.json().get("query", {}).get("allpages", [])][:limit]


def html_to_clean_prose(raw_html: str) -> str:
    # Remove script/style/table/sup(footnote markers)/navigation headers
    s = re.sub(r"<(script|style|table|sup|noscript)[^>]*>.*?</\1>", " ", raw_html, flags=re.S | re.I)
    s = re.sub(r"<div[^>]*class=\"[^\"]*(?:ws-noexport|noprint|mw-editsection|intestazione|navigation|toc|catlinks)[^\"]*\"[^>]*>.*?</div>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<span[^>]*class=\"[^\"]*(?:pagenum|mw-editsection|numero_pagina)[^\"]*\"[^>]*>.*?</span>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def fetch_rendered_pages(titles: List[str], max_pages: int = 40) -> Dict[str, str]:
    out: Dict[str, str] = {}
    for title in titles[:max_pages]:
        try:
            r = requests.get(
                WS_API,
                params={"action": "parse", "page": title, "prop": "text", "disabletoc": 1, "format": "json"},
                headers=HEADERS,
                timeout=25,
            )
            if r.status_code != 200:
                continue
            pdata = r.json().get("parse", {})
            raw_html = pdata.get("text", {}).get("*", "")
            if not raw_html:
                continue
            txt = html_to_clean_prose(raw_html)
            if len(txt) > 600:
                out[title] = txt
        except Exception:
            continue
        time.sleep(0.08)
    return out


def verify_italian_purity(text: str) -> Dict[str, float]:
    words = normalize_historical_text(text, keep_spaces=True).split()
    n = max(1, len(words))
    it_sw = {"che", "non", "per", "con", "del", "della", "sono", "come", "nel", "gli", "loro", "quale", "questo", "questa"}
    en_sw = {"the", "and", "that", "with", "this", "from", "have", "were", "their", "which", "would"}
    it_hits = sum(1 for w in words if w in it_sw)
    en_hits = sum(1 for w in words if w in en_sw)
    return {"words": len(words), "it_stop_rate": it_hits / n, "en_stop_rate": en_hits / n}


def main() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    corpus_cache = CACHE_DIR / "renaissance_italian_corpus_v2.txt"
    meta_cache = CACHE_DIR / "renaissance_italian_sources_v2.json"

    if corpus_cache.exists() and meta_cache.exists():
        print("[EXP14] Loading cached v2 Renaissance Italian Wikisource corpus...")
        full_text = corpus_cache.read_text(encoding="utf-8")
        source_stats = json.loads(meta_cache.read_text(encoding="utf-8"))
    else:
        print("[EXP14] Fetching authentic 15th-16th c. Renaissance Italian prose (action=parse)...")
        collections = [
            ("Machiavelli_Lettere", "Lettere (Machiavelli)/", 55),
            ("Machiavelli_Il_Principe", "Il Principe/", 28),
            ("Machiavelli_Istorie_Fiorentine", "Istorie fiorentine/", 24),
            ("Machiavelli_Discorsi", "Discorsi sopra la prima Deca di Tito Livio/", 45),
            ("Guicciardini_Storia_d_Italia", "Storia d'Italia/", 16),
            ("Castiglione_Cortegiano", "Il libro del Cortegiano/", 10),
        ]
        all_parts: List[str] = []
        source_stats: List[Dict] = []

        for cname, prefix, lim in collections:
            titles = list_subpages(prefix, limit=lim * 3)
            # Filter out meta/index/note subpages; prefer chapter/book/letter pages
            titles = [
                t for t in titles
                if not any(bad in t.lower() for bad in ["indice", "note", "prefazione", "catalogo", "sommario", "bibliografia", "dedica", "privilegio", "frontespizio"])
            ]
            # For Storia d'Italia / Istorie fiorentine / Cortegiano pick top-level Libro pages first if few
            if cname == "Guicciardini_Storia_d_Italia":
                books = [t for t in titles if re.match(r"^Storia d'Italia/Libro [IVX]+$", t)]
                if books:
                    titles = books
            elif cname == "Machiavelli_Istorie_Fiorentine":
                books = [t for t in titles if re.match(r"^Istorie fiorentine/Libro ", t)]
                if books:
                    titles = books
            elif cname == "Castiglione_Cortegiano":
                books = [t for t in titles if "Libro" in t]
                if books:
                    titles = books

            pages = fetch_rendered_pages(titles, max_pages=lim)
            joined = "\n".join(pages.values())
            purity = verify_italian_purity(joined)
            print(f"  {cname:32s}: pages={len(pages):3d} chars={len(joined):8,d} it_sw={purity['it_stop_rate']:.4f} en_sw={purity['en_stop_rate']:.5f}")
            if len(joined) > 5000 and purity["it_stop_rate"] >= 0.04 and purity["en_stop_rate"] < 0.005:
                all_parts.append(joined)
                source_stats.append({
                    "collection": cname,
                    "source": f"it.wikisource.org ({prefix})",
                    "license": "Public Domain (15th-16th c. Italian works; Wikisource CC-BY-SA 4.0)",
                    "pages": len(pages),
                    "chars": len(joined),
                    "purity": purity,
                })

        full_text = "\n\n".join(all_parts)
        corpus_cache.write_text(full_text, encoding="utf-8")
        meta_cache.write_text(json.dumps(source_stats, indent=2, ensure_ascii=False), encoding="utf-8")

    clean_all = normalize_historical_text(full_text, keep_spaces=True)
    # Hold out 5% (from Machiavelli Lettere at start + tail) -> keep first 40k of Lettere as Renaissance diplomatic validation!
    val_text = clean_all[:45000]
    train_text = clean_all[45000:]
    print(f"[EXP14] Total cleaned chars={len(clean_all):,}, train={len(train_text):,}, val_diplomatic_letters={len(val_text):,}")

    ren_lm = HistoricalLanguageModel.train_from_text("renaissance_italian", train_text, max_fivegrams=160_000)

    # Augment lexicon conservatively (count=5) with attested Quattrocento Milanese/Lombard chancery variants
    quattrocento_attested = [
        "dicto", "dicti", "dicta", "dicte", "scripto", "scripta", "scripti", "scripte", "scriptar", "scriptore", "scriptori",
        "facto", "facta", "facti", "facte", "tucto", "tucta", "tucti", "tucte", "octo", "nocte", "decto", "decta",
        "cognosco", "cognosce", "cognoscere", "cognosciuto", "cognosca", "cognoscemo",
        "receuere", "receuuto", "receputo", "recevere", "ricevere", "recevuto",
        "certificando", "certifico", "certificare", "magnifico", "magnifici", "magnifica",
        "illustrissimo", "illustrissimi", "excellentissimo", "excellentia", "signoria", "signore", "signori",
        "cancelliero", "cancelliere", "ambasciatore", "ambasciatori", "oratore", "oratori",
        "duca", "ducale", "milano", "mediolano", "sforza", "francesco", "galeazzo", "ludovico", "antonio",
        "littera", "littere", "lettera", "lettere", "cifra", "cifre", "ziffra", "ziffre",
        "parria", "saria", "haria", "faria", "porria", "vorria", "seria", "averia", "haveria",
        "haver", "havere", "havesse", "havemo", "haveti", "hanno", "habia", "habbia", "habiamo",
        "nui", "vui", "cusi", "cosi", "el", "de", "et", "cum", "in", "per", "che", "non", "se", "ne",
        "mestier", "mestiere", "mestiero", "desidero", "desideroso", "desiderosa", "desiderare",
        "honesto", "honesta", "honore", "homini", "homo", "hora", "horamai",
        "regola", "errore", "errori", "inteso", "intendere", "intende", "intenda",
        "diritta", "diritto", "dritto", "trenta", "vinti", "quaranta", "cinquanta",
        "spero", "sperare", "speranza", "parlo", "parlare", "parlato", "credi", "credere", "credo",
        "prego", "pregare", "pregho", "scrivo", "scrivere", "scritto", "aviso", "avisare", "avvisare",
        "volunta", "volonta", "voluntade", "maesta", "santita", "papa", "cardinale", "re", "imperatore",
        "venetia", "venezia", "firenze", "fiorenza", "roma", "napoli", "genova", "francia", "spagna",
        "alemagna", "svizzeri", "sviceri", "ducato", "castello", "campo", "gente", "genti",
        "armata", "arme", "denari", "danari", "ducati", "fiorini", "scudi", "soldati", "cavalli", "fanti",
        "subito", "presto", "domane", "heri", "hoggi", "oggi", "domani", "mese", "anno", "anni", "giorno", "giorni",
        "tamen", "item", "datum", "die", "mensis", "domini", "dominus", "rex", "dux",
    ]
    added = 0
    for w in quattrocento_attested:
        if w not in ren_lm.word_freq:
            ren_lm.word_freq[w] = 5
            ren_lm.vocab_words.add(w)
            added += 1
    total_w = max(1, sum(ren_lm.word_freq.values()))
    ren_lm._word_logp = {w: float(np.log(c / total_w)) for w, c in ren_lm.word_freq.items()}
    ren_lm._unk_base = float(np.log(0.5 / total_w))

    saved_path = ren_lm.save(LM_DIR)
    print(f"[EXP14] Saved {saved_path} ({saved_path.stat().st_size / 1024:.1f} KB), vocab={len(ren_lm.vocab_words):,} (+{added} Quattrocento)")

    generic_it = HistoricalLanguageModel.load("italian", LM_DIR)
    benches = json.loads((ROOT / "data" / "processed" / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]
    contucio = next(b for b in benches if b["id"] == "bench_contucio_1446_it")
    gt = contucio.get("ground_truth", {})
    contucio_pt = gt.get("plaintext_normalized") or gt.get("plaintext") or gt.get("plaintext_raw") or ""

    ppl_val_gen = generic_it.perplexity(val_text, order=5)
    ppl_val_ren = ren_lm.perplexity(val_text, order=5)
    ppl_cont_gen = generic_it.perplexity(contucio_pt, order=5)
    ppl_cont_ren = ren_lm.perplexity(contucio_pt, order=5)

    # Check random noise lex4 false-positive rate (30 random streams of 1000 chars)
    rng = np.random.default_rng(20261215)
    alpha = list("abcdefghijklmnopqrstuvwxyz")
    probs = ren_lm.unigram_prob / ren_lm.unigram_prob.sum()
    gen_noise_lex4, ren_noise_lex4 = [], []
    for _ in range(30):
        rnd = "".join(rng.choice(alpha, size=1000, p=probs))
        _, _, w_g = generic_it.segment_and_lexicon_coverage(rnd)
        _, _, w_r = ren_lm.segment_and_lexicon_coverage(rnd)
        gen_noise_lex4.append(sum(len(w) for w in w_g if len(w) >= 4) / 1000.0)
        ren_noise_lex4.append(sum(len(w) for w in w_r if len(w) >= 4) / 1000.0)

    report = {
        "experiment": "EXP14_renaissance_italian_lm",
        "sources": source_stats,
        "total_clean_chars": len(clean_all),
        "train_chars": len(train_text),
        "val_chars": len(val_text),
        "vocab_size": len(ren_lm.vocab_words),
        "attested_quattrocento_added": added,
        "fivegrams_count": int(len(ren_lm.fivegram_keys)),
        "eval_heldout_machiavelli_letters_ppl5": {"generic_italian": round(ppl_val_gen, 3), "renaissance_italian": round(ppl_val_ren, 3)},
        "eval_contucio_1446_sforza_ppl5": {"generic_italian": round(ppl_cont_gen, 3), "renaissance_italian": round(ppl_cont_ren, 3)},
        "eval_random_noise_lex4_mean": {
            "generic_italian": round(float(np.mean(gen_noise_lex4)), 4),
            "renaissance_italian": round(float(np.mean(ren_noise_lex4)), 4),
        },
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== EXP14 COMPARISON: GENERIC ITALIAN vs RENAISSANCE ITALIAN ===")
    print(f"  Held-out Machiavelli Letters PPL5 : generic={ppl_val_gen:.2f} -> renaissance={ppl_val_ren:.2f}")
    print(f"  Contucio 1446 Sforza PPL5         : generic={ppl_cont_gen:.2f} -> renaissance={ppl_cont_ren:.2f}")
    print(f"  Random noise lex4 (30x)           : generic={np.mean(gen_noise_lex4):.4f} vs renaissance={np.mean(ren_noise_lex4):.4f}")


if __name__ == "__main__":
    main()
