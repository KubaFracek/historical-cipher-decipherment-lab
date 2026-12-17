# Historical Cipher Decipherment Lab — Technical Report (`EXP00`–`EXP40`)

**Author:** Jakub Frąckiewicz · **Frozen Seed:** `20261215` · **Date:** 15 December 2026

---

## Overview

**[EXP35 · A secret league of Milan, the King of Sicily and the Pope](docs/sforza_r5464.md), 17 December 2026.** The [decoder](experiments/exp35_sforza_r5464/run.py) applies ms. Albertoni 97, f. 75r, the sheet of EXP29 and EXP32, to the two pages of R5464. A letter-pair model built only from the EXP29 letters scores the decode at −2.37 a letter, against −2.96 for the best of 200 shuffled keys. Our letters agree at 0.83 with the earlier text made from the ciphertext alone. Sender and date are inferences, and a few places stay doubtful. The transcription was not repeated blind.

**[EXP42 · Five letters from Genoa on the Doge and the King of France](docs/sforza_fiesco.md), 17 December 2026.** Sign family L of cart. 1598 (R5564, R5565, upper slip of R5582, R5583, R5584), CypherSolver catalogue 2639. prabal-rje first decoded the family from the ciphertext, without word division (PR 825); we did not use his key. Ours comes from simulated annealing on four-letter runs of Renaissance Italian, with rare signs, word signs and nulls set by hand. The [decoder](experiments/exp42_sforza_fiesco/run.py) gives 797 words, of which five signs or words stay unexplained. Letter pairs of five other Sforza editions score the key at −2.36 a letter, against −3.29 for the best of 200 shuffled keys. A key solved from R5565, R5582 and R5584 only agrees with the full key at 473 of 479 signs of R5564 and 429 of 432 of R5583; the sign shapes, word signs and nulls had been settled on all five letters. The date, 1457–58, and the people are inferences. The lower slip of R5582 is in another cipher. The second pass over the images was not blind. In the same review a name in clear in R5449, *Crastino*, was corrected to *ciascuno*.

**[EXP41 · Antonio de Leyva, 1529: first transcription](docs/leyva_1529.md), 17 December 2026.** Work in progress, nothing deciphered. The coded runs on page 1 of R5485 (Leyva to Count Ludovico Belgioioso, Milan, 23 January 1529, a copy) are transcribed as 278 signs of 91 kinds ([tokens](experiments/exp41_leyva_1529/r5485_p1_tokens.txt)). A third carry a superscript number, always the same number for the same shape (t5, L17, d27...), most likely code-list entries also used, with many more numbers, in R5482. The rest are a few letter shapes with marks (cross above, stroke after, ticks below), which may be a syllabic cipher; that is not yet tested. R5482 is transcribed too (316 signs, two thirds code groups, no clear text); the two letters share no code group, and two short letters are not enough to rebuild a code list of this size, so the family waits for more letters in the same key or for the key itself.

**[EXP40 · A second transcription for three Bologna letters](docs/sforza_second_check.md), 17 December 2026.** CypherSolver keeps our readings of R5528, R5579 and R5488 (`nicolobologna1472`) at *read in part*: one reader, no second transcription. prabal-rje's earlier transcription of the same images was aligned with ours by [`run.py`](experiments/exp40_sforza_second_check/run.py). It gives the same sign at 93.1% of R5528, 93.0% and 91.3% of the two pages of R5579 and 88.1% of R5488. Most differences fall in a few classes: he reads the closed loop with a middle stem (A2, *a*) as r, and two nulls of the key sheet's null line as letters. In R5528 every isolated difference, and samples of each class, were looked at on the image, and all support our signs ([verdicts](experiments/exp40_sforza_second_check/adjudication_r5528.tsv)). One sign, a bare 3 in *d[e] questo*, stays open. On page 1 of R5579 the places where his sign stands against ours were checked too ([verdicts](experiments/exp40_sforza_second_check/adjudication_r5579.tsv)), and they show an interlinear *u* in *augumento* that his list leaves out. Every other difference in R5579, and every place he left open, was checked afterwards: two rest on sense (an h and a cross written in one stroke, and an o under an ink blot), and the *e* of *mezo* is a second interlinear letter he leaves out. In R5488 every difference and every one-sided place was checked as well ([verdicts](experiments/exp40_sforza_second_check/adjudication_r5488.tsv)): all support our reading, eight of them by sense (blotted or cramped signs and nulls), and two consistent differences come from his reading of the key (⊢ as t where the sheet gives b).

