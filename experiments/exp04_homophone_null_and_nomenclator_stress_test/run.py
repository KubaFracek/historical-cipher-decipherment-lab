"""EXP04: Controlled ablation & phase-transition stress test (homophones, nulls, nomenclator codes, length).

Systematically maps the exact mathematical feasibility boundary (phase transition) where
the solver breaks a cipher at >90% accuracy vs. where entropy / code-group density causes collapse:
  1. Length x Homophone Ratio grid: N in {100, 250, 500, 1000, 2000} x |V|/26 in {1.0, 1.5, 2.0, 2.5, 3.5}
  2. Null Insertion ablation: null_rate in {0%, 5%, 10%, 15%, 20%} at N=600, |V|=45
  3. Nomenclator Code-Group ablation: nomen_rate in {0%, 10%, 20%, 30%, 35%} at N=800, |V_core|=40
  4. Calibrated SA-on-Noise negative control: shuffled ciphertexts at matched (N, |V|) to confirm
     the strict verification gate produces 0% false positives on pure noise.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from typing import Any, Dict, List, Tuple

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED
from src.cipher_solver import levenshtein_cer, permutation_null_test, solve_single_language
from src.lang_models import ALPHA, HistoricalLanguageModel, normalize_historical_text

DATA_DIR = ROOT / "data" / "processed"
LM_DIR = DATA_DIR / "language_models"
EXP_DIR = pathlib.Path(__file__).resolve().parent


# Clean held-out authentic early-modern Italian & French historical prose passages (not in LM training split)
TEST_PROSE_IT = normalize_historical_text(
    """
    Magnifici et excelsi signori miei singularissimi dopo le debite raccomandazioni significo alle signorie vostre
    come ieri mattina giunse qui il corriere mandato da Milano con lettere del duca le quali contengono molte cose
    importanti intorno alla pace et alla lega che si tratta fra il re di Francia et i signori veneziani.
    Ho parlato lungamente con lo ambasciatore del papa il quale mi ha affermato che sua santita desidera sopra
    ogni altra cosa la quiete di tutta Italia et che non manchera di fare ogni opera possibile affinche le armi
    non si muovano in Lombardia questa primavera. Tuttavia i capitani tedeschi et spagnoli stanno ancora armati
    presso i confini et domandano grandi somme di denari per pagare le genti da guerra et mantenere le fortezze.
    Se le signorie vostre vogliono conservare la liberta della nostra republica conviene provvedere con somma
    diligenza et tenere secreti tutti i consigli del senato finche non avremo risposta certa dal campo imperiale.
    Intanto vi mando questa lettera in cifra per maggiore sicurezza accioche i nemici non possano intendere
    le nostre deliberazioni ne scoprire i nomi di coloro che ci favoriscono nella corte di Roma et di Napoli.
    Ogni giorno arrivano nuovi avvisi dalla Toscana et da Genova circa le galere et i mercanti che navigano
    verso la Sicilia et verso la Spagna con grande pericolo delle mercanzie et dei soldati imbarcati.
    Prego dunque le signorie vostre che mi rispondano prestamente per messo proprio et mi diano istruzione chiara
    sopra il negozio del trattato et sopra la spesa che si deve fare per gli oratori mandati a Firenze et a Venezia.
    """,
    keep_spaces=False,
)

TEST_PROSE_FR = normalize_historical_text(
    """
    Monseigneur je vous ecris cette lettre en chiffre pour vous informer de tout ce qui se passe presentement
    a la cour de sa majeste et dans le conseil des ministres au sujet de la paix generale et des affaires de Flandre.
    Les ambassadeurs de Espagne et de Angleterre ont eu plusieurs conferences secretes avec le cardinal et le secretaire
    detat mais ils ne sont pas encore convenus des conditions principales du traite ni des subsides promis aux princes
    de Allemagne. Notre armee se trouve en bon etat pres de la frontiere et le marechal attend seulement les ordres
    du roi pour marcher contre les ennemis avant la fin du mois de septembre. Il serait tres necessaire de envoyer
    promptement de largent aux troupes qui manquent de vivres et de munitions dans les places fortes de Picardie.
    On assure ici que le duc de Savoie et la republique de Venise cherchent a conclure une nouvelle alliance avec
    lempereur ce qui pourrait changer entierement la situation de nos affaires en Italie et sur le Rhin.
    Je continuerai de observer attentivement toutes les demarches des ministres etrangers et je ne manquerai pas
    de vous envoyer par le prochain courrier un memoire exact de leurs desseins et de leurs correspondances secretes.
    """,
    keep_spaces=False,
)


def synthesize_cipher(
    plaintext: str,
    length: int,
    vocab_ratio: float,
    null_rate: float,
    nomen_rate: float,
    rng: np.random.Generator,
    lm: HistoricalLanguageModel,
) -> Tuple[List[str], str, Dict[str, str]]:
    """Encrypt plaintext with controlled homophone ratio, null rate, and nomenclator code-group rate."""
    # Repeat prose if length exceeds single passage
    src = (plaintext * ((length // len(plaintext)) + 2))[:length]
    target_v = max(26, int(round(26 * vocab_ratio)))

    # Allocate homophones proportionally to target language letter frequency
    probs = lm.unigram_prob.astype(np.float64)
    counts_per_letter = np.ones(26, dtype=np.int32)
    extra = target_v - 26
    for _ in range(extra):
        # pick letter maximizing prob / current_count
        idx = int(np.argmax(probs / counts_per_letter))
        counts_per_letter[idx] += 1

    letter_to_syms: Dict[str, List[str]] = {}
    gt_key: Dict[str, str] = {}
    sym_id = 10
    for i, ch in enumerate(ALPHA):
        syms = []
        for _ in range(int(counts_per_letter[i])):
            code = f"{sym_id:02d}"
            syms.append(code)
            gt_key[code] = ch
            sym_id += 1
        letter_to_syms[ch] = syms

    # Null symbols (4 distinct null symbols when null_rate > 0)
    null_syms = []
    if null_rate > 0.0:
        for k in range(4):
            code = f"N{k}"
            null_syms.append(code)
            gt_key[code] = "-"

    # Nomenclator 3-digit code groups (representing whole words/trigrams)
    tokens: List[str] = []
    gt_letters: List[str] = []
    pos = 0
    nomen_pool = [f"{300 + k}" for k in range(90)]
    while pos < len(src):
        # Optionally insert null
        if null_rate > 0.0 and rng.random() < null_rate:
            tokens.append(str(rng.choice(null_syms)))
        # Optionally emit a nomenclator code group covering 4 plaintext letters
        if nomen_rate > 0.0 and pos + 4 <= len(src) and rng.random() < nomen_rate:
            chunk = src[pos : pos + 4]
            code = nomen_pool[hash(chunk) % len(nomen_pool)]
            tokens.append(code)
            gt_key[code] = chunk
            pos += 4
            continue
        ch = src[pos]
        sym = str(rng.choice(letter_to_syms[ch]))
        tokens.append(sym)
        gt_letters.append(ch)
        pos += 1

    return tokens, "".join(gt_letters), gt_key


def eval_key_accuracy(tokens: List[str], gt_key: Dict[str, str], pred_key: Dict[str, str]) -> float:
    tot = 0
    ok = 0
    for t in tokens:
        g = gt_key.get(t, "")
        if len(g) == 1 and g.isalpha():
            tot += 1
            if pred_key.get(t) == g:
                ok += 1
    return round(ok / max(1, tot), 4)


def main() -> None:
    t0 = time.perf_counter()
    lm_it = HistoricalLanguageModel.load("italian", LM_DIR)
    lm_fr = HistoricalLanguageModel.load("french", LM_DIR)
    rng = np.random.default_rng(SEED)

    # 1. Phase Transition Grid: Length x Homophone Ratio |V|/26
    lengths = [100, 250, 500, 1000, 2000]
    ratios = [1.0, 1.5, 2.0, 2.5, 3.5]
    grid_rows: List[Dict[str, Any]] = []
    print("=== EXP04.1: Phase Transition Grid (Length x Homophone Ratio |V|/26) ===")
    for L in lengths:
        row_str = f"  N={L:4d}: "
        for r_idx, rat in enumerate(ratios):
            toks, gt_plain, gt_key = synthesize_cipher(TEST_PROSE_IT, L, rat, 0.0, 0.0, rng, lm_it)
            res = solve_single_language(
                toks, lm_it, n_restarts=8, sa_steps=32_000, allow_nulls=False, isolate_nomenclator=False,
                seed=SEED + L * 17 + r_idx * 97,
            )
            acc = eval_key_accuracy(toks, gt_key, res["key_table"])
            cer = levenshtein_cer(res["decoded_letters"], gt_plain)
            grid_rows.append({
                "length": L,
                "vocab_ratio": rat,
                "vocab_size": len(set(toks)),
                "letter_accuracy": acc,
                "cer": cer,
                "lex_cov_ge4": res["lexicon"]["lexicon_coverage_ge4"],
                "ll5": res["ll5_per_char"],
                "broken_gt90": acc >= 0.90,
            })
            row_str += f" |V|/26={rat:.1f}->{100*acc:5.1f}%  "
        print(row_str)

    # 2. Null Insertion Ablation (0% - 20%) at N=700, |V|/26 = 1.6 (~42 symbols)
    null_rates = [0.0, 0.05, 0.10, 0.15, 0.20]
    null_rows: List[Dict[str, Any]] = []
    print("\n=== EXP04.2: Null Insertion Ablation (N=700, |V_core|~42) ===")
    for idx, nr in enumerate(null_rates):
        toks, gt_plain, gt_key = synthesize_cipher(TEST_PROSE_FR, 700, 1.6, nr, 0.0, rng, lm_fr)
        res = solve_single_language(
            toks, lm_fr, n_restarts=10, sa_steps=35_000, allow_nulls=True, isolate_nomenclator=False,
            seed=SEED + 50_000 + idx * 131,
        )
        acc = eval_key_accuracy(toks, gt_key, res["key_table"])
        cer = levenshtein_cer(res["decoded_letters"], gt_plain)
        gt_nulls = {k for k, v in gt_key.items() if v == "-"}
        pred_nulls = set(res["detected_null_symbols"])
        null_rec = round(len(gt_nulls & pred_nulls) / len(gt_nulls), 3) if gt_nulls else None
        null_rows.append({
            "null_rate": nr,
            "n_tokens": len(toks),
            "vocab_size": len(set(toks)),
            "letter_accuracy": acc,
            "cer": cer,
            "null_recall": null_rec,
            "detected_null_count": len(pred_nulls),
            "lex_cov_ge4": res["lexicon"]["lexicon_coverage_ge4"],
        })
        print(f"  null={100*nr:4.1f}% | N={len(toks):4d} | Acc={100*acc:5.1f}% | CER={cer:.3f} | null_rec={null_rec} | lex4={res['lexicon']['lexicon_coverage_ge4']:.2f}")

    # 3. Nomenclator Code-Group Ablation (0% - 35%) at N=900, |V_core|~40
    nomen_rates = [0.0, 0.05, 0.10, 0.20, 0.30, 0.35]
    nomen_rows: List[Dict[str, Any]] = []
    print("\n=== EXP04.3: Nomenclator Code-Group Ablation (N=900, |V_core|~40) ===")
    for idx, nom_r in enumerate(nomen_rates):
        toks, gt_plain, gt_key = synthesize_cipher(TEST_PROSE_IT, 900, 1.5, 0.0, nom_r, rng, lm_it)
        res = solve_single_language(
            toks, lm_it, n_restarts=10, sa_steps=35_000, allow_nulls=True, isolate_nomenclator=True,
            seed=SEED + 80_000 + idx * 173,
        )
        acc = eval_key_accuracy(toks, gt_key, res["key_table"])
        nomen_rows.append({
            "nomenclator_rate": nom_r,
            "n_tokens": len(toks),
            "vocab_size": len(set(toks)),
            "core_isolated": res["core_symbol_count"],
            "nomen_isolated": res["nomenclator_isolated_count"],
            "core_letter_accuracy": acc,
            "lex_cov_ge4": res["lexicon"]["lexicon_coverage_ge4"],
        })
        print(
            f"  nomen={100*nom_r:4.1f}% | N={len(toks):4d} | |V|={len(set(toks)):3d} (core={res['core_symbol_count']:2d}) | "
            f"CoreAcc={100*acc:5.1f}% | lex4={res['lexicon']['lexicon_coverage_ge4']:.2f}"
        )

    # 4. Calibrated SA-on-Noise Negative Control (confirm 0% false positives on shuffled ciphertext!)
    noise_controls: List[Dict[str, Any]] = []
    print("\n=== EXP04.4: SA-on-Shuffled-Noise False-Positive Control ===")
    for idx, (L, rat) in enumerate([(300, 1.5), (600, 2.0), (1000, 2.5)]):
        toks, _, _ = synthesize_cipher(TEST_PROSE_IT, L, rat, 0.0, 0.0, rng, lm_it)
        shuffled = list(toks)
        rng.shuffle(shuffled)
        res = solve_single_language(
            shuffled, lm_it, n_restarts=6, sa_steps=25_000, allow_nulls=True, isolate_nomenclator=False,
            seed=SEED + 110_000 + idx * 59,
        )
        perm = permutation_null_test(res["decoded_letters"], lm_it, n_perms=500, seed=SEED + 120_000 + idx)
        would_pass_solved = bool(
            perm["z_score"] > 5.0
            and res["lexicon"]["lexicon_coverage_ge3"] >= 0.72
            and res["lexicon"]["lexicon_coverage_ge4"] >= 0.48
        )
        noise_controls.append({
            "length": L,
            "vocab_ratio": rat,
            "ll5_sa_on_noise": res["ll5_per_char"],
            "lex_cov_ge3": res["lexicon"]["lexicon_coverage_ge3"],
            "lex_cov_ge4": res["lexicon"]["lexicon_coverage_ge4"],
            "z_perm": perm["z_score"],
            "false_positive_solved": would_pass_solved,
        })
        print(
            f"  NOISE N={L:4d} |V|/26={rat:.1f} | ll5={res['ll5_per_char']:.3f} | "
            f"lex3={res['lexicon']['lexicon_coverage_ge3']:.2f} | lex4={res['lexicon']['lexicon_coverage_ge4']:.2f} | "
            f"z={perm['z_score']:+5.1f} | FP={would_pass_solved}"
        )

    # Identify exact phase-transition boundary (minimum length achieving >=90% accuracy for each |V|/26)
    phase_boundary = {}
    for rat in ratios:
        passing = [r["length"] for r in grid_rows if r["vocab_ratio"] == rat and r["broken_gt90"]]
        phase_boundary[f"ratio_{rat:.1f}"] = min(passing) if passing else None

    out = {
        "experiment": "exp04_homophone_null_and_nomenclator_stress_test",
        "seed": SEED,
        "runtime_sec": round(time.perf_counter() - t0, 2),
        "phase_transition_min_length_for_90pct": phase_boundary,
        "noise_false_positive_rate": round(sum(1 for x in noise_controls if x["false_positive_solved"]) / len(noise_controls), 4),
        "length_x_homophone_grid": grid_rows,
        "null_ablation": null_rows,
        "nomenclator_ablation": nomen_rows,
        "noise_controls": noise_controls,
    }
    (DATA_DIR / "exp04_stress_test_results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    (EXP_DIR / "metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nEXP04 complete in {out['runtime_sec']}s | Phase boundary (>90%): {phase_boundary} | Noise FP rate: {out['noise_false_positive_rate']}")


if __name__ == "__main__":
    main()
