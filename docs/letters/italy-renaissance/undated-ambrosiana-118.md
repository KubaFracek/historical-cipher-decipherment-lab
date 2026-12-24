# Biblioteca Ambrosiana MS 118 f. 154r (independent blind verification)
<!-- year: undated -->
<!-- read: 75% -->

![75%](../../../assets/progress/p0750.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3113](https://github.com/dbourdeau/cyphersolver/pull/3113) (`merged`)

## Summary & Notes

**Upstream title:** ambrosiana118: independent blind verification of f. 154r heading (kubafracek)

Independent blind verification (`#verify`) of `ambrosiana118` (Veneranda Biblioteca Ambrosiana, MS A 118 inf., unit 1, n. 6, f. 154r, OPAC `ambro:catalog:25605`).

### Disclosure & blind order
- **AI-assisted verification** using `Gemini Helium High` (orchestrated by `Gemini Neon`); **no human palaeographer** has checked these images or transcriptions.
- **Blind-order caveat:** the blind order rests on our own record, because the SHA-256 digest of the frozen blind file is first published together with the result in this PR.
- Frozen blind file: `targets/ambrosiana118/verification_kubafracek/blind_transcription_f154r.txt` (Unix LF, 2932 bytes, SHA-256 `1a4011243ef12f277519a5cda3f5cf395dd8720b809f448747d4c9bcf6750fe2`).

### Summary
- **Source:** IIIF manifest `https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/14/a1/a6/0b02da828014a1a6.json`, canvas `319_A118inf._c.154r` (`1513 × 2000 px`), lossless TIFF crop `/250,60,650,550/max/0/default.tif` (no scan images committed).
- **Blind reading:** `Carmiā edita p̲ a?ɔ?fnpflt?fp.` (cipher token: `a?ɔ?fnpflt?fp.`).
- **Match rate** (`compare_blind_kubafracek.py`, stdlib-only): **7/9** (77.8%) across all repo positions; **7/7** (100.0%) across all unambiguous blind slots (`f, n, p, f, l, f, p`). Both differences are the exact two `?`-flagged positions already listed under *Transcription doubts*:
  - **Position 1 (`m` in repo/OPAC; blind `a?ɔ?`):** remains genuinely ambiguous from the ink alone (closed left-pointed bowl unlike 3-minim `m` in *Carmina*, *formidine*, *male*, *armari*, *fames*), but its sweeping right descending hook parallels this scribe's **final `-m` in *talem* (L16)** and *regem* (L6) (as well as the `con-` mark `ɔ`, L11/L16).
  - **Position 7 (`r` in repo; blind `t?`, alternatives `r/c/x`):** 6×/8× hand comparison against *credit* (L1) and *formidine* (L3) favours `r` (left-protruding headbar/serif and curved foot; *credit*'s `t` stem rises above the crossbar and *felix*'s `x` has a full lower-left diagonal), though `t` and `x` remain minority possibilities at this resolution.
- **Cipher replay:** `perleonem[::-1].translate(str.maketrans("aeiou","bfkpx")) == "mfnpflrfp"` (and `i>l`) holds; all 6 distinct cipher letters covered by `key.tsv`.
- **Untouched:** existing transcriptions, keys, readings, translations, scores, `reading_review`, and gap entries were not modified.
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Validation
- `python docs/_check_profile.py ambrosiana118` — valid, 5 pre-existing unknowns
- `python docs/_check_reading.py ambrosiana118` — exit 0
- `python docs/_check_terms.py ambrosiana118` — 0 hit(s)
- `_texts.reading_problems(...)` — 0 errors (pre-existing single-word warning)
- `python targets/ambrosiana118/verification_kubafracek/compare_blind_kubafracek.py` — exit 0, LF SHA-256 verified
