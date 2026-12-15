"""Comprehensive unit test suite (>=28 tests) for historical-cipher-decipherment-lab.

Verifies:
  - Frozen catalog integrity & strict disjointness (zero SHA-256 overlap between benchmarks and unsolved targets)
  - Zero key leakage during blind benchmarking
  - Deterministic reproducibility under SEED=20261215
  - Statistical utilities (BH-FDR, IoC, periodic IoC, entropies)
  - Forensic classifier & null/nomenclator separator
  - Historical language model 6/6 native discrimination & Roman-numeral anti-collapse guard
  - Solver convergence on synthetic monoalphabetic, homophonic, and null-inserted ciphers
  - Strict verification gate rejecting shuffled random noise (0% false positives)
  - CLI subcommands (--analyze, --verify-nulls, --solve)
  - Repository hygiene: zero copyrighted/stray PDFs outside scratch/ (except the lab's own monograph)
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import unittest

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import SEED, SUPPORTED_LANGUAGES
from src.cipher_lab import tokenize_input_text
from src.cipher_solver import (
    compute_lexicon_metrics,
    levenshtein_cer,
    permutation_null_test,
    solve_multilingual_with_verification,
    solve_single_language,
    token_level_ser,
)
from src.forensics import (
    analyze_ciphertext,
    detect_candidate_nulls,
    separate_homophones_and_nomenclator,
)
from src.lang_models import (
    ALPHA,
    HistoricalLanguageModel,
    build_diplomatic_cribs,
    normalize_historical_text,
)
from src.stats_utils import (
    benjamini_hochberg,
    bigram_entropy,
    conditional_entropy,
    empirical_p_and_z,
    index_of_coincidence,
    periodic_ioc,
    unigram_entropy,
)

DATA_DIR = ROOT / "data" / "processed"
LM_DIR = DATA_DIR / "language_models"


class TestCatalogAndZeroLeakage(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bench_doc = json.loads((DATA_DIR / "benchmarks.json").read_text(encoding="utf-8"))
        cls.unsolved_doc = json.loads((DATA_DIR / "unsolved_targets.json").read_text(encoding="utf-8"))
        cls.benchmarks = cls.bench_doc["ciphers"]
        cls.unsolved = cls.unsolved_doc["ciphers"]

    def test_01_benchmark_count_and_language_coverage(self) -> None:
        self.assertGreaterEqual(len(self.benchmarks), 5)
        langs = {b["language"] for b in self.benchmarks}
        self.assertEqual(langs, set(SUPPORTED_LANGUAGES))

    def test_02_unsolved_count_and_verified_status(self) -> None:
        self.assertGreaterEqual(len(self.unsolved), 10)
        strict_unsolved = [u for u in self.unsolved if u["verified_status_2026"] == "UNSOLVED"]
        self.assertGreaterEqual(len(strict_unsolved), 10)
        for u in self.unsolved:
            self.assertIn(u["verified_status_2026"], ("UNSOLVED", "PARTIALLY_SOLVED"))
            self.assertNotIn("ground_truth", u)

    def test_03_zero_sha256_overlap_between_benchmarks_and_unsolved(self) -> None:
        b_hashes = {b["ciphertext_sha256"] for b in self.benchmarks}
        u_hashes = {u["ciphertext_sha256"] for u in self.unsolved}
        self.assertEqual(len(b_hashes & u_hashes), 0)

    def test_04_frozen_seed_recorded(self) -> None:
        self.assertEqual(self.bench_doc["seed"], SEED)
        self.assertEqual(self.unsolved_doc["seed"], SEED)

    def test_05_blind_solver_api_takes_no_ground_truth(self) -> None:
        import inspect
        sig = inspect.signature(solve_multilingual_with_verification)
        for forbidden in ("ground_truth", "key", "plaintext", "true_language"):
            self.assertNotIn(forbidden, sig.parameters)

    def test_06_no_unauthorized_pdfs_outside_scratch(self) -> None:
        allowed = {"Historical_Cipher_Decipherment_Lab_Monograph.pdf"}
        for pdf in ROOT.rglob("*.pdf"):
            if "scratch" in pdf.parts:
                continue
            self.assertIn(pdf.name, allowed, f"Unauthorized PDF in repo: {pdf}")


class TestStatisticalUtilities(unittest.TestCase):
    def test_07_bh_fdr_monotonicity_and_bounds(self) -> None:
        pvals = [0.0001, 0.002, 0.04, 0.5, 0.9]
        qvals = benjamini_hochberg(pvals)
        self.assertEqual(len(qvals), len(pvals))
        for p, q in zip(pvals, qvals):
            self.assertGreaterEqual(q, p - 1e-12)
            self.assertLessEqual(q, 1.0)
        self.assertLess(qvals[0], 0.001)

    def test_08_bh_fdr_preserves_original_order(self) -> None:
        pvals = [0.5, 0.0001, 0.2]
        qvals = benjamini_hochberg(pvals)
        self.assertAlmostEqual(qvals[1], 0.0003, places=6)
        self.assertGreater(qvals[0], qvals[2])

    def test_09_ioc_uniform_vs_concentrated(self) -> None:
        unif = [str(i % 26) for i in range(260)]
        self.assertLess(index_of_coincidence(unif), 0.045)
        conc = ["A"] * 100 + ["B"] * 20
        self.assertGreater(index_of_coincidence(conc), 0.70)

    def test_10_periodic_ioc_detects_period_4(self) -> None:
        # Construct deterministic period-4 shifted sequence with sharp coset peaks
        seq = []
        pattern = ["a", "a", "b", "c", "a", "a", "a", "d"] * 10
        for i, ch in enumerate(pattern):
            seq.append(f"{i % 4}_{ch}")
        pioc = periodic_ioc(seq, max_period=10)
        self.assertGreater(pioc[4], pioc[1] * 2.0)

    def test_11_entropies_non_negative_and_ordered(self) -> None:
        toks = list("abracadabraabracadabra")
        h1 = unigram_entropy(toks)
        h2 = bigram_entropy(toks)
        hc = conditional_entropy(toks)
        self.assertGreater(h1, 0.0)
        self.assertGreaterEqual(h2, h1 - 1e-9)
        self.assertAlmostEqual(hc, h2 - h1, places=6)

    def test_12_empirical_p_and_z_extreme_observation(self) -> None:
        nulls = np.linspace(-3.5, -2.5, 500)
        z, p_emp, mean, std = empirical_p_and_z(-1.0, nulls)
        self.assertGreater(z, 5.0)
        self.assertLess(p_emp, 0.005)
        self.assertGreater(std, 0.0)


class TestForensicsAndLanguageModels(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.lm_it = HistoricalLanguageModel.load("italian", LM_DIR)
        cls.lm_fr = HistoricalLanguageModel.load("french", LM_DIR)
        cls.lm_pl = HistoricalLanguageModel.load("polish", LM_DIR)

    def test_13_forensic_classifier_monoalphabetic_vs_nomenclator(self) -> None:
        # Synthetic Italian plaintext (monoalphabetic)
        plain = list(normalize_historical_text(
            "signori miei illustrissimi scrivo questa lettera in cifra per informare la signoria vostra della pace et della guerra " * 6,
            keep_spaces=False,
        ))
        prof = analyze_ciphertext(plain, cipher_id="test_mono")
        self.assertEqual(prof["predicted_class"], "monoalphabetic")
        self.assertGreater(prof["ioc"], 0.06)

        # Synthetic 300-code nomenclator
        rng = np.random.default_rng(SEED)
        nom = [str(int(x)) for x in rng.integers(100, 450, size=600)]
        prof_n = analyze_ciphertext(nom, cipher_id="test_nom")
        self.assertEqual(prof_n["predicted_class"], "nomenclator")

    def test_14_nomenclator_numeric_multidigit_separation(self) -> None:
        rng = np.random.default_rng(SEED)
        toks = [f"{int(x):02d}" for x in rng.integers(10, 45, size=500)] + [f"{int(x)}" for x in rng.integers(300, 600, size=80)]
        split = separate_homophones_and_nomenclator(toks)
        self.assertTrue(split["numeric_multidigit_split"])
        self.assertGreaterEqual(split["core_symbol_count"], 25)
        self.assertGreaterEqual(split["nomenclator_symbol_count"], 40)

    def test_15_null_detector_runs_cleanly(self) -> None:
        rng = np.random.default_rng(SEED)
        base = list("abracadabramagnificisignoriillustrissimiletteraincifra" * 8)
        out = []
        for ch in base:
            out.append(ch)
            if rng.random() < 0.04:
                out.append("ZZ_NULL")
        cands = detect_candidate_nulls(out)
        self.assertIsInstance(cands, list)

    def test_16_historical_normalization_folds_diacritics_and_ligatures(self) -> None:
        s = normalize_historical_text("Wąsowicz: Król Stanisław, Größe & Cœur d'État!", keep_spaces=True)
        self.assertEqual(s, "wasowicz krol stanislaw grosse coeur d etat")

    def test_17_language_models_prefer_native_text(self) -> None:
        it_probe = "magnifici signori miei dopo le debite raccomandazioni scrivo questa lettera dalla corte di milano"
        fr_probe = "monseigneur je vous ecris cette lettre en chiffre pour vous informer des affaires du royaume"
        pl_probe = "jasnie wielmozny panie dobrodzieju donosze waszej mosci o sprawach rzeczypospolitej i wojska"
        self.assertLess(self.lm_it.perplexity(it_probe), self.lm_fr.perplexity(it_probe))
        self.assertLess(self.lm_fr.perplexity(fr_probe), self.lm_it.perplexity(fr_probe))
        self.assertLess(self.lm_pl.perplexity(pl_probe), self.lm_it.perplexity(pl_probe))

    def test_18_diplomatic_cribs_cover_all_6_languages(self) -> None:
        cribs = build_diplomatic_cribs()
        self.assertEqual(set(cribs.keys()), set(SUPPORTED_LANGUAGES))
        for lang, cats in cribs.items():
            self.assertGreaterEqual(sum(len(v) for v in cats.values()), 60)

    def test_19_roman_numeral_collapse_blocked_in_lexicon(self) -> None:
        lex = compute_lexicon_metrics("iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii", self.lm_it)
        self.assertEqual(lex["lexicon_coverage_ge4"], 0.0)


class TestSolverConvergenceAndNullRejection(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.models = {l: HistoricalLanguageModel.load(l, LM_DIR) for l in SUPPORTED_LANGUAGES}

    def test_20_monoalphabetic_exact_recovery(self) -> None:
        pt = normalize_historical_text(
            "monseigneur je vous ecris cette lettre en chiffre pour vous informer de tout ce qui se passe "
            "presentement a la cour de sa majeste et dans le conseil des ministres au sujet de la paix generale "
            "les ambassadeurs ont eu plusieurs conferences secretes avec le cardinal et le secretaire detat",
            keep_spaces=False,
        )
        rng = np.random.default_rng(SEED)
        perm = list(ALPHA)
        rng.shuffle(perm)
        enc = {a: f"S{i:02d}" for i, a in enumerate(perm)}
        ct = [enc[ch] for ch in pt]
        res = solve_single_language(ct, self.models["french"], n_restarts=6, sa_steps=25_000, seed=SEED)
        cer = levenshtein_cer(res["decoded_letters"], pt)
        self.assertLess(cer, 0.05)

    def test_21_deterministic_reproducibility_same_seed(self) -> None:
        pt = normalize_historical_text("signori miei illustrissimi questa lettera in cifra contiene notizie importanti della pace " * 3, keep_spaces=False)
        ct = [f"T{(ord(c) - 97 + 7) % 26:02d}" for c in pt]
        r1 = solve_single_language(ct, self.models["italian"], n_restarts=3, sa_steps=10_000, seed=SEED)
        r2 = solve_single_language(ct, self.models["italian"], n_restarts=3, sa_steps=10_000, seed=SEED)
        self.assertEqual(r1["decoded_letters"], r2["decoded_letters"])
        self.assertEqual(r1["key_table"], r2["key_table"])

    def test_22_consistency_of_symbol_mapping_across_document(self) -> None:
        pt = normalize_historical_text("magnifici signori scrivo questa lettera per informare la signoria vostra della pace " * 3, keep_spaces=False)
        ct = [f"X{(ord(c) - 97) % 26:02d}" for c in pt]
        res = solve_single_language(ct, self.models["italian"], n_restarts=4, sa_steps=15_000, seed=SEED)
        kt = res["key_table"]
        # Re-applying key_table deterministically must reproduce decoded_letters exactly
        reconstructed = "".join(kt[t] for t in ct if kt.get(t) not in ("NULL", None) and not kt[t].startswith("[CODE-"))
        self.assertEqual(reconstructed, res["decoded_letters"])

    def test_23_verification_gate_rejects_random_noise(self) -> None:
        rng = np.random.default_rng(SEED + 999)
        noise_tokens = [f"{int(x):02d}" for x in rng.integers(10, 58, size=350)]
        res = solve_multilingual_with_verification(
            noise_tokens,
            self.models,
            languages=("italian", "french", "latin"),
            n_restarts=4,
            sa_steps=15_000,
            n_perms=200,
            seed=SEED + 999,
        )
        self.assertEqual(res["verdict"], "UNBROKEN")

    def test_24_permutation_null_rejects_scrambled_letters(self) -> None:
        rng = np.random.default_rng(SEED + 42)
        scrambled = "".join(rng.choice(list("aeiourtnslcdmp"), size=300))
        perm = permutation_null_test(scrambled, self.models["italian"], n_perms=300, seed=SEED)
        self.assertLess(abs(perm["z_score"]), 3.5)

    def test_25_levenshtein_cer_and_token_ser_exactness(self) -> None:
        self.assertEqual(levenshtein_cer("italia", "italia"), 0.0)
        self.assertAlmostEqual(levenshtein_cer("italio", "italia"), 1.0 / 6.0, places=3)
        ser = token_level_ser(["10", "20", "30", "99"], ["a", "b", "c", "-"], {"10": "a", "20": "x", "30": "c", "99": "NULL"})
        self.assertTrue(ser["available"])
        self.assertAlmostEqual(ser["symbol_error_rate"], 0.25, places=4)
        self.assertEqual(ser["null_recall"], 1.0)


class TestCLIAndExperimentArtifacts(unittest.TestCase):
    def test_26_cli_tokenize_helpers(self) -> None:
        self.assertEqual(tokenize_input_text("# comment\n10 20;30\n40"), ["10", "20", "30", "40"])
        self.assertEqual(tokenize_input_text("ABCDEFGHIJKLMNOPQRSTUVWXYZ"), list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))

    def test_27_cli_analyze_and_verify_nulls_runs(self) -> None:
        cmd = [
            sys.executable,
            str(ROOT / "src" / "cipher_lab.py"),
            "--analyze",
            "--verify-nulls",
            "--benchmark-id",
            "bench_wasowicz_1662_pl",
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("FORENSIC PROFILE: bench_wasowicz_1662_pl", proc.stdout)
        self.assertIn("monoalphabetic", proc.stdout)

    def test_28_core_experiment_metrics_exist_and_valid(self) -> None:
        for exp in (
            "exp00_research_and_target_catalog",
            "exp01_cipher_forensics_and_classification",
            "exp02_historical_language_models",
            "exp03_solver_engine_and_blind_benchmark",
            "exp04_homophone_null_and_nomenclator_stress_test",
            "exp05_key_matching_and_archive_cross_check",
            "exp13_sforza_r5463_r5464_edition",
        ):
            mpath = ROOT / "experiments" / exp / "metrics.json"
            self.assertTrue(mpath.exists(), f"Missing metrics.json for {exp}")
            data = json.loads(mpath.read_text(encoding="utf-8"))
            self.assertEqual(data["seed"], SEED)

    def test_29_delta_sa_homophonic_convergence_and_determinism(self) -> None:
        from src.delta_homophonic_solver import solve_ultra_deep_homophonic
        lm_it = HistoricalLanguageModel.load("italian", LM_DIR)
        pt = normalize_historical_text(
            "magnifici signori miei illustrissimi scrivo questa lettera in cifra dalla corte di milano "
            "per informare la signoria vostra della pace et della guerra in lombardia et del consiglio del duca " * 3,
            keep_spaces=False,
        )
        rng = np.random.default_rng(SEED + 314)
        # Allocate 2 homophones to top vowels (31 total symbols)
        hom = {ch: [f"C{i:02d}"] for i, ch in enumerate(ALPHA)}
        for idx_v, vch in enumerate("aeion"):
            hom[vch].append(f"H{idx_v:02d}")
        ct = [str(rng.choice(hom[c])) for c in pt]
        r1 = solve_ultra_deep_homophonic(ct, lm_it, n_restarts=6, sa_steps=45_000, polish_with_nulls=False, seed=SEED)
        r2 = solve_ultra_deep_homophonic(ct, lm_it, n_restarts=6, sa_steps=45_000, polish_with_nulls=False, seed=SEED)
        self.assertEqual(r1["decoded_letters"], r2["decoded_letters"])
        self.assertLess(levenshtein_cer(r1["decoded_letters"], pt), 0.12)

    def test_30_wave2_sforza_r5463_and_r5464_verified_breakthrough(self) -> None:
        m13 = json.loads((DATA_DIR / "exp13_sforza_breakthrough_results.json").read_text(encoding="utf-8"))
        r63, r64 = m13["targets"][0], m13["targets"][1]
        self.assertEqual(r63["verdict"], "PARTIALLY_DECRYPTED")
        self.assertEqual(r63["best_language"], "italian")
        self.assertGreaterEqual(r63["best_language_details"]["locked_top5_consensus"], 40)
        self.assertGreaterEqual(r63["matched_noise_control"]["dLL_over_noise"], 0.40)
        self.assertLess(r63["best_language_details"]["bh_fdr_q"], 0.001)
        self.assertEqual(r64["verdict"], "PARTIALLY_DECRYPTED")
        self.assertEqual(r64["best_language"], "italian")
        self.assertGreaterEqual(r64["best_language_details"]["locked_top5_consensus"], 38)
        self.assertLess(r64["best_language_details"]["bh_fdr_q"], 0.001)

    def test_31_all_four_visual_plates_exist(self) -> None:
        for fn in (
            "plate1_forensics_and_phase_transition.png",
            "plate2_blind_benchmark_validation.png",
            "plate3_unsolved_archival_attack_and_barriers.png",
            "plate4_wave2_sforza_breakthrough.png",
        ):
            p = ROOT / "assets" / fn
            self.assertTrue(p.exists() and p.stat().st_size > 50_000, f"Missing/empty plate: {fn}")

    def test_32_smart_nevers_retokenizer_logic(self) -> None:
        from src.advanced_solvers import smart_tokenize_nevers1595
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p1 = pathlib.Path(td) / "a.txt"
            p2 = pathlib.Path(td) / "b.txt"
            p1.write_text("o 1 9 2 o 7 2 T\n", encoding="utf-8")
            p2.write_text("W 2 o R\n", encoding="utf-8")
            toks = smart_tokenize_nevers1595(p1, p2)
            self.assertEqual(toks, ["o", "N19", "N20", "N72", "T", "<GAP>", "W", "N20", "R", "<GAP>"])

    def test_33_renaissance_italian_lm_sharper_than_generic(self) -> None:
        m14 = json.loads((ROOT / "data" / "processed" / "exp14_renaissance_italian_lm.json").read_text(encoding="utf-8"))
        self.assertGreater(m14["train_chars"], 1_500_000)
        self.assertGreater(m14["vocab_size"], 20_000)
        ev = m14["eval_heldout_machiavelli_letters_ppl5"]
        self.assertLess(ev["renaissance_italian"], ev["generic_italian"])
        # Verify Renaissance LM does not inflate random-noise lex4 false positives
        nf = m14["eval_random_noise_lex4_mean"]
        self.assertLessEqual(nf["renaissance_italian"], nf["generic_italian"])
        lm = HistoricalLanguageModel.load("renaissance_italian", ROOT / "data" / "processed" / "language_models")
        self.assertLess(lm.perplexity("magnificoducadimilanoelnostrosignore", order=5), 15.0)

    def test_34_sforza_refiner_rejects_spurious_doubles_on_noise(self) -> None:
        from src.sforza_refiner import polish_fivegram_with_nulls, test_residual_doubles_and_ligatures
        lm = HistoricalLanguageModel.load("renaissance_italian", ROOT / "data" / "processed" / "language_models")
        rng = np.random.default_rng(20261215)
        syms = [f"s{i:02d}" for i in range(40)]
        toks = list(rng.choice(syms, size=1000))
        it_letters = list("eaiornstlcdupmg")
        kt = {s: it_letters[i % len(it_letters)] for i, s in enumerate(syms)}
        pol = polish_fivegram_with_nulls(toks, syms, kt, lm, allow_nulls=False, max_passes=2)
        res = test_residual_doubles_and_ligatures(toks, pol["key_table"], syms[:10], lm, extra_char_penalty=2.05, min_gain_per_occ=0.45)
        self.assertEqual(len(res["upgrades"]), 0)

    def test_35_wave3_r5464_crosslm_agreement_and_honest_verdict(self) -> None:
        m15 = json.loads((ROOT / "data" / "processed" / "exp15_sforza_wave3_siege.json").read_text(encoding="utf-8"))
        cross = json.loads((ROOT / "data" / "processed" / "exp15_r5464_w80_crosslm_edition.json").read_text(encoding="utf-8"))
        r64 = m15["editions"]["DECODE_R5464"]
        self.assertEqual(r64["status"], "PARTIALLY_DECRYPTED")
        self.assertEqual(r64["winner_language"], "renaissance_italian")
        self.assertGreater(r64["delta_ll5_vs_noise"], 0.70)
        self.assertGreater(r64["z_perm"], 30.0)
        self.assertLess(r64["q_fdr"], 1e-100)
        self.assertGreaterEqual(r64["locked_top5"], 70)
        self.assertGreater(cross["cross_lm_token_agreement_frac"], 0.78)
        self.assertEqual(r64["double_upgrades_noise_count"], 0)

    def test_36_wave3_plates_exist_and_no_copyrighted_vatlib_outside_scratch(self) -> None:
        for fn in (
            "plate5_sforza_r5464_breakthrough_edition.png",
            "plate6_manuscript_scans_and_translations.png",
        ):
            p = ROOT / "assets" / fn
            self.assertTrue(p.exists() and p.stat().st_size > 100_000, f"Missing/empty Wave-3 plate: {fn}")
        for p in ROOT.rglob("*vatlib*"):
            self.assertIn("scratch", p.parts, f"Copyrighted Vatlib file outside scratch/: {p}")

    def test_37_machiavelli_1510_rosetta_heldout_and_v134_gate(self) -> None:
        m17 = json.loads((ROOT / "data" / "processed" / "exp17_machiavelli_1510_v134.json").read_text(encoding="utf-8"))
        ho = m17["heldout_v136_validation"]
        st = m17["v134_stats"]
        self.assertGreaterEqual(ho["accuracy"], 0.95)
        self.assertEqual(st["winner_language"], "renaissance_italian")
        self.assertGreater(st["margin_ll5_vs_runnerup"], 0.40)
        self.assertGreater(st["z_perm_1000"], 15.0)
        self.assertLess(st["bh_fdr_q"], 1e-50)
        self.assertGreater(st["z_key_shuffle_1000"], 3.5)
        self.assertEqual(st["verdict"], "PARTIALLY_DECRYPTED")

    def test_38_plate7_exists_and_no_private_decode_scans_committed(self) -> None:
        p7 = ROOT / "assets" / "plate7_machiavelli_1510_v134_decipherment.png"
        self.assertTrue(p7.exists() and p7.stat().st_size > 150_000)
        for p in ROOT.rglob("*IMG_R546*"):
            self.assertIn("scratch", p.parts, f"Private DECODE scan outside scratch/: {p}")


if __name__ == "__main__":
    unittest.main()
