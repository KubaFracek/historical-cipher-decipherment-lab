# Lord George Digby cipher audit (301/301 groups verified & null test)
<!-- year: 1645 -->
<!-- read: 47.9% -->

![47.9%](../../../assets/progress/p0479.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#4703` · [dbourdeau/cyphersolver#3188](https://github.com/dbourdeau/cyphersolver/pull/3188) (`merged`)

## Summary & Notes

**Upstream title:** targets/digby1645: audit cat. 4703 & 4704, verify 301/301 groups, fix e1/e2 typo, test 1-89 nulls

Adds `targets/digby1645/` covering catalogue entries **#4703** (George Lord Digby to George Lord Goring, 4 July 1645) and **#4704** (to John Lord Culpeper, 12 August 1645), HMC *Portland* I pp. 231–232 and 245–246 / *Portland* III pp. xi–xiii. Builds on Colonel J. S. Rothwell's 1894 partial key, Andrew Aymeloglu (#2122), Satoshi Tomokiyo (Cryptiana), Brice Dudout's transcription (#2671, `research/digby1645_rothwell_key/` untouched), and tests Vincent Johansson's nulls hypothesis (#2637, #2663).

### Summary
- **301/301 groups scan-verified:** Verified the remaining 21 groups on HMC *Portland* I page images (`p. 232` = `n263`, `4703/126–138`; `p. 245` = `n276`, `4704/1–8`); all 21 match Dudout's TSV. Confirmed `442` (`4704/52`), `*0` (`4704/136`), printed `4` (`4704/149`), spaced `1 8` / `1 2`, and clear `and` before `c1` (`4704/45`).
- **`1–89` hypothesis test (`control_test.py`, 20,000 trials):**
  - **Refutes Johansson (#2637)** (multiples of 10 only as nulls): multiples of 10 below 90 occur **1/99** (`60`, 1.0%, `p = 0.00035`; `20–89`: 1/56, `p = 0.01970`; `90+` control: 7/80 = 8.8%), `2–9` = 43/99 (43.4%), `6` (×14) sits between complete word codes and never doubles, and run lengths are short (37 singletons, 21 pairs, 5 triples, 1 quintuple).
  - **Refutes Rothwell's uniform-nulls assertion:** `20–89` IC = `0.0416` (`p < 0.00005`; excl. `79`: `0.0319`, `p = 0.00040`), `20–89` overlap = 12 (`p = 0.02975`), 8/8 doubletons (`5, 7, 61, 71, 73, 75, 83, 87`) split `(1, 1)` (`p = 0.00375`), low-touch repeated bigrams = 12 vs 4.65 (`p = 0.00135`), rare-low repeated bigrams = 4 vs 1.14 (`p = 0.02770`; `{6,8,9,79}` fixed: `p = 0.01760`), low-touch repeated trigrams = 5 (`u8 9 3`, `9 73 11`, `k4 79 h6`, `79 h6 n10`, `457 8 e7`) vs 0.39 (`p = 0.00020`).
- **Key audit (`key.tsv`, `decode.py`):**
  - Fixed Rothwell's `p. xiii` typo **`f1`/`f2` → `e1`/`e2`** (matches *Portland* I pp. 232, 246 and *Portland III* pp. xi–xii).
  - First-letter monotonicity (5,000 shuffles): word list sure `210/210` (`1.000`, `p < 0.0002`), sure+guessed+prose `990/990` (`1.000`); grid sure `45/45` (`1.000`), sure+guessed `552/561` (`0.984`, sole violation `o9=would → u8=supplies`).
  - Refuted `l4 = turn` (fails 4/7 occurrences of printed `14`); flagged `k6` self-contradiction (`and` vs `or`) and absent blank entries `92, 401, 561`.
  - Strict counts (cipher words only, excl. `{...}` and contested `1–89`): **#4703** `38/85` sure (`holes=47`, `read_share=0.447`; `54/85` incl. multi-occ guesses); **#4704** `52/103` sure (`holes=51`, `read_share=0.505`; `72/103` incl. multi-occ guesses).

### Validation
- `python docs/_check_profile.py digby1645` -> `valid, 0 unknown field(s)`
- `python docs/_check_terms.py digby1645` -> `0 hit(s)`
- `python docs/_check_reading.py digby1645` -> `shapes {'reading': 2}, translated 2/2`
- `_texts.reading_problems` -> only the expected missing maintainer `reading_review` (not self-assigned).

### Credits & Notes
Credits in `profile.json`: `aymeloglu`, `tomokiyo`, `dudout`, `johansson`, `kubafracek` (with Gemini Helium High and Gemini Neon; no independent human check). Maintainer note: Col. J. S. Rothwell (1894) is not yet in `contributors.json` — consider adding him for `role: "prior solution"`.
