# Jean-Baptiste Colbert relation of Sept 1650 (independent blind verification)
<!-- year: 1650 -->
<!-- read: 88.7% -->

![88.7%](../../../assets/progress/p0887.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3122](https://github.com/dbourdeau/cyphersolver/pull/3122) (`merged`)

## Summary & Notes

**Upstream title:** colbert1650: independent blind verification of 8/9 Sept 1650 relation (kubafracek)

Independent blind verification (`#verify`) of **`colbert1650`**, covering the 8/9 September 1650 relation (`clair460-0809sept1650`, BnF Clairambault 460, pp. 95–100; Gallica `ark:/12148/btv1b90007103`, OpenAPI IIIF v3 views `f53–f56`). The 12 September 1650 relation (`clair460-12sept1650`, pp. 136–140) was not re-transcribed in this pass.

### Archive credit
Bibliothèque nationale de France, Département des manuscrits, Clairambault 460, Gallica https://gallica.bnf.fr/ark:/12148/btv1b90007103 (views `f53–f56`, fetched via `openapi.bnf.fr` IIIF v3 outside git; no scan images committed).

### Blind protocol & disclosures
- **AI disclosure:** AI-assisted verification with `Gemini Helium High` (orchestrated by `Gemini Neon`); **no human palaeographer check**.
- **Blind-order caveat:** Views `f53–f56` were transcribed from cropped OpenAPI IIIF strips before `targets/colbert1650/` was added to sparse checkout or opened; however, the blind order rests on our own record, since the LF SHA-256 digest is first published together with the result in this PR.
- **Frozen blind file:** `targets/colbert1650/verification_kubafracek/blind_transcription.txt` (protected with `.gitattributes`: `blind_transcription.txt -text`, 2,285 bytes, Unix LF).
- **LF SHA-256:** `ed63a67f8f895e517ae277afe02162dd51bc4b79f3ea9a0cfe84ff17a40ebff4`
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Results (`compare_blind_kubafracek.py`, stdlib only)
- **Attempted runs (31 of 32, excl. missed `s096_l31` on p. 96):** **318 / 366 = 86.89%** exact token match under a single context-free glyph bijection.
- **All 32 runs of `cvg/0809sept/cipher_v1.tsv`:** **318 / 370 = 85.95%**.
- **9 of 32 runs matched 100% verbatim:** `s095_l05`, `s097_l12`, `s097_l13`, `s097_l14`, `s097_l24`, `s098_l27`, `s100_l07`, `s100_l15`, `s100_l25`.
- **Visual adjudication (raw 4×–6× crops, no overlay):** All 36 diff hunks resolved as blind notation splits/collisions, blind slips, or the omitted `s096_l31` line (`df 8 ob / ebar`, verified present on `f54v`). **Zero genuine errors found** in `cvg/0809sept/cipher_v1.tsv`.
- **Corroborated doubts:** `s097_l06` (`?df`), `s097_l11` (deletion + barred pair), `s098_l26` / `s100_l18` (gutter clips), `s100_l07` (`tanque`, 4/4), `s100_l18` (`?7b`), `s100_l19` (clear closed `9` `?g` in `hui[c]t`), and plain `96` at `s097_l20` (`belliere`) and `s097_l21` (`l'arrester`).

### Files changed
- Added `targets/colbert1650/verification_kubafracek/{.gitattributes,blind_transcription.txt,compare_blind_kubafracek.py,report.md}`
- Appended `## Independent verification (22 Dec 2026, Jakub Frąckiewicz)` at the end of `targets/colbert1650/NOTES.md`
- Updated `targets/colbert1650/profile.json`: added `kubafracek` (`role: "verification"`) to `outcome.credits`, `"independent verification"` to `outcome.verification`, dated `verification` entry to `solution`, and `"Gemini Helium High"` to `conditions.models`
- No existing transcriptions, keys, readings, translations, scores, or `reading_review` fields modified.

### Validation
- `python docs/_check_profile.py colbert1650` — `valid, 5 unknown field(s)` (exit 0)
- `python docs/_check_reading.py colbert1650` — exit 0
- `python docs/_check_terms.py colbert1650` — `0 hit(s)` (exit 0)
- `_texts.reading_problems(...)` — `([], [])` (exit 0)
- `python targets/colbert1650/verification_kubafracek/compare_blind_kubafracek.py` — SHA-256 verified, exit 0
