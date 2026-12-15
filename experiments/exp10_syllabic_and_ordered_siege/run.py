"""EXP10: Blind validation of v2 Syllabic & 1-Part Ordered Codebook Solver on hard benchmarks
(Ceva 1632 IT, Carpio 1677 ES, Rusdorff 1625 LA) + targeted siege on smart-tokenized Nevers 1595,
Siena 7, Catinat 1702, Görtz 1717, Durán 1718, and Zeschau 1841 with matched noise controls!
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import time
from collections import Counter
from typing import Any, Dict, List

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED
from src.advanced_solvers import smart_tokenize_nevers1595, solve_syllabic_or_ordered
from src.cipher_solver import levenshtein_cer, permutation_null_test
from src.lang_models import load_all_language_models
from src.stats_utils import index_of_coincidence

DATA_DIR = ROOT / "data" / "processed"
LM_DIR = DATA_DIR / "language_models"
SCRATCH_UNSOLVED = ROOT / "scratch" / "unsolved_raw"
EXP_DIR = pathlib.Path(__file__).resolve().parent


def parse_siena7_runs() -> List[str]:
    txt = (SCRATCH_UNSOLVED / "siena7_R4796_no07.txt").read_text(encoding="utf-8")
    stream: List[str] = []
    in_tr = False
    for raw in txt.splitlines():
        s = raw.strip()
        if s.startswith("TRANSCRIPTION"):
            in_tr = True
            continue
        if in_tr and (s.startswith("NOTES") or s.startswith("(P2)")):
            break
        if not in_tr or not re.match(r"^L\d+\s+", s):
            continue
        body = re.sub(r"^L\d+\s+", "", s)
        body = re.sub(r"\{[^}]*\}", " ", body)
        body = re.sub(r"\[[^\]]*\]", " <GAP> ", body)
        for t in body.split():
            if t == "<GAP>":
                if stream and stream[-1] != "<GAP>":
                    stream.append("<GAP>")
                continue
            if t in (".", "/", "....", "..."):
                continue
            tc = t.rstrip("?")
            if tc and not re.fullmatch(r"\.+", tc):
                stream.append(tc)
        if stream and stream[-1] != "<GAP>":
            stream.append("<GAP>")
    return stream


def eval_with_noise_control(
    name: str,
    tokens: List[str],
    lm,
    mono_penalty: float = 0.0,
    allow_syllables: bool = True,
    syll_penalty: float = 0.55,
    max_core_syms: int = 85,
    n_restarts: int = 12,
    sa_steps: int = 65_000,
    seed: int = SEED,
    gt_plain: str | None = None,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    res = solve_syllabic_or_ordered(
        tokens, lm, n_restarts=n_restarts, sa_steps=sa_steps,
        allow_nulls=True, allow_syllables=allow_syllables,
        syll_penalty=syll_penalty, mono_penalty=mono_penalty,
        max_core_syms=max_core_syms, seed=seed,
    )
    # Matched shuffled-noise control (preserving <GAP> positions, shuffling non-gap tokens!)
    rng = np.random.default_rng(seed + 77777)
    non_gaps = [t for t in tokens if t != "<GAP>"]
    rng.shuffle(non_gaps)
    it = iter(non_gaps)
    shuf_tokens = ["<GAP>" if t == "<GAP>" else next(it) for t in tokens]
    noise = solve_syllabic_or_ordered(
        shuf_tokens, lm, n_restarts=max(4, n_restarts // 3), sa_steps=min(45_000, sa_steps),
        allow_nulls=True, allow_syllables=allow_syllables,
        syll_penalty=syll_penalty, mono_penalty=mono_penalty,
        max_core_syms=max_core_syms, seed=seed + 88888,
    )
    perm = permutation_null_test(res["decoded_letters"], lm, n_perms=500, seed=seed + 99999)
    d_ll = round(res["ll5_per_char"] - noise["ll5_per_char"], 4)
    d_lex4 = round(res["lexicon"]["lexicon_coverage_ge4"] - noise["lexicon"]["lexicon_coverage_ge4"], 4)
    cer = levenshtein_cer(res["decoded_letters"], gt_plain) if gt_plain else None
    dt = round(time.perf_counter() - t0, 1)

    cer_s = f"CER={cer:.3f} (1-CER={100*(1-cer):.1f}%)" if cer is not None else "UNSOLVED"
    print(
        f"  {name:32s} | {lm.language:7s} | mono={mono_penalty:.1f} | PPL5={res['perplexity_5gram']:5.2f} "
        f"(noise={noise['perplexity_5gram']:5.2f}, dLL={d_ll:+.3f}) | lex4={res['lexicon']['lexicon_coverage_ge4']:.2f} "
        f"(dL4={d_lex4:+.2f}) | z={perm['z_score']:+5.1f} | {cer_s} | {dt:4.1f}s"
    )
    print(f"      DEC: {res['lexicon']['segmented_preview'][:110]}")
    if gt_plain:
        print(f"      GT : {gt_plain[:110]}")
    return {
        "name": name,
        "language": lm.language,
        "mono_penalty": mono_penalty,
        "allow_syllables": allow_syllables,
        "ppl5": res["perplexity_5gram"],
        "noise_ppl5": noise["perplexity_5gram"],
        "dLL_over_noise": d_ll,
        "lex3": res["lexicon"]["lexicon_coverage_ge3"],
        "lex4": res["lexicon"]["lexicon_coverage_ge4"],
        "noise_lex4": noise["lexicon"]["lexicon_coverage_ge4"],
        "dLex4_over_noise": d_lex4,
        "z_perm": perm["z_score"],
        "cer": cer,
        "syllables_assigned": res["syllable_symbols_assigned"],
        "syllable_sample": res["syllable_map_sample"],
        "preview": res["lexicon"]["segmented_preview"][:240],
        "runtime_sec": dt,
    }


def main() -> None:
    models = load_all_language_models(LM_DIR)
    benchmarks = {b["id"]: b for b in json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))["ciphers"]}
    unsolved = {u["id"]: u for u in json.loads((DATA_DIR / "unsolved_targets.json").read_text(encoding="utf-8"))["ciphers"]}

    results: List[Dict[str, Any]] = []

    print("=== PART A: BLIND VALIDATION ON HARD SYLLABIC & ORDERED BENCHMARKS ===")
    # 1. Ceva 1632 (Italian syllabic + homophonic + nulls + 3-digit nomenclator!)
    b_ceva = benchmarks["bench_ceva_1632_it"]
    results.append(eval_with_noise_control(
        "bench_ceva_1632_it [syll]", b_ceva["tokens"], models["italian"],
        mono_penalty=0.0, allow_syllables=True, syll_penalty=0.45, max_core_syms=85,
        n_restarts=14, sa_steps=75_000, seed=SEED + 1001, gt_plain=b_ceva["ground_truth"]["plaintext_letters"],
    ))
    # 2. Carpio 1677 (Spanish syllabic + 1-part ordered codes!)
    b_carp = benchmarks["bench_carpio_1677_es"]
    results.append(eval_with_noise_control(
        "bench_carpio_1677_es [syll]", b_carp["tokens"], models["spanish"],
        mono_penalty=0.0, allow_syllables=True, syll_penalty=0.45, max_core_syms=95,
        n_restarts=14, sa_steps=75_000, seed=SEED + 1002, gt_plain=b_carp["ground_truth"]["plaintext_letters"],
    ))
    results.append(eval_with_noise_control(
        "bench_carpio_1677_es [syll+ord]", b_carp["tokens"], models["spanish"],
        mono_penalty=0.8, allow_syllables=True, syll_penalty=0.45, max_core_syms=95,
        n_restarts=14, sa_steps=75_000, seed=SEED + 1003, gt_plain=b_carp["ground_truth"]["plaintext_letters"],
    ))

    print("\n=== PART B: WAVE 2 SIEGE ON HIGHEST-LEVERAGE UNSOLVED TARGETS ===")
    # 3. Smart-tokenized Nevers 1595 (proper 10..29 / 41 / 72 2-digit re-segmentation!)
    nev_smart = smart_tokenize_nevers1595(
        SCRATCH_UNSOLVED / "nevers1595_f148r.txt",
        SCRATCH_UNSOLVED / "nevers1595_f148v_149r.txt",
    )
    nev_clean = [t for t in nev_smart if t != "<GAP>"]
    print(f"  [INFO] Nevers 1595 smart-tokenized: N={len(nev_clean)}, |V|={len(set(nev_clean))}, IoC={index_of_coincidence(nev_clean):.4f}, top12={Counter(nev_clean).most_common(12)}")
    results.append(eval_with_noise_control(
        "nevers1595_smart [homoph]", nev_smart, models["french"],
        mono_penalty=0.0, allow_syllables=False, max_core_syms=95,
        n_restarts=18, sa_steps=85_000, seed=SEED + 2001,
    ))
    results.append(eval_with_noise_control(
        "nevers1595_smart [syll]", nev_smart, models["french"],
        mono_penalty=0.0, allow_syllables=True, syll_penalty=0.55, max_core_syms=95,
        n_restarts=18, sa_steps=85_000, seed=SEED + 2002,
    ))

    # 4. Siena 7 (non-bridging runs + Italian syllabic!)
    s7_runs = parse_siena7_runs()
    results.append(eval_with_noise_control(
        "siena7_runs [syll]", s7_runs, models["italian"],
        mono_penalty=0.0, allow_syllables=True, syll_penalty=0.55, max_core_syms=50,
        n_restarts=18, sa_steps=85_000, seed=SEED + 2003,
    ))

    # 5. Catinat 1702 (French: syllabic + 1-part ordered codebook test!)
    u_cat = unsolved["unsolved_catinat1702_fr"]["tokens"]
    results.append(eval_with_noise_control(
        "catinat1702_fr [syll+ord]", u_cat, models["french"],
        mono_penalty=0.8, allow_syllables=True, syll_penalty=0.50, max_core_syms=85,
        n_restarts=14, sa_steps=70_000, seed=SEED + 2004,
    ))

    # 6. Görtz 1717 (German & French: syllabic + 1-part ordered codebook test!)
    u_goe = unsolved["unsolved_goertz1717_de"]["tokens"]
    results.append(eval_with_noise_control(
        "goertz1717_de [syll]", u_goe, models["german"],
        mono_penalty=0.0, allow_syllables=True, syll_penalty=0.50, max_core_syms=85,
        n_restarts=14, sa_steps=70_000, seed=SEED + 2005,
    ))
    results.append(eval_with_noise_control(
        "goertz1717_de [syll+ord]", u_goe, models["german"],
        mono_penalty=0.8, allow_syllables=True, syll_penalty=0.50, max_core_syms=85,
        n_restarts=14, sa_steps=70_000, seed=SEED + 2006,
    ))

    # 7. Zeschau 1841 (French 1,309-token syllabic cipher!! High-budget!)
    u_zes = unsolved["unsolved_zeschau1841_fr"]["tokens"]
    results.append(eval_with_noise_control(
        "zeschau1841_fr [syll]", u_zes, models["french"],
        mono_penalty=0.0, allow_syllables=True, syll_penalty=0.45, max_core_syms=110,
        n_restarts=16, sa_steps=85_000, seed=SEED + 2007,
    ))
    results.append(eval_with_noise_control(
        "zeschau1841_fr [syll+ord]", u_zes, models["french"],
        mono_penalty=0.8, allow_syllables=True, syll_penalty=0.45, max_core_syms=110,
        n_restarts=16, sa_steps=85_000, seed=SEED + 2008,
    ))

    # 8. Durán 1718 (Spanish: syllabic + 1-part ordered!)
    u_dur = unsolved["unsolved_duran1718_es"]["tokens"]
    results.append(eval_with_noise_control(
        "duran1718_es [syll+ord]", u_dur, models["spanish"],
        mono_penalty=0.8, allow_syllables=True, syll_penalty=0.50, max_core_syms=85,
        n_restarts=14, sa_steps=70_000, seed=SEED + 2009,
    ))

    out = {"experiment": "exp10_syllabic_and_ordered_siege", "seed": SEED, "results": results}
    (EXP_DIR / "metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nSaved experiments/exp10_syllabic_and_ordered_siege/metrics.json")


if __name__ == "__main__":
    main()
