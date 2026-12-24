# Collection Dupuy 155 f. 41r (independent blind verification)
<!-- year: undated -->
<!-- read: 28% -->

![28%](../../../assets/progress/p0280.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3124](https://github.com/dbourdeau/cyphersolver/pull/3124) (`merged`)

## Summary & Notes

**Upstream title:** dupuy155: independent blind verification of f77 (fol. 41r)

### Summary
Independent blind verification of `targets/dupuy155` — **BnF Dupuy 155, fol. 41r** (Gallica `ark:/12148/btv1b10034035f`, view `f77`; fetched via OpenAPI IIIF v3 anonymous `/max/`, `2136 × 2777` px).

- **Archive credit:** Bibliothèque nationale de France, Département des manuscrits, Dupuy 155, fol. 41r (`https://gallica.bnf.fr/ark:/12148/btv1b10034035f/f77.item`).
- **AI disclosure:** AI-assisted verification with `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check.
- **Blind-order caveat:** `targets/dupuy155/verification_kubafracek/blind_transcription.txt` was saved (strict LF, `.gitattributes` `-text`) and hashed before `targets/dupuy155/` was added to sparse checkout or read. Because the LF SHA-256 digest is first published together with the result in this PR, the blind order rests on our own record.
- **LF SHA-256:** `49b3477d32923006181afa17ce786df23df27911c8f30cb2482357d712666a97` (`26` cipher lines `L01`–`L26`, `1659` digits).
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Script-verified comparison (`compare_blind_kubafracek.py`)
`targets/dupuy155/` contains no machine-readable ciphertext transcription (only `lasry/report/readable.md` and `lasry/report/images/key_2.png`). Against the undotted base key in `key_2.png` (without modifying the frozen blind file):
- **`835 / 937 = 89.11%`** tokenized code groups map directly (`79` groups carry `?` or `X` doubt markers).
- **`809 / 1168 = 69.26%`** raw undotted-key decode character match vs `lasry/report/readable.md` (`f41r`, letters only, `u=v`, `i=j`; `SequenceMatcher` ratio `0.7768`), because overdots were not encoded inline in the frozen blind file (leaving dotted nomenclator codes unexpanded) and due to blind cursive digit confusions (`8`↔`0`, `37`↔`32`, `4`↔`9`, `2`↔`7`).

### Key findings (2×–3× raw ink adjudication)
1. **Unidentified sign `50̇` explains both `?` marks on `f41r`:** At both `L06L` (`del medesimo di. ? Egli`) and `L15M` (`che sono nati. ? Io replicai`), the ink shows the same dotted sign `50̇` immediately after a sentence-ending period, where the contemporary interlinear Italian has only `.` and no missing word — strongly suggesting `50̇` is a full-stop / sentence-break mark (or post-period null).
2. **Three minor discrepancies in `lasry/report/readable.md` (`f41r`):**
   - `L11L`: omits `ad` (`ad anbe le parti`, cipher `22 26 …`, interlinear `ad ambe`; also in `lasry_excerpt_reading.md`).
   - `L11R`–`L12L`: reads `a che` instead of `a chi` (cipher ends `32 1`, crisp short `1`, interlinear `a chi`; also in `lasry_excerpt_reading.md`).
   - `L15L`: reads `che sono nati` instead of `che son nati` (cipher `83 5 0 36 36 22 42 1`, interlinear `che son nati`).
3. **Key confirmation:** `lasry/report/readable.md` matches the cipher over the interlinear gloss at `Dopo`, `de corrieri`, `quel particolar`, and `che teneva`.

### Files changed
- Added `targets/dupuy155/verification_kubafracek/{.gitattributes,blind_transcription.txt,compare_blind_kubafracek.py,report.md}`
- Appended `## Independent verification (22 Dec 2026, Jakub Frąckiewicz)` to `targets/dupuy155/NOTES.md`
- Added `kubafracek` verification credit, dated `solution` entry, `"independent verification"` in `outcome.verification`, and `gemini-helium-high` in `conditions.models` in `targets/dupuy155/profile.json`
- No existing transcriptions, keys, readings, translations, scores, or `reading_review` were modified.

### Scope & validation
- Scope: `f77` (`fol. 41r`) only; `f78`–`f81` (`fol. 41v`–`43r`) continue the same letter and were not transcribed in this pass.
- All checks pass locally (`exit 0`): `_check_profile.py dupuy155`, `_check_reading.py dupuy155`, `_check_terms.py dupuy155`, `_texts.reading_problems(...)` (`([], [])`), `compare_blind_kubafracek.py`.
