"""EXP00: Research, standardization, and frozen archival catalog construction.

Produces:
  - data/processed/benchmarks.json       (9 verified historical archival ciphers WITH ground truth, strictly isolated)
  - data/processed/unsolved_targets.json (15 verified archival targets: 13 UNSOLVED 0% read + 2 PARTIALLY_SOLVED as of 2026-12-15)
  - experiments/exp00_research_and_target_catalog/metrics.json

When scratch/ raw files are absent (e.g. fresh git clone), validates the frozen
JSON catalogs in data/processed/ and regenerates metrics.json deterministically.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
import unicodedata
from collections import Counter
from typing import Any, Dict, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED

SCRATCH_BENCH = ROOT / "scratch" / "benchmarks_raw"
SCRATCH_UNSOLVED = ROOT / "scratch" / "unsolved_raw"
OUT_DIR = ROOT / "data" / "processed"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def fold_plain(text: str) -> str:
    """Historical orthographic normalization: lowercase, strip diacritics, a-z + space."""
    text = text.lower().replace("ß", "ss").replace("æ", "ae").replace("œ", "oe")
    text = text.replace("ł", "l")
    nfkd = unicodedata.normalize("NFKD", text)
    ascii_str = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    ascii_str = re.sub(r"[^a-z\s]", " ", ascii_str)
    return re.sub(r"\s+", " ", ascii_str).strip()


def fold_letters_only(text: str) -> str:
    return re.sub(r"[^a-z]", "", fold_plain(text))


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_validation_tsv(path: pathlib.Path, max_tokens: int | None = None) -> Tuple[List[str], List[str], Dict[str, str]]:
    tokens: List[str] = []
    gt_vals: List[str] = []
    key_counts: Dict[str, Counter] = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split("\t")
        if len(parts) < 2:
            continue
        tok, val = parts[0].strip(), parts[1].strip()
        if not tok:
            continue
        tokens.append(tok)
        gt_vals.append(val)
        key_counts.setdefault(tok, Counter())[val] += 1
        if max_tokens and len(tokens) >= max_tokens:
            break
    key_map = {k: cnt.most_common(1)[0][0] for k, cnt in key_counts.items()}
    return tokens, gt_vals, key_map


def build_benchmarks() -> List[Dict[str, Any]]:
    benches: List[Dict[str, Any]] = []

    # 1. Wąsowicz 1662-1663 (Polish, monoalphabetic numeric substitution)
    wdir = SCRATCH_BENCH / "02_wasowicz_1662_pl"
    w_key: Dict[str, str] = {}
    for line in (wdir / "key.tsv").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        p = s.split("\t")
        if len(p) >= 2:
            w_key[p[0].strip()] = fold_letters_only(p[1].strip()) or p[1].strip()
    w_tokens: List[str] = []
    w_lines: List[List[str]] = []
    for tf in sorted(wdir.glob("*_transcription.txt")):
        for line in tf.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            nums = re.findall(r"\b\d{2}\b", s)
            nums = [n for n in nums if n in w_key]
            if nums:
                w_lines.append(nums)
                w_tokens.extend(nums)
    w_gt_vals = [w_key[t] for t in w_tokens]
    benches.append({
        "id": "bench_wasowicz_1662_pl",
        "title": "Ludwik Wąsowicz to Aleksander Michał Lubomirski (1662–1663)",
        "year": "1662-1663",
        "century": "17th",
        "language": "polish",
        "cipher_type": "monoalphabetic",
        "archive": "ANK AKPot 3227 (DECODE R7503–R7509, key R7501)",
        "provenance": "DECODE / dbourdeau/cyphersolver (MIT License)",
        "tokens": w_tokens,
        "lines": w_lines,
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": w_gt_vals,
            "key_map": w_key,
            "plaintext_letters": "".join(w_gt_vals),
            "null_symbols": [],
        },
    })

    # 2. Borg Cipher (17th c. Latin, monoalphabetic substitution, folios 2r–7v)
    bdir = SCRATCH_BENCH / "01_borg_17c_la"
    b_tokens: List[str] = []
    b_lines: List[List[str]] = []
    b_plain_parts: List[str] = []
    b_folios = ["0002r", "0002v", "0003r", "0003v", "0004r", "0004v", "0005r", "0005v", "0006r", "0006v"]
    for fol in b_folios:
        cf = bdir / f"borg_{fol}.canonical.txt"
        pf = bdir / f"borg_{fol}.txt"
        if not cf.exists() or not pf.exists():
            continue
        for line in cf.read_text(encoding="utf-8").splitlines():
            toks = [t for t in line.strip().split() if t and t != "|"]
            if toks:
                b_lines.append(toks)
                b_tokens.extend(toks)
        ptxt = re.sub(r"\[[^\]]*\]", " ", pf.read_text(encoding="utf-8"))
        b_plain_parts.append(fold_plain(ptxt))
    benches.append({
        "id": "bench_borg_17c_la",
        "title": "The Borg Cipher (MSS Borg.lat.898, folios 2r–6v)",
        "year": "17th c.",
        "century": "17th",
        "language": "latin",
        "cipher_type": "monoalphabetic",
        "archive": "Biblioteca Apostolica Vaticana, MSS Borg.lat.898",
        "provenance": "DECRYPT Project / Aldarrab, Knight & Megyesi (Stockholm/Uppsala)",
        "tokens": b_tokens,
        "lines": b_lines,
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": None,
            "key_map": None,
            "plaintext_spaced": " ".join(b_plain_parts),
            "plaintext_letters": fold_letters_only(" ".join(b_plain_parts)),
            "null_symbols": [],
        },
    })

    # 3. Contucio 1446 (Italian, homophonic + nulls + small nomenclator)
    cdir = SCRATCH_BENCH / "06_contucio_1446_it"
    c_tokens, c_vals, c_key = parse_validation_tsv(cdir / "validation.tsv")
    c_nulls = sorted({k for k, v in c_key.items() if v in ("-", "_", "NULL", "")})
    benches.append({
        "id": "bench_contucio_1446_it",
        "title": "Contucio to Francesco Sforza, Venice (7 Dec 1446)",
        "year": "1446",
        "century": "15th",
        "language": "italian",
        "cipher_type": "homophonic",
        "archive": "BnF italien 1583 f. 148 (DECODE R7911, key R5314)",
        "provenance": "DECODE / dbourdeau/cyphersolver (MIT License)",
        "tokens": c_tokens,
        "lines": [c_tokens[i : i + 25] for i in range(0, len(c_tokens), 25)],
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": c_vals,
            "key_map": c_key,
            "plaintext_letters": fold_letters_only("".join(v for v in c_vals if v not in ("-", "_", "?"))),
            "null_symbols": c_nulls,
        },
    })

    # 4. BnF Espagnol 318 no. 95 (1497 Spanish, homophonic + nulls)
    edir = SCRATCH_BENCH / "07_esp318no95_1497_es"
    e_tokens, e_vals, e_key = parse_validation_tsv(edir / "validation.tsv")
    e_nulls = sorted({k for k, v in e_key.items() if v in ("-", "_", "NULL", "")})
    benches.append({
        "id": "bench_esp318no95_1497_es",
        "title": "Unaddressed Spanish Diplomatic Letter (8 Jan 1497)",
        "year": "1497",
        "century": "15th",
        "language": "spanish",
        "cipher_type": "homophonic_with_nulls",
        "archive": "BnF Espagnol 318 no. 95, f. 122r–v (key recovered by G. Lasry)",
        "provenance": "G. Lasry / dbourdeau/cyphersolver (MIT License)",
        "tokens": e_tokens,
        "lines": [e_tokens[i : i + 30] for i in range(0, len(e_tokens), 30)],
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": e_vals,
            "key_map": e_key,
            "plaintext_letters": fold_letters_only("".join(v for v in e_vals if v not in ("-", "_", "?"))),
            "null_symbols": e_nulls,
        },
    })

    # 5. Saint-Luc 1586 (French, homophonic + nulls + nomenclator)
    sdir = SCRATCH_BENCH / "08_saintluc_1586_fr"
    s_tokens, s_vals, s_key = parse_validation_tsv(sdir / "validation.tsv")
    s_nulls = sorted({k for k, v in s_key.items() if v in ("-", "_", "NULL", "")})
    benches.append({
        "id": "bench_saintluc_1586_fr",
        "title": "Saint-Luc to Henri III / Villeroy (30 Jan 1586)",
        "year": "1586",
        "century": "16th",
        "language": "french",
        "cipher_type": "nomenclator",
        "archive": "BnF fr. 15572 f. 43 (key recovered by G. Lasry)",
        "provenance": "G. Lasry / dbourdeau/cyphersolver (MIT License)",
        "tokens": s_tokens,
        "lines": [s_tokens[i : i + 30] for i in range(0, len(s_tokens), 30)],
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": s_vals,
            "key_map": s_key,
            "plaintext_letters": fold_letters_only("".join(v for v in s_vals if v not in ("-", "_", "?"))),
            "null_symbols": s_nulls,
        },
    })

    # 6. Copiale Cipher (1740s German, homophonic + nulls, pages 2–7)
    copdir = SCRATCH_BENCH / "04_copiale_1740s_de"
    cop_tokens: List[str] = []
    cop_lines: List[List[str]] = []
    cop_plain: List[str] = []
    for pno in range(2, 8):
        cf = copdir / f"copiale_p{pno:03d}.canonical.txt"
        pf = copdir / f"copiale_p{pno:03d}.txt"
        if not cf.exists() or not pf.exists():
            continue
        for line in cf.read_text(encoding="utf-8").splitlines():
            toks = [t for t in line.strip().split() if t]
            if toks:
                cop_lines.append(toks)
                cop_tokens.extend(toks)
        ptxt = re.sub(r"\*[^*]+\*", " ", pf.read_text(encoding="utf-8"))
        cop_plain.append(fold_plain(ptxt))
    benches.append({
        "id": "bench_copiale_1740s_de",
        "title": "The Copiale Cipher (Oculist Order, pages 2–7)",
        "year": "1740s",
        "century": "18th",
        "language": "german",
        "cipher_type": "homophonic_with_nulls",
        "archive": "Private Collection / Stockholm University DECRYPT Archive",
        "provenance": "Knight, Megyesi & Schaefer (2011), ACL Workshop / DECRYPT",
        "tokens": cop_tokens,
        "lines": cop_lines,
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": None,
            "key_map": None,
            "plaintext_spaced": " ".join(cop_plain),
            "plaintext_letters": fold_letters_only(" ".join(cop_plain)),
            "null_symbols": [],
        },
    })

    # 7. Rusdorff 1625 (Latin, homophonic + 3-digit nomenclator)
    rdir = SCRATCH_BENCH / "05_rusdorff_1625_la"
    r_key: Dict[str, str] = {}
    for line in (rdir / "key.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or " - " not in s:
            continue
        lhs, rhs = s.split(" - ", 1)
        val = rhs.strip().lower()
        for code in lhs.split("|"):
            code = code.strip()
            if code:
                r_key[code] = val
    r_tokens: List[str] = []
    r_lines: List[List[str]] = []
    for pf in sorted(rdir.glob("IMG_*.txt")):
        for line in pf.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            row = [t.strip() for t in s.split(";") if t.strip() and re.fullmatch(r"\d+", t.strip())]
            if row:
                r_lines.append(row)
                r_tokens.extend(row)
    r_vals = [r_key.get(t, "?") for t in r_tokens]
    benches.append({
        "id": "bench_rusdorff_1625_la",
        "title": "Johann Joachim von Rusdorff to Axel Oxenstierna (Feb 1625)",
        "year": "1625",
        "century": "17th",
        "language": "latin",
        "cipher_type": "nomenclator",
        "archive": "Riksarkivet E 701 (DECODE R4336–R4337, key by G. Lasry)",
        "provenance": "DECODE / G. Lasry / dbourdeau/cyphersolver (MIT License)",
        "tokens": r_tokens,
        "lines": r_lines,
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": r_vals,
            "key_map": r_key,
            "plaintext_letters": fold_letters_only("".join(v for v in r_vals if v not in ("?", "-", "_"))),
            "null_symbols": sorted({k for k, v in r_key.items() if v in ("-", "_")}),
        },
    })

    # 8. Barberini–Ceva 1632 (Italian, homophonic + syllables + nulls + 3-digit nomenclator)
    cevdir = SCRATCH_BENCH / "09_ceva_1632_it"
    cev_ns: Dict[str, Any] = {}
    exec((cevdir / "cipher.py").read_text(encoding="utf-8"), cev_ns)
    cev_key = dict(cev_ns["KEY"])
    cev_nulls = sorted(cev_ns["NULLS"])
    cev_nomen = dict(cev_ns["NOMEN"])
    cev_full_key = dict(cev_key)
    for n in cev_nulls:
        cev_full_key[n] = "-"
    cev_full_key.update(cev_nomen)
    cev_full_key["6"] = " "
    cev_tokens: List[str] = []
    cev_lines: List[List[str]] = []
    for line in (cevdir / "r75.tokens.txt").read_text(encoding="utf-8").splitlines():
        row = [t for t in line.strip().split() if t and t != "6"]
        if row:
            cev_lines.append(row)
            cev_tokens.extend(row)
    cev_vals = [cev_full_key.get(t, "?") for t in cev_tokens]
    benches.append({
        "id": "bench_ceva_1632_it",
        "title": "Cardinal Barberini to Nuncio Ceva, Paris (25 Sept 1632)",
        "year": "1632",
        "century": "17th",
        "language": "italian",
        "cipher_type": "nomenclator",
        "archive": "ASV Segr. Stato Francia 346 (DECODE R75, key by G. Lasry)",
        "provenance": "DECODE / G. Lasry / dbourdeau/cyphersolver (MIT License)",
        "tokens": cev_tokens,
        "lines": cev_lines,
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": cev_vals,
            "key_map": cev_full_key,
            "plaintext_letters": fold_letters_only("".join(v for v in cev_vals if v not in ("?", "-", "_", " "))),
            "null_symbols": cev_nulls,
        },
    })

    # 9. Marqués del Carpio 1677 (Spanish, homophonic + syllables + nulls + nomenclator, first 1500 tokens)
    cardir = SCRATCH_BENCH / "10_carpio_1677_es"
    car_tokens, car_vals, car_key = parse_validation_tsv(cardir / "validation.tsv", max_tokens=1500)
    car_nulls = sorted({k for k, v in car_key.items() if v in ("-", "_", "NULL", "")})
    benches.append({
        "id": "bench_carpio_1677_es",
        "title": "Marqués del Carpio (Rome) to Baltasar de Fuenmayor (1677)",
        "year": "1677",
        "century": "17th",
        "language": "spanish",
        "cipher_type": "nomenclator",
        "archive": "AGR Brussels SEG inv. 2559 (DECODE R1002–R1011)",
        "provenance": "DECODE / dbourdeau/cyphersolver (MIT License)",
        "tokens": car_tokens,
        "lines": [car_tokens[i : i + 30] for i in range(0, len(car_tokens), 30)],
        "has_word_boundaries": False,
        "ground_truth": {
            "token_values": car_vals,
            "key_map": car_key,
            "plaintext_letters": fold_letters_only("".join(v for v in car_vals if v not in ("-", "_", "?"))),
            "null_symbols": car_nulls,
        },
    })

    for b in benches:
        b["n_tokens"] = len(b["tokens"])
        b["vocab_size"] = len(set(b["tokens"]))
        b["ciphertext_sha256"] = sha256_text(" ".join(b["tokens"]))
    return benches


def parse_siena_file(path: pathlib.Path) -> Tuple[List[str], List[List[str]]]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    lines_out: List[List[str]] = []
    tokens_out: List[str] = []
    in_trans = False
    for raw in txt.splitlines():
        s = raw.strip()
        if s.startswith("TRANSCRIPTION"):
            in_trans = True
            continue
        if in_trans and (s.startswith("NOTES") or s.startswith("COUNTS") or s.startswith("(P2)")):
            break
        if not in_trans or not re.match(r"^L\d+\s+", s):
            continue
        body = re.sub(r"^L\d+\s+", "", s)
        # remove bracketed clear text [ ... ] and curly glosses { ... }
        body = re.sub(r"\[[^\]]*\]", " ", body)
        body = re.sub(r"\{[^}]*\}", " ", body)
        body = re.sub(r"\([^)]*\)", " ", body)
        toks = []
        for t in body.split():
            t = t.rstrip("?")
            if not t or t in (".", "/", "....", "...", "-", "—"):
                continue
            if re.fullmatch(r"\.+", t):
                continue
            toks.append(t)
        if toks:
            lines_out.append(toks)
            tokens_out.extend(toks)
    return tokens_out, lines_out


def parse_space_tokens(path: pathlib.Path, strip_prefix_re: str | None = None) -> Tuple[List[str], List[List[str]]]:
    tokens_out: List[str] = []
    lines_out: List[List[str]] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if strip_prefix_re:
            s = re.sub(strip_prefix_re, "", s).strip()
        toks = []
        for t in s.split():
            t_clean = t.strip("<>.,;").rstrip("?_")
            if not t_clean or "?" in t_clean or "/" in t_clean:
                continue
            toks.append(t_clean)
        if toks:
            lines_out.append(toks)
            tokens_out.extend(toks)
    return tokens_out, lines_out


def parse_char_stream(path: pathlib.Path) -> Tuple[List[str], List[List[str]]]:
    tokens_out: List[str] = []
    lines_out: List[List[str]] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        row = [ch for ch in s if not ch.isspace()]
        if row:
            lines_out.append(row)
            tokens_out.extend(row)
    return tokens_out, lines_out


def build_unsolved_targets() -> List[Dict[str, Any]]:
    targets: List[Dict[str, Any]] = []

    def add_target(
        tid: str,
        title: str,
        year: str,
        century: str,
        suspected_languages: List[str],
        archive: str,
        status_2026: str,
        status_note: str,
        tokens: List[str],
        lines: List[List[str]],
        source_url: str,
        region: str,
    ) -> None:
        targets.append({
            "id": tid,
            "title": title,
            "year": year,
            "century": century,
            "region": region,
            "suspected_languages": suspected_languages,
            "archive": archive,
            "verified_status_2026": status_2026,
            "status_verification_note": status_note,
            "provenance": f"DECODE / dbourdeau/cyphersolver (MIT License): {source_url}",
            "n_tokens": len(tokens),
            "vocab_size": len(set(tokens)),
            "tokens": tokens,
            "lines": lines,
            "ciphertext_sha256": sha256_text(" ".join(tokens)),
        })

    # 1-3: Siena Concistoro 15th c. Italian (UNSOLVED)
    t, ls = parse_siena_file(SCRATCH_UNSOLVED / "siena7_R4796_no07.txt")
    add_target(
        "unsolved_siena7_1450s_it",
        "Siena Concistoro Dispatch No. 7 (Orator to Officials of the Balia)",
        "c. 1450s", "15th", ["italian", "latin"],
        "ASSi Concistoro 2308, fasc. 2, no. 7 (DECODE R4796)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in cyphersolver & DECODE as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/siena7", "Italy (Siena)",
    )

    t, ls = parse_siena_file(SCRATCH_UNSOLVED / "siena19_R4807_no19.txt")
    add_target(
        "unsolved_siena19_1450s_it",
        "Siena Concistoro Dispatch No. 19 (Sienese Envoys)",
        "c. 1450s", "15th", ["italian", "latin"],
        "ASSi Concistoro 2308, fasc. 2, no. 19 (DECODE R4807)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in cyphersolver & DECODE as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/siena19", "Italy (Siena)",
    )

    t, ls = parse_siena_file(SCRATCH_UNSOLVED / "siena21_R4809_no21.txt")
    add_target(
        "unsolved_siena21_1450s_it",
        "Siena Concistoro Letter No. 21 ('Karissimo come padre')",
        "c. 1450s", "15th", ["italian", "latin"],
        "ASSi Concistoro 2308, fasc. 2, no. 21 (DECODE R4809)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in cyphersolver & DECODE as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/siena21", "Italy (Siena)",
    )

    # 4. Mercœur 1586 (France, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "mercoeur1586_cipher.txt", strip_prefix_re=r"^C\d+\s+")
    add_target(
        "unsolved_mercoeur1586_fr",
        "Anonymous ('MR') to the Duc de Mercœur (26 June c. 1586)",
        "1586", "16th", ["french", "latin"],
        "BnF fr. 15564 f. 151 (Gallica btv1b9064027v)",
        "UNSOLVED", "Verified not read in cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/mercoeur1586", "France",
    )

    # 5. Duc de Nevers 1595 (France, UNSOLVED — combining f.148r + f.148v/149r of the same letter!)
    t1, ls1 = parse_space_tokens(SCRATCH_UNSOLVED / "nevers1595_f148r.txt")
    t2, ls2 = parse_space_tokens(SCRATCH_UNSOLVED / "nevers1595_f148v_149r.txt")
    add_target(
        "unsolved_nevers1595_fr",
        "Duc de Nevers to Villeroy, Saint-Quentin (16 Aug 1595, ff. 148r–149r)",
        "1595", "16th", ["french", "italian"],
        "BnF fr. 3993 ff. 148r–149r",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in cyphersolver as of 2026-12-15.",
        t1 + t2, ls1 + ls2, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/nevers1595", "France",
    )

    # 6. Girolamo Sirtori 1604 (Italy/Spain, UNSOLVED)
    t, ls = parse_char_stream(SCRATCH_UNSOLVED / "sirtori1604_gomez2012_stream.txt")
    add_target(
        "unsolved_sirtori1604_it_es",
        "Girolamo Sirtori Cipher Letter to Andrés de Prada (1604)",
        "1604", "17th", ["italian", "spanish", "latin"],
        "Archivo General de Simancas (Gómez 2012 transcription)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in cyphersolver & literature as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/sirtori1604", "Italy / Spain",
    )

    # 7. Marshal Catinat 1702 (France/Aarau, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "catinat1702_ciphertext.txt", strip_prefix_re=r"^\d+\.\d+:\s*")
    add_target(
        "unsolved_catinat1702_fr",
        "Marshal Catinat Coded Despatch from Camp of Inglesheim (15 Sept 1702)",
        "1702", "18th", ["french"],
        "Aarau, Zurlauben Archive, Dup.ta Nr. 93, f. 238",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in Cipherbrain & cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/catinat1702", "France / Switzerland",
    )

    # 8. Görtz 1717 (Sweden/Germany, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "goertz1717_R4350_groups.txt")
    add_target(
        "unsolved_goertz1717_de",
        "Baron von Görtz Peace Memorandum Cipher Passages (1717)",
        "1717", "18th", ["german", "french"],
        "Kungliga Biblioteket Stockholm I.g.18 (DECODE R4350)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in DECODE & cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/goertz1717", "Northern / Central Europe",
    )

    # 9. Durán 1718 (Spain/Genoa, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "duran1718_R10181_ciphertext.txt")
    add_target(
        "unsolved_duran1718_es",
        "Miguel Fernández Durán to Marqués de San Felipe (El Pardo, 30 Nov 1718)",
        "1718", "18th", ["spanish", "italian"],
        "ACA Diversos, Legación en Génova (DECODE R10181)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in DECODE & cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/duran1718", "Spain / Italy",
    )

    # 10. Prince of Waldeck 1744 (Germany, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "waldeck1744_ct.txt")
    add_target(
        "unsolved_waldeck1744_de",
        "Military Intelligence for Prince Carl August Friedrich of Waldeck (1744)",
        "1744", "18th", ["german", "french"],
        "Waldeck Archive / DECODE",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/waldeck1744", "Germany",
    )

    # 11. Hellen to Frederick II 1752 (Prussia/The Hague, UNSOLVED — combining R1049 + R1953)
    t1, ls1 = parse_space_tokens(SCRATCH_UNSOLVED / "hellen1752_R1049_audit.txt")
    t2, ls2 = parse_space_tokens(SCRATCH_UNSOLVED / "hellen1752_R1953_audit.txt")
    add_target(
        "unsolved_hellen1752_fr",
        "W. B. von der Hellen (The Hague) to Frederick II of Prussia (1752)",
        "1752", "18th", ["french", "german"],
        "KHA Prins Willem V inv. 196 (DECODE R1049 & R1953)",
        "UNSOLVED", "Verified not read (fraction_read=0.0); Fagel 5206 & R2824 checked and rejected (Oct 2026).",
        t1 + t2, ls1 + ls2, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/hellen1752", "Prussia / Netherlands",
    )

    # 12. Comte d'Affry 1757 (France/Vienna, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "affry1757c_R1071_cipher_C.txt")
    add_target(
        "unsolved_affry1757c_fr",
        "Comte d'Affry (The Hague) to Marquis de Stainville at Vienna (Aug 1757)",
        "1757", "18th", ["french"],
        "KHA Prins Willem V inv. 196 (DECODE R1071)",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in DECODE & cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/affry1757c", "France / Austria",
    )

    # 13. Zeschau 1841 (Saxony/St Petersburg, UNSOLVED)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "zeschau1841_R5005_groups.txt", strip_prefix_re=r"^a\d+_\d+\s+")
    add_target(
        "unsolved_zeschau1841_fr",
        "Zeschau (Dresden) to Seebach (St Petersburg), 1841",
        "1841", "19th", ["french", "german"],
        "Sächsisches Staatsarchiv / DECODE R5005",
        "UNSOLVED", "Verified not read (fraction_read=0.0) in DECODE & cyphersolver as of 2026-12-15.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/zeschau1841", "Central Europe (Saxony / Russia)",
    )

    # 14. Castelcicala 1816 (Naples/London, PARTIALLY_SOLVED — only 2.6% read!)
    t1, ls1 = parse_space_tokens(SCRATCH_UNSOLVED / "castelcicala1816_R9586.txt")
    t2, ls2 = parse_space_tokens(SCRATCH_UNSOLVED / "castelcicala1816_R9588.txt")
    add_target(
        "partial_castelcicala1816_it",
        "Principe di Castelcicala to Marchese di Circello, Naples (1816)",
        "1816", "19th", ["italian", "french"],
        "Archivio di Stato di Napoli (DECODE R9586 & R9588)",
        "PARTIALLY_SOLVED", "Verified 97.4% unread (fraction_read=0.026) in cyphersolver as of 2026-12-15.",
        t1 + t2, ls1 + ls2, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/castelcicala1816", "Italy (Naples)",
    )

    # 15. Deboli to King Stanisław August 1786 (Poland/AGAD, PARTIALLY_SOLVED — open code residues)
    t, ls = parse_space_tokens(SCRATCH_UNSOLVED / "deboli1786_z2_146_transcription.txt", strip_prefix_re=r"^146R\.\d+\s+")
    add_target(
        "partial_deboli1786_pl_fr",
        "Augustyn Deboli to King Stanisław August Poniatowski (12 Sept 1786)",
        "1786", "18th", ["french", "polish"],
        "AGAD Warsaw, Zbiór Popielów sygn. 2, scan 146",
        "PARTIALLY_SOLVED", "Verified partially read in cyphersolver (10.5% code groups unread) as of 2026-12-15; included for Central European chancery cross-check.",
        t, ls, "https://github.com/dbourdeau/cyphersolver/tree/main/targets/deboli1786", "Poland (AGAD Warsaw)",
    )

    return targets


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bench_path = OUT_DIR / "benchmarks.json"
    unsolved_path = OUT_DIR / "unsolved_targets.json"

    if SCRATCH_BENCH.exists() and SCRATCH_UNSOLVED.exists():
        benchmarks = build_benchmarks()
        unsolved = build_unsolved_targets()
        bench_path.write_text(json.dumps({"seed": SEED, "count": len(benchmarks), "ciphers": benchmarks}, indent=2, ensure_ascii=False), encoding="utf-8")
        unsolved_path.write_text(json.dumps({"seed": SEED, "count": len(unsolved), "ciphers": unsolved}, indent=2, ensure_ascii=False), encoding="utf-8")
        mode = "rebuilt_from_scratch_raw"
    else:
        benchmarks = json.loads(bench_path.read_text(encoding="utf-8"))["ciphers"]
        unsolved = json.loads(unsolved_path.read_text(encoding="utf-8"))["ciphers"]
        mode = "validated_frozen_catalog"

    # Strict disjointness check: zero SHA-256 overlap between benchmarks and unsolved targets
    bench_hashes = {b["ciphertext_sha256"] for b in benchmarks}
    unsolved_hashes = {u["ciphertext_sha256"] for u in unsolved}
    overlap = bench_hashes & unsolved_hashes
    assert len(overlap) == 0, f"CRITICAL LEAKAGE: overlap between benchmarks and unsolved targets: {overlap}"

    n_unsolved_strict = sum(1 for u in unsolved if u["verified_status_2026"] == "UNSOLVED")
    n_partial = sum(1 for u in unsolved if u["verified_status_2026"] == "PARTIALLY_SOLVED")

    metrics = {
        "experiment": "exp00_research_and_target_catalog",
        "seed": SEED,
        "mode": mode,
        "benchmark_count": len(benchmarks),
        "benchmark_total_tokens": sum(b["n_tokens"] for b in benchmarks),
        "benchmark_languages": sorted({b["language"] for b in benchmarks}),
        "benchmark_types": dict(Counter(b["cipher_type"] for b in benchmarks)),
        "unsolved_total_count": len(unsolved),
        "unsolved_strict_not_read_count": n_unsolved_strict,
        "unsolved_partially_solved_count": n_partial,
        "unsolved_total_tokens": sum(u["n_tokens"] for u in unsolved),
        "zero_benchmark_unsolved_overlap": True,
        "benchmarks_summary": [
            {
                "id": b["id"],
                "year": b["year"],
                "language": b["language"],
                "cipher_type": b["cipher_type"],
                "n_tokens": b["n_tokens"],
                "vocab_size": b["vocab_size"],
            }
            for b in benchmarks
        ],
        "unsolved_summary": [
            {
                "id": u["id"],
                "year": u["year"],
                "region": u["region"],
                "status_2026": u["verified_status_2026"],
                "suspected_languages": u["suspected_languages"],
                "n_tokens": u["n_tokens"],
                "vocab_size": u["vocab_size"],
            }
            for u in unsolved
        ],
    }
    (EXP_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"EXP00 complete ({mode})")
    print(f"  Benchmarks: {len(benchmarks)} ciphers, {metrics['benchmark_total_tokens']:,} tokens across {metrics['benchmark_languages']}")
    for b in metrics["benchmarks_summary"]:
        print(f"    - {b['id']:28s} | {b['language']:8s} | {b['cipher_type']:21s} | N={b['n_tokens']:5d} | |V|={b['vocab_size']:4d}")
    print(f"  Unsolved targets: {len(unsolved)} ({n_unsolved_strict} strict UNSOLVED + {n_partial} PARTIALLY_SOLVED), {metrics['unsolved_total_tokens']:,} tokens")
    for u in metrics["unsolved_summary"]:
        print(f"    - {u['id']:28s} | {u['status_2026']:16s} | {u['year']:8s} | N={u['n_tokens']:5d} | |V|={u['vocab_size']:4d}")


if __name__ == "__main__":
    main()
