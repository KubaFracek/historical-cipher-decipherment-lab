# ANCHAR ARAP177 radio intercept (CAW-WBH blind verification)
<!-- year: 1921 -->
<!-- read: 68.6% -->

![68.6%](../../../assets/progress/p0686.svg)

- **Group / Grupa:** Poland & Eastern Europe (1771–1921) (*Polska i Europa Wschodnia (1771–1921)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3123](https://github.com/dbourdeau/cyphersolver/pull/3123) (`merged`)

## Summary & Notes

**Upstream title:** anchar1921: blind verification of ARAP177 CAW-WBH witness (I.301.8.660/1 pp. 44-45)

Independent blind verification (`#verify`) of document `ARAP177` (5 May 1921; Polish reception dated 6 May 1921) in `anchar1921`, using the CAW-WBH telegraph-tape witness (`I.301.8.660/1`, PDF pp. 44–45, pencil folios 43–44).

- **Source:** [CAW-WBH I.301.8.660/1 PDF (Wayback Machine)](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf) (SHA-256 `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20`, native unwatermarked embedded scans extracted for `p044` and `p045`). No scan images are committed.
- **Frozen blind file:** `targets/anchar1921/verification_kubafracek/blind_transcription.txt` (LF SHA-256 `6647c8de05132c7c765060f66ff7496ce793526c4ae64d39da185d3533bbff16`, protected with `.gitattributes` `-text`).
- **AI disclosure & blind-order caveat:** AI-assisted verification using `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check. The blind transcription was written and LF-hashed while `targets/anchar1921/` was excluded from sparse checkout, but the blind order rests on our own record because the digest is first published in this PR.
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Results (`compare_blind_kubafracek.py`, stdlib-only)

- **Blind vs `texts/ARAP177/witness.txt` (84 surviving groups, `g04`–`g87`):**
  - Group exact match (best reading): **76/84 (90.48%)** (73/84 with `?` doubts masked)
  - Digit exact match (both known): **379/382 (99.21%)**
  - Decoded pairs (width 22, 205 pairs, `key.tsv` extended 96-entry table): **198/205** exact numeric pairs and values
- **Blind vs NARA primary `collated.txt`:** 142/205 exact numeric pairs (vs 140/205 for `witness.txt`).

### Key ink adjudication findings (4× raw nearest-neighbor crops)

- **One genuine error found in `witness.txt`:** `g47` reads **`03313`** (open-left `3`), not `03318`, matching NARA `03313` and restoring pair 141 `32 = и` (`италии`) in place of `82 = ть`.
- **Masked `?` slots read on the native scan:** `g22` d4 overstruck `7` (restoring pair 193 `57 = бо`, `больше`), `g27` d1 faint `5` (restoring pair 23 `95 = "`, opening quote), `g05` d1 `1` (reception error vs NARA `4`), `g08` d3 `3` (indicator), and `g85` d5 `1:` (indicator).
- **Blind slips resolved by zoom:** `g58` d2 is `9` (diagonal tape crease mimicked `4`); `g13` d3 favors stained `6` matching `witness.txt` and NARA.
- **Tape anomalies confirmed verbatim:** `g10` (`375236`, 6 digits), `g30` (`eegff`), `g37` (`161302`), `g67` (`1249:56`), `g82` (`-?-`).

### Validation

All 6 local gates pass with exit 0:
- `docs/_check_profile.py anchar1921`: valid (1 pre-existing unknown field)
- `docs/_check_reading.py anchar1921`: clean share 1.0
- `docs/_check_terms.py anchar1921`: 0 hits
- `_texts.reading_problems`: `([], [])`
- `docs/_replay.py anchar1921 --check`: `reproduces (every difference marked)` (only line 1 `NOTES.md` hash refreshed in `SHA256SUMS.txt` after appending the verification section; all 103 other pinned data/text hashes untouched)
- `verification_kubafracek/compare_blind_kubafracek.py`: LF SHA-256 verified

### Files

- Added `targets/anchar1921/verification_kubafracek/{.gitattributes,blind_transcription.txt,compare_blind_kubafracek.py,report.md}`
- Appended `## Independent verification (22 Dec 2026, Jakub Frąckiewicz)` to `targets/anchar1921/NOTES.md` (and updated its line-1 hash in `SHA256SUMS.txt` so `replay.py` passes cleanly)
- Added `kubafracek` (`role: "verification"`), dated `verification` step, `"independent verification"`, and `"Gemini Helium High"` to `targets/anchar1921/profile.json`