**[EXP39 · Seven letters from Sarzana on Florence, Genoa and Corsica](docs/sforza_sarzana.md), 17 December 2026.** R5562, sign family B of cart. 1598, was solved from the ciphertext alone with simulated annealing on four-letter runs of Renaissance Italian; a few values were set by hand from the words. The same key then read R5572, R5573 (two letters), R5575, R5576 and R5577, adding only a lone cross for *b*, a plain *n* for *v* and five nulls. The [decoder](experiments/exp39_sforza_sarzana/run.py) gives Italian for 3,712 signs; a few words are flagged as not understood. Letter pairs of five other Sforza editions score the key at −2.39 a letter, against −3.42 for the best of 200 shuffled keys. CypherSolver had solved the family first (`targets/sarzana1477`, 15 Nov 2026); we found that after our readings were made and used none of it, so this is an independent second reading. New here are the second letter of R5573, *Zenoa* for the first reading's *Seno*, several resolved words and a dating argument (Piero di Cosimo, John of Anjou and Giovanni Cossa alive) for 1464–1468 rather than 1477–1479. R5586 is not read here. The transcriptions were not repeated blind.

**[EXP38 · A letter on peace and a march from Basel](docs/sforza_basilea.md), 17 December 2026.** R5462 was solved from the ciphertext alone with simulated annealing on four-letter runs of Renaissance Italian; the rare signs were set by hand from the words. The writer's word stops, kept in the sign list, cut the decode into real words. The [decoder](experiments/exp38_sforza_basilea/run.py) gives Italian for all 427 clear signs. Letter pairs of four other Sforza editions score the key at −2.32 a letter, against −3.24 for the best of 200 shuffled keys. Three code signs stay unexplained. The transcription was not repeated blind.

**[EXP37 · Two letters on the Pope, the Medici and the Swiss](docs/sforza_verulano.md), 17 December 2026.** R5500 was solved from the ciphertext alone: simulated annealing on four-letter runs of Renaissance Italian, with several signs allowed for each letter. The same table then read R5553. The [decoder](experiments/exp37_sforza_verulano/run.py) gives Italian for 1,911 clear signs. Letter pairs of three other Sforza editions score the key at −2.35 a letter, against −3.42 for the best of 200 shuffled keys. Six code signs stand for people or places, and four of them are not explained. R5553 has lost its right edge and part of its foot. The transcription was not repeated blind.

**[EXP36 · A summary of articles for hired captains](docs/sforza_summario.md), 17 December 2026.** R5493 was solved from the ciphertext alone with simulated annealing on four-letter runs of Renaissance Italian; the last values were set by hand from the words. The [decoder](experiments/exp36_sforza_summario/run.py) gives continuous Italian for all 611 clear signs. Letter pairs of three other Sforza editions score it at −2.52 a letter, against −3.23 for the best of 200 shuffled keys. Three code signs stay unexplained. The transcription was not repeated blind.

**[EXP34 · Two slips on the galleys of Genoa and Provence](docs/sforza_galee.md), 17 December 2026.** The [decoder](experiments/exp34_sforza_galee/run.py) applies the key sheet of EXP33 to R5459 and R5460, with its nulls and three of its word signs. A letter-pair model built only from the EXP33 letters scores the decode at −2.56 a letter, against −3.71 for the best of 200 shuffled keys. The slips give day and month but no year and no name. The transcription was not repeated blind.

**[EXP33 · Three letters of Blasio de Gradi](docs/sforza_blasio.md), 17 December 2026.** The [decoder](experiments/exp33_sforza_blasio/run.py) applies a key sheet of ms. Albertoni 97 (DECODE R2853, image P97, left page) to R5391, R5568 (first slip) and R5574. The decode of R5391 has a likeness of 0.966 to the decipherment that a hand of the time wrote under it; the best of 200 shuffled keys reaches 0.242. The other two slips of R5568 are in other ciphers and are not read. The transcription was not repeated blind.

**[EXP32 · Federico of Urbino to the Duke of Milan](docs/sforza_r5465.md), 17 December 2026.** The [decoder](experiments/exp32_sforza_r5465/run.py) applies ms. Albertoni 97, f. 75r, the sheet of EXP29, to the three pages of R5465. A letter-pair model built only from the EXP29 letters scores the decode at −2.41 a letter, against −3.36 for the best of 200 shuffled keys. One marginal note stays partly unread, and Federico's name is an inference. The transcription was not repeated blind.

**[EXP31 · Two postscripts of Nicodemo Tranchedini](docs/sforza_nicodemo.md), 17 December 2026.** The [decoder](experiments/exp31_sforza_nicodemo/run.py) applies the key sheet DECODE R5318, which bdudout had identified, to R5433 and R5435. Five signs of R5435 are doubtful. The transcription was not repeated blind.

