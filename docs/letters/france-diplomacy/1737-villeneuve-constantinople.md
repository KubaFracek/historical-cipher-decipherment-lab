# Marquis de Villeneuve BnF fr. 22225 (812/815 blind verification)
<!-- year: 1737 -->
<!-- read: 99.6% -->

![99.6%](../../../assets/progress/p0996.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3196](https://github.com/dbourdeau/cyphersolver/pull/3196) (`merged`)

## Summary & Notes

**Upstream title:** villeneuve1737: independent blind verification of BnF Français 22225 (812/815 = 99.63%)

### Summary

Independent blind verification (`#verify`) of `targets/villeneuve1737` (Louis-Sauveur, marquis de Villeneuve to Jean Otter, 29 June and 19 August 1737, Bibliothèque nationale de France, Département des manuscrits, Français 22225; Gallica [`ark:/12148/btv1b525150814`](https://gallica.bnf.fr/ark:/12148/btv1b525150814), cipher views `f311`–`f312` [fols. 143v–144r] and `f314`–`f316` [fols. 145r–146r]).

- **Disclosure:** AI-assisted verification with `Gemini Neon High` (Jakub Frąckiewicz / `kubafracek`); no human palaeographer check.
- **Blind-order caveat:** `targets/villeneuve1737/verification_kubafracek/blind_transcription.txt` (6,327 bytes Unix LF, LF SHA-256 `fd7aac888f154d22588c6b160d2a3220269f534357b86c683b283314b48563f7`, protected by `.gitattributes`) was transcribed from the BnF OpenAPI IIIF v3 scans before `targets/villeneuve1737/` was added to the sparse checkout or read. Because the digest is first published together with the comparison result in this PR, the blind order rests on our own record.
- **No existing readings, key images, scores, or `reading_review` were modified.**

### Script-verified replay & match rates

Because the repository holds George Lasry's reconstructed key sheets (`lasry/report/images/key_1.png`–`key_3.png`) and full deciphered text (`lasry/report/readable.md`, 16 bold cipher spans across 5 folios) without his raw numerical transcription file, `targets/villeneuve1737/verification_kubafracek/compare_blind_kubafracek.py` (stdlib only) verifies the frozen LF SHA-256, replays every blindly transcribed token through Lasry's published key, and aligns the decoded stream against all 16 bold cipher spans:

| View / Folio | Letter | Aligned numeral match | Notes |
| --- | --- | ---: | --- |
| `f311` (f143v) | 29 June 1737 | **206 / 206 (100.00%)** | Exact (564 chars) |
| `f312` (f144r) | 29 June 1737 | **154 / 155 (99.35%)** | 1 blind slip (`L05 tok2`: `192?` vs `112`) |
| `f314` (f145r) | 19 August 1737 | **141 / 141 (100.00%)** | Exact (391 chars) |
| `f315` (f145v) | 19 August 1737 | **135 / 135 (100.00%)** | +1 extra blind mark (`11?` under `388`); 2 underline diffs |
| `f316` (f146r) | 19 August 1737 | **176 / 178 (98.88%)** | 1 genuine discrepancy (`36` vs `96?`); 1 ambiguous (`397` vs `337`) |
| **Total** | **Both letters** | **812 / 815 (99.63%)** | **0 unaccounted diffs across all 16 spans (2,227 chars)** |

- Aligned numeral match: **812 / 815 = 99.63%**
- Over all 816 raw blind tokens (counting the sublinear mark `11?` on `f315 L09` as an extra token): **812 / 816 = 99.51%**
- Strict numeral + underline/diacritic match (also counting `133_`, `455_`, `388^^`): **809 / 815 = 99.26%**

### Visual adjudication & genuine discrepancies flagged for maintainers

Full details are in `targets/villeneuve1737/verification_kubafracek/report.md`:

- **Confirmed:** Lasry's 815-element count, key reconstruction, and full reading across all five cipher folios.
- **Blind slips (3):** `f312 L05 tok2` (`192?` vs blotted `112` = `com` in `compties`), `f315 L09 tok14` (`11?` vs sublinear double-caret diacritic on `388` = `occasion`), and `f315 L07 tok12` (missed diagonal underline on `455_` = `pou`).
- **Ambiguous ink (1):** `f316 L11 tok11` (`397` vs `337` = `mi` in `Niemirova`; closed upper loop closely resembles `9`, resolved to `337` by context).
- **Genuine ink discrepancies flagged for maintainer review (2):**
  1. `f316` (fol. 146r) `L10 tok4`: 5x–6x crops show **`36`** (open-curved `3` matching `325` and `394`), a scribal truncation of `367` (`ni`) in `plé[ni]potenciaires`, rather than an unidentified code `96 ?` as listed in `lasry/report/images/key_3.png`.
  2. `f315` (fol. 145v) `L02 tok13`: 5x crop shows a clear diagonal truncation underline **`133_`** (`cou`, dropping final `r` from `133` = `cour`, parallel to `46_` = `ave` and `48_` = `avoi`), yielding `decouvrir` rather than Lasry's `decourvrir`.

### Validation gates

All local checks pass (exit code 0):
- `python docs/_check_profile.py villeneuve1737` -> `valid, 6 unknown field(s)`
- `python docs/_check_reading.py villeneuve1737` -> `readable 0.774 (65/84 sentences)`
- `python docs/_check_terms.py villeneuve1737` -> `0 hit(s)`
- `_texts.reading_problems(...)` -> `([], [])`
- `python targets/villeneuve1737/verification_kubafracek/compare_blind_kubafracek.py` -> `SHA-256 check: PASS`, `812 / 815 = 99.63%`, 0 unaccounted diffs