**[EXP30 · Five letters of the Duke of Milan to Otto del Carretto](docs/sforza_carretto.md), 17 December 2026.** The [decoder](experiments/exp30_sforza_carretto/run.py) applies ms. Albertoni 97, f. 69v to R5448, R5449, R5486, R5487 and R5530. A decipherment of the time under R5530 agrees with the decode at 0.914, against at most 0.326 for 200 keys with shuffled values. An earlier attempt to confirm that decipherment without the key, by fitting simple letters, had not beaten its control, because the cipher has signs for groups of letters. Seven signs are doubtful, and the top of R5448 is lost. The transcription was not repeated blind.

**[EXP29 · Letters of Federico, count of Urbino, and Count Jacopo Piccinino](docs/sforza_urbino.md), 17 December 2026.** The [decoder](experiments/exp29_sforza_urbino/run.py) applies ms. Albertoni 97, f. 75r to R5555, R5556, R5559 and R5563. We derived the letter values before we found the sheet, which then confirmed them; prabal-rje had earlier decoded parts of R5559 and R5563 from the ciphertext alone. R5559 and R5556 encipher the same letter twice, and their decodes agree to 0.92, against at most 0.81 for 200 shuffled keys. The meaning of one name sign, perhaps *Florentini*, stays doubtful. The transcription was not repeated blind.

**[EXP28 · Three letters of Johannes Bonus](docs/sforza_bonus.md), 16 December 2026.** The [decoder](experiments/exp28_sforza_bonus/run.py) applies ms. Albertoni 97, f. 47r to R5516, R5519 and R5522. Andrew Beling proposed the page; prabal-rje had decoded the letters from the ciphertext alone. Four signs are doubtful, two of them a choice between *Bressa* and *Roma*, and several holes and slips of the clerk are marked. The transcription was not repeated blind.

**[EXP27 · Pietro Cotta's letters](docs/sforza_cotta.md) and [R5445](docs/sforza_r5445.md), 16 December 2026.** The [decoder](experiments/exp27_sforza_cotta/run.py) applies two key pages of ms. Albertoni 97 to eleven slips. Two letters survive in two encipherments each, and the copies agree at 0.937 and 0.957, against at most 0.782 and 0.789 for 200 keys with shuffled values. Both keys were identified by Andrew Beling, who also read one slip and decoded four in part; prabal-rje decoded R5445 in part. Three doubtful signs, all in R5507, and several holes and blots remain. The transcription was not repeated blind.

**[EXP26 · Sforza R5581](docs/sforza_r5581.md), 16 December 2026.** The [decoder](experiments/exp26_sforza_r5581/run.py) applies the same key to both pages: 2,714 letters, 69 word signs, 45 nulls, 5 damaged signs and 14 gaps in the paper. The letter is dated the last day of February, one day before R5488. Its account of Pagnano's arrest and of the Venetian prisoners agrees with Fumi and Belotti. We found no earlier public transcription; prabal-rje had reported 54 signs of page 2 without showing them. We claim no priority over the literature.

**[EXP25 · Sforza R5488](docs/sforza_r5488.md), 16 December 2026.** The [decoder](experiments/exp25_sforza_r5488/run.py) applies the same key to 1,341 signs, all with a value. The letter of 1 March names Galeazzo Pagnano, arrested on 25 February 1472, and Carlo Visconti, who tried to free him. It is a week later than the last letter of the spy Nicolò da Bologna known to Fumi.

**[EXP24 · Sforza R5579](docs/sforza_r5579.md), 16 December 2026.** The [decoder](experiments/exp24_sforza_r5579/run.py) applies the key of EXP23 to 1,810 signs on two pages. The date and the advice in the text agree with a decipherment by the Sforza chancery that Luigi Fumi summarised in 1912. The key sheet, the courier and the closing cross connect both letters with the spy Nicolò da Bologna, whom Bortolo Belotti identified in 1923 as Ambrogio Vismara.

**[EXP23 · Sforza R5528](docs/sforza_r5528.md), 16 December 2026.** The [decoder](experiments/exp23_sforza_r5528/run.py) applies the archive's key sheet R5347 to our own list of 784 signs. One sign stays open. The public transcription by prabal-rje joins two signs of the sheet, *r* and *a*, under one label; separating them and adding the sheet's word signs gives connected Italian in all 19 rows. The reviewer knew the earlier decode.

**[EXP22 · Sforza R5463](docs/sforza_r5463.md), 16 December 2026.** The [decoder](experiments/exp22_sforza_r5463/run.py) applies three key changes and 13 local decisions to the public transcription by prabal-rje. It assigns a value to 1,135 signs and sets aside five cells. The changes were checked on the DECODE image by one reviewer who knew the expected text. The partial readings of R5463 in `EXP12`–`EXP13` below are superseded.

**[EXP21 · Wessel and Dörffler](docs/wessel_dorffler.md), 16 December 2026.** A scan comparison and a parallel dated 11 March 1771 support *korczyńskiemi* in the Wessel letter. A Warsaw dispatch of January 1689 yields a partial German reading across images 418 and 419. The [replay](experiments/exp21_wessel_dorffler/replay.py) checks seven source hashes, measures the dot patterns and applies both published keys.

The [follow-up script](experiments/exp21_wessel_dorffler/review.py) replays 75 lines with the published key and records 28 proposed changes in the transcription. See the [six articles in modern Polish](docs/wessel_1771.md) and [Dörffler’s cipher groups](docs/dorffler_1689.md) for the April parallels and the alternatives at the binding.

**R5464 image review, 16 December 2026.** The [comparison with the scans](docs/sforza_r5464_review.md) confirms 24 pairs of `s07` + `s15` as *t*. A first similarity test also accepted 70 of 75 false pairs and was replaced by a narrower one, which accepts 24 of 24 and 1 of 75. That one is a further *t*.

**Addendum, 16 December 2026.** The [R5464 pair test](docs/sforza_r5464_s07.md) uses the public CypherSolver v3 key and 3,279 tokens. The [follow-up](docs/sforza_r5464_cross_read.md) credits the November rule to CypherSolver, replays all 3,169 edited tokens and checks eight predictions for s29 across three alternate transcriptions. The earlier W80 experiment uses 3,360 tokens and remains unchanged. See also the [I/3 comparison](docs/machiavelli_i3.md) for the limits of the signature and superscript evidence.

The original `EXP00`–`EXP20` pipeline is documented below. EXP21 to EXP40 have their own source lists and reproduction instructions in the linked studies.

## EXP00 — Archival Research & Disjoint Catalog (`experiments/exp00_research_and_target_catalog/metrics.json`)

- **Frozen Benchmark Catalog (`data/processed/benchmarks.json`):** 9 real historical archival ciphers (`14,161` tokens) spanning 1446–1740s across all 6 European diplomatic languages (`polish`, `latin`, `italian`, `spanish`, `french`, `german`) and all classical encryption paradigms (`monoalphabetic`, `homophonic`, `homophonic_with_nulls`, `nomenclator`). Ground-truth keys/plaintexts are isolated in a `ground_truth` sub-object never passed to the solver.
- **Frozen Unsolved Archival Catalog (`data/processed/unsolved_targets.json`):** 15 archival manuscripts (`9,558` tokens) spanning c. 1450s–1841 across Italy, France, Spain, Germany/Prussia, Sweden, and Poland: **13 strictly `UNSOLVED` (`0%` read)** and **2 explicitly tagged `PARTIALLY_SOLVED`** (`castelcicala1816` 2.6% read; `deboli1786` AGAD Warsaw with 10.5% unread code residues), all audited against DECODE and `dbourdeau/cyphersolver` on 15 December 2026.
- **Zero-Leakage Guarantee:** `0` SHA-256 hash overlap between `benchmarks.json` and `unsolved_targets.json`.

## EXP01 — Statistical Forensics & Classification (`experiments/exp01_cipher_forensics_and_classification/metrics.json`)

- Features computed for all 24 ciphers: token length `N`, vocabulary size `|V|`, `|V|/26`, type-token ratio, Friedman `IoC`, periodic `IoC(k)` for `k = 1..20`, `H1`, `H2`, `H(X_t|X_{t-1})`, hapax fractions, 2/3/4-gram repetition rates, context-entropy candidate null detection, and numeric multi-digit nomenclator separation.
- **Blind Benchmark Classification Accuracy:** **8/9 (88.9%)** — correctly classifying Wąsowicz 1662 and Borg as `monoalphabetic`, Contucio 1446, Espagnol 1497, and Copiale 1740s as `homophonic`, and Rusdorff 1625, Ceva 1632, and Carpio 1677 as `nomenclator` (the single borderline miss, Saint-Luc 1586, is predominantly homophonic with ~8 word codes).
- **Unsolved Targets Profiled:** 1 `monoalphabetic`-like (`sirtori1604`, `IoC=0.0709`, `|V|=29`), 5 `homophonic` (`siena7`, `siena19`, `siena21`, `mercoeur1586`, `nevers1595`), and 9 `nomenclator` (`catinat1702`, `goertz1717`, `duran1718`, `waldeck1744`, `hellen1752`, `affry1757c`, `zeschau1841`, `castelcicala1816`, `deboli1786`).

## EXP02 — Historical Language Models & Diplomatic Cribs (`experiments/exp02_historical_language_models/metrics.json`)

- Trained on `7.4M` characters of 100% verified native-language Public Domain historical prose (`en=0.000` contamination):
  - **Latin:** `1,432,207` train chars (`Caesar`, `Cicero`, `Tacitus`, `Livy`, `Pliny`) — native 5-gram PPL `6.31` vs next-best wrong `19.84`
  - **Italian:** `1,206,406` train chars (`Machiavelli`, `Manzoni`, `Dante`) — native PPL `6.63` vs wrong `20.87`
  - **French:** `1,270,080` train chars (`Project Gutenberg FR`) — native PPL `5.34` vs wrong `18.43`
  - **German:** `1,224,734` train chars (`Project Gutenberg DE`) — native PPL `5.17` vs wrong `47.25`
  - **Spanish:** `1,223,796` train chars (`Project Gutenberg ES`) — native PPL `6.28` vs wrong `16.34`
  - **Polish:** `1,022,719` train chars (`Pasek Pamiętniki`, `Sienkiewicz Trylogia` via Wolne Lektury) — native PPL `7.31` vs wrong `144.46`
- **Held-Out Language ID:** **6/6 (100.0%)** · **Diplomatic Cribs:** `523` terms across titles, polities/cities, months/dates, and formulas.

## EXP03 — Solver Engine & Blind Benchmark Validation (`experiments/exp03_solver_engine_and_blind_benchmark/metrics.json`)

- **Engine (`src/cipher_solver.py`):** Numba JIT bijective monoalphabetic SA + 2-opt HC, homophonic SA with whole-letter-class swaps + adaptive HC + `NULL` state + anti-collapse guard, Baum–Welch EM/HMM warm-starts, and non-bridging `[CODE-XXX]` nomenclator isolation.
- **Blind Validation Results (zero key/language leakage):**
  - **7/9 (77.8%)** blind 6-language identification across all 6 languages.
  - **6/6 (100%)** monoalphabetic & homophonic historical ciphers cracked blindly into readable text: Espagnol 1497 (`91.1%`, `SER=0.091`), Borg Latin (`CER=0.110`), Saint-Luc 1586 (`88.6%`, `SER=0.133`), Wąsowicz 1662 Polish (`86.2%`, `SER=0.138`), Copiale 1740s German (`CER=0.200`), Contucio 1446 Italian (`72.3%`, `SER=0.277`).
  - Syllabic / short high-entropy nomenclators (`rusdorff_1625_la`, `ceva_1632_it`, `carpio_1677_es`) delimit the exact boundary of monographic cryptanalysis.

## EXP04 — Phase-Transition & Ablation Stress Tests (`experiments/exp04_homophone_null_and_nomenclator_stress_test/metrics.json`)

- **Phase-Transition Minimum Length for >90% Key Accuracy:**
  - `|V|/26 = 1.0` (~26 syms): `N = 100` (`98.0%`) -> `N = 250` (`100.0%`)
  - `|V|/26 = 1.5` (~39 syms): `N = 250` (`96.0%`) -> `N = 1000` (`99.9%`)
  - `|V|/26 = 2.0` (~52 syms): `N = 500` (`81.6%`) -> `N = 1000` (`99.9%`)
  - `|V|/26 = 2.5` (~65 syms): `N = 1000` (`96.7%`) -> `N = 2000` (`99.9%`)
  - `|V|/26 = 3.5` (~91 syms): `N = 2000` reaches `73.6%` (requires `N > 3000` for `>90%`)
- **Null-Insertion Stress Test (`0%–20%` nulls):** **100.0% letter accuracy (`CER = 0.000`) and 100.0% null recall** at all five null levels (`0%, 5%, 10%, 15%, 20%`).
- **Nomenclator Code-Group Isolation (`0%–35%`):** `99.9%` (`0%`), `98.9%` (`5%`), `99.3%` (`10%`), `71.0%` (`20%`), `51.9–55.4%` (`30–35%`).
- **SA-on-Shuffled-Noise Negative Control:** **0.0% false positive rate** (proving SA can reach `z_perm = +8.1` to `+12.0` on noise while lexicon ≥4-char coverage stays stuck at `20–27%`).

## EXP05 — Chancery Cross-Check & Key Matching (`experiments/exp05_key_matching_and_archive_cross_check/metrics.json`)

- **0/15** unsolved targets share an exact key with any of the 9 known benchmark keys (`max top-20 Jaccard = 0.111`).
- **Siena Concistoro (`siena7`, `siena19`, `siena21`):** Share 15th-century chancery structural tradition (`composite = 0.790–0.832`) but use distinct keys (`top-20 Jaccard = 0.143–0.290`).
- **18th–19th c. Grand Nomenclators:** Tight morphological cluster (`cosine = 0.951–0.999`) with independent codebooks (`top-20 Jaccard = 0.000`).

## EXP06 — Main Attack on 15 Unsolved Archival Ciphers (`experiments/exp06_attack_unsolved_archival_ciphers/metrics.json`)

- **Verdict:** **`0` `SOLVED`, `0` `PARTIALLY_DECRYPTED`, `15` `UNBROKEN`** across 90 global BH-FDR hypotheses and matched SA-on-shuffled-noise controls.
- **Forensic Breakthroughs on Apparent Outliers:**
  1. `unsolved_sirtori1604_it_es`: `89.4%` (`76/85`) of digit `'3'` tokens follow `F` (`38×`) or `B` (`38×`), identifying `F3`/`B3` as single glyph variants in Gómez (2012); monographic substitution fails forward, reversed, digraph-grouped, and digit-stripped (`PPL5 ≥ 19.2`), diagnosing an additional transposition or polygraphic layer.
  2. `unsolved_nevers1595_fr`: `'1'` (`112`), `'2'` (`92`), and `'o'` (`74`) comprise `36.9%` of the 753 tokens, proving multi-digit codes were split into individual digits in the first-pass transcription.

## EXP07–EXP08 — CLI, Tests, Visual Plates & Monochrome Monograph

- **CLI (`src/cipher_lab.py`):** Verified `--analyze`, `--solve`, `--verify-nulls` modes.
- **Unit Tests (`tests/`):** **55/55 tests passing** (`compileall` clean, zero stray PDFs outside `scratch/`).
- **Plates & Monograph:** 7 high-DPI visual plates in `assets/` (visually audited) and a 14-page strictly monochrome English academic PDF monograph [`Historical_Cipher_Decipherment_Lab_Monograph.pdf`](Historical_Cipher_Decipherment_Lab_Monograph.pdf).

---

## Wave 2 Breakthrough (`EXP09`–`EXP13`): Incremental Delta-SA & 15th-Century Sforza Chancery Ciphers

- **`EXP09` (`exp09_deep_structural_recon`):** Tested modular homophone folding (`mod 18..55`), 1-part alphabetical codebook monotonicity, columnar transposition (`w=2..16`), and Sukhotin vowel structure across all unsolved targets.
- **`EXP10` (`src/advanced_solvers.py`):** Implemented syllabic & 1-part ordered codebook SA; matched-noise controls exposed why naive character-averaged 4-gram scoring allows free 3-letter syllables to overfit noise (`PPL5=7.26` vs `7.85` noise on Ceva), motivating pure monographic incremental delta-SA + Stage-2 5-gram polishing.
- **`EXP11` (`exp11_wave2_breakthrough_siege`):** Expanded reconnaissance across 122 open `cyphersolver` targets (`R7707` polyalphabetic sweep across Vigenère/Beaufort/Autokey `k=1..16`, `Fleury 1585`, smart 2-digit `Nevers 1595`, `Birago 1571`, `Joyeuse 1594`, `Garcilaso 1498`, and `Sforza 1597`), detecting a strong noise-beating signal on Milanese Sforza chancery manuscripts (`ASMi Carteggio Sforzesco cart. 1597`).
- **`EXP12`–`EXP13` (`src/delta_homophonic_solver.py`, `exp13_sforza_r5463_r5464_edition`):** Using our 15–20× faster `O(count(s))` incremental delta-scored Numba SA (`19M+` moves on full length) + exact Stage-2 5-gram polish + 6-language blind showdown + matched-budget noise controls:
  - **`DECODE R5463` (previously UNREAD 0%):** **`PARTIALLY_DECRYPTED`** — `ITALIAN` #1 (`margin=+0.316`), **`43/50` (86%) key symbols consensus-locked**, `PPL5=16.41` vs noise `25.95` (`ΔLL=+0.458`), `lex4=33.5%` vs noise `11.8%` (`Δlex4=+21.6%`), `z=+22.8σ`, `q=5.47e-115`. Recovered Milanese Italian phrases: *`errore de ... chi dice che gliel regola credi`*, *`come di no certo darlo`*, *`perche co[g]nosco chi`*, *`honest o modo ... intendere`*, plus *`desideroso, operar, inteso, diritta, trenta, anno, mestier`*.
  - **`DECODE R5464` (previously 27% partial):** **`PARTIALLY_DECRYPTED`** — `ITALIAN` #1 (`margin=+0.189`), **`40/60` (67%) key symbols locked**, `PPL5=20.01` vs noise `32.53` (`ΔLL=+0.486`), `lex4=26.2%` vs noise `12.9%` (`Δlex4=+13.3%`), `z=+26.4σ`, `q=1.10e-152`.

---

## Wave 3 Breakthrough (`EXP14`–`EXP16`): Renaissance Italian LM, Over-Clustered `R5464` Edition & Facsimile Verification

- **`EXP14` (`exp14_renaissance_italian_lm`):** Trained a specialized 15th–16th century Renaissance diplomatic Italian 4-gram/5-gram LM (`data/processed/language_models/renaissance_italian_lm.npz`, `vocab=22,832`) on `2,091,065` clean characters of authentic Italian Wikisource prose (Machiavelli *Lettere*, *Il Principe*, *Istorie fiorentine*, *Discorsi*, Castiglione *Cortegiano*; `0.000%` English contamination). Held-out Machiavelli diplomatic letter perplexity dropped `7.13 → 5.86`, while random-noise `lex4` dropped `8.02% → 5.49%`.
- **`EXP15` (`exp15_sforza_overclustered_deep_siege`, `src/sforza_refiner.py`):** Swept over-clustered glyph transcriptions (`|V| = 60 → 70 → 80 → 100`) across `R5463`, `R5464`, `R5465`, and `Family A` with vectorized Stage-2 exact 5-gram + null polishing and entropy-calibrated residual doubled-letter testing (`0` noise false positives):
  - **`DECODE R5464` (`w80`, `N=3,360`, `|V|=80`, `EXP14` Ren-IT):** **`PARTIALLY_DECRYPTED`** — `renaissance_italian` #1 (`margin=+0.142`), **`73/80 (91.2%)` key symbols locked across top-5 restarts**, `PPL5=16.15` vs noise `34.30` (**`ΔLL=+0.833`**), `lex3=47.3%`, `lex4=31.6%` (`Δlex4=+20.4%`), `z=+34.0σ`, `BH-FDR q=5.83e-253`.
  - **Independent Cross-LM Lock (`EXP02` Gen-IT on `R5464_w80` & `w100`):** `PPL5` dropped further to **`14.70`** (`w80`, `lex3=51.8%`, `lex4=32.2%`) and **`13.74`** (`w100`, `lex3=52.4%`, `lex4=33.2%`), with **independent exact agreement between `EXP14` and `EXP02` LMs on `58/80` symbols (`72.5%`) covering `2,710/3,360` tokens (`80.7%`)**!
  - **Decoded Historical Content (`DECODE R5464`):** Multi-clause 15th-century Milanese diplomatic clauses on a *"Holy Alliance / League in defense of the States"* (`sancta intelligentia`, `liga`, `defesa deli stati`), treaty secrecy (`man[tene]re [se]creta fin [t]anto [l]i parera de far[la] p[a]les[e]`), mutual defense obligations (`obligatione del difendere`), the will of the King and Our Lord [the Pope] (`el nostro signore`, `volunta del re`, `a Napole`), and keeping the writings entrusted to both sides (`le scrip[t]ure in mano a stare secrete e sian fidato a l'una parte e a l'altra`).
  - **`DECODE R5465` (`q65_V80`, `N=5,828`, 3 pages):** Strong noise margin (`PPL5=27.84` vs `44.93` noise, `ΔLL=+0.479`, `35/80` locked) but failed the 6-language gate (`latin` marginally beat `renaissance_italian`), strictly held as `UNBROKEN`.
- **`EXP16` (`exp16_wave3_visual_plates`):** Rendered museum-grade Plates 5 & 6 (`plate5_sforza_r5464_breakthrough_edition.png`, `plate6_manuscript_scans_and_translations.png`) integrating open-access archival facsimiles (Cicco Simonetta 1474 CC BY-SA 3.0; Copiale 1740s Public Domain) and auditable Layer-1/Layer-2 diplomatic editions with English and Polish translations.

---

## EXP20 · Published readings of both Florentine dispatches

[Full comparison and three-language edition](docs/cyphersolver_submission_machiavelli_1510.md) · [Code](experiments/exp20_machiavelli_1510/run.py) · [Output](data/processed/exp20_machiavelli_1510.json)

The texts are in Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), documents 270 and 276. [Brice Dudout](https://github.com/dbourdeau/cyphersolver/blob/main/targets/machiavelli1510v134/NOTES.md) identified both in November 2026. VI/82, 2r and 3v provide the writing and reading tables. The name list on 3r supports the papal code in EXP19. The following comparison supersedes the publication status and translations in earlier experiments.

| Letter | Normalized reference | Frozen edits | After global class matches | After visual review | Best shuffled key |
|---|---:|---:|---:|---:|---:|
| V/134 | 686 | 27 | 27 | 20 | 576 |
| V/125 | 1,223 | 199 | 124 | 78 | 984 |

The frozen output predates our use of the two published passages. For each document 200 random assignments of the same expansions did worse. The two revised columns use knowledge of the answers. Each raw ambiguity contributes a question mark with no wildcard credit. Two Italian models favour the editorial choice together on 11 of 13 triangular forms, disagree on one and both fail on one. We preserve the earlier 473-character V/136 comparison unchanged.

The reading tables flag 7 of 155 and 16 of 284 Italian tokens. V/134 narrowly clears the editorial count. V/125 falls short. The percentages of letters agreeing with a normalized publication measure a different quantity. Neither result establishes complete independent recovery.

## EXP19 · Two Florentine dispatches

[Sign-by-sign edition and parallel translations](docs/exp19_edition.md) · [Doubts](docs/NOTES.md) · [Code](experiments/exp19_machiavelli_1510/run.py) · [Results](data/processed/exp19_machiavelli_1510.json)

Fourteen additional provisional values bring the key to 86. All derive from V/130 or V/136. The old 72 assignments stay fixed. New labels separate the short and tall bisected loops and the open and closed double arches. V/130 gives *suspitione* and *sua*, so the same pair of open arches on V/134 yields *surte in porto* and *in sul Po*. Its two occurrences of 43 support *papa* on V/125. Group boundaries changed when overstrikes were split or adjacent digits joined.

| Witness | Key expansions | Clear groups | Unresolved | Reading |
|---|---:|---:|---:|---|
| V/134 | 414 | 5 | 2 | 147 of 154 Italian tokens unmarked (95.45%) |
| V/125 | 628 | 2 | 77 | 203 unmarked tokens, 45 conjectures, 24 gaps of unknown extent |

V/134 is a candidate for the 95% threshold. Removing one more word from the numerator gives 94.81%. The test concatenates the Italian words and checks them against the raw stream, substituting only the seven declared uncertain spans. This detects unmarked editorial changes. It cannot certify the transcription. Both statuses remain partial. [Plate 7](assets/plate7_machiavelli_1510_v134_decipherment.png) separates key expansions from numerals and stops.

The same three V/136 blocks now show 9, 9 and 28 edits (46/473, 1 − CER = 90.27%). This includes the expansion of *sua Sᵃ*. The revised segmentation was made with both sides visible. A held-out score above 98% remains unestablished. [Two context screens](data/processed/exp19_context.json) used the original and intermediate V/125 labels. The latter favours *l* and *a* for two recurring shapes, but their transfer remains unverified. See the edition for the full selection and multiple-testing caveats.

Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro

## EXP17 and EXP18 · Archived baseline

**Revision of the earlier claim.** The [EXP17 output](data/processed/exp17_machiavelli_1510_v134.json) preserves the 67-entry experiment. Its 158-character phrase check includes `a nocte` and `di hora in hora`, both used as evidence in the key. We withdraw the description of that 98.73% score as blind validation. The historical permutation and shuffled-key results apply only to the EXP17 transcription. They do not measure intelligible words.

**Reconstruction.** [EXP18](experiments/exp18_machiavelli_1510/run.py) compiles 72 provisional values from [aligned segments](experiments/exp18_machiavelli_1510/anchors.txt) in V/136 and V/130. Every label has one expansion. The decoder rejects conflicting anchors and retains doubts in brackets. Labels were reassigned after image comparison. For example, `tt` gives *ro* and `hash` gives *sa*. The manual grouping can still be wrong. The archived edition lists the original 1,129 groups.

**Local control.** The retrospective [V/136 comparison](experiments/exp18_machiavelli_1510/control.txt) uses three spans outside the aligned key examples. The clear copy is discontinuous and both sides were visible. No prospective registry timestamp exists. Each unknown group costs one question mark in the prediction. The edit distance also penalizes differences of spelling and omissions.

| V/136 5r | Reference characters | Edit distance | Unknown groups |
|---|---:|---:|---:|
| 9b–11a | 137 | 32 | 11 |
| 12b–14a | 142 | 16 | 8 |
| 16b–18a | 194 | 46 | 13 |
| **Total** | **473** | **94** | **32** |

The pooled CER is 19.87% (1 − CER = 80.13%). The 98% target remains unmet. [Machine-readable results](data/processed/exp18_machiavelli_1510.json).

**V/134 (#2911), 17 August.** Line 2a gives *Giovanni Girolami*, supported by [Le opere, VI, p. 72](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=81) and [p. 76](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85). Line 7 separates Rome from Romagna. Lines 8–9 give *tre mila cinquecento fanti* and *se ne torno in Bologna*. Of 420 groups, 22 remain flagged. Even under the tentative minimum gap sizes, only 130 of 154 Italian positions (84.4%) are unmarked. This counts editorial tokens, including fragments, and cannot certify a reading.

**V/125 (#2910), 22 August.** The clear heading refers to a letter of the 18th. The subscription gives the 22nd, consistent with the [covering dispatch, pp. 76–78](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85). The unchanged key leaves 171 of 709 groups unresolved. The 17 lines contain phrases such as *mandare le genti*. The extent of 45 gaps is unknown. A [supplementary test](experiments/exp18_machiavelli_1510/variants.py) examined 11 frequent unresolved labels with two Italian language models, two statistics and 9,999 randomizations. None of the [44 comparisons](data/processed/exp18_variant_checks.json) passed a corrected 0.05 threshold. No value was promoted.

Both documents remain **PARTIALLY_DECRYPTED**. The [archived review package](docs/exp18_edition.md) lists the evidence, readings and translations. The [doubt log](docs/NOTES.md) locates every unresolved label. The next useful evidence would be an independent collation of the ambiguous strokes and a fresh, prospectively reserved control.

Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro
