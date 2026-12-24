# Gondi correspondence ff. 9r-10r (independent blind verification)
<!-- year: 1594 -->
<!-- read: 100% -->

![100%](../../../assets/progress/p1000.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3118](https://github.com/dbourdeau/cyphersolver/pull/3118) (`merged`)

## Summary & Notes

**Upstream title:** verify(gondi1594): independent blind verification of ff. 9r-10r

Independent blind verification (`#verify`) of **`gondi1594`** (Girolamo Gondi to Duke of Nevers and Rethel, 15 May 1594, BnF Français 4700, ff. 9r–10r, Gallica [`ark:/12148/btv1b90582908`](https://gallica.bnf.fr/ark:/12148/btv1b90582908/f19.item)).

### Summary
- **Scope:** Blind transcription of all **9 cipher lines** on **f. 9r** (`L1`–`L5`, 204 tokens) and **f. 10r** (`L1`–`L4`, 165 tokens) — **369 cipher glyph tokens** (15 marked `?`) — from BnF OpenAPI IIIF v3 scans (`f19`, `f21`; anonymous endpoint returned 50% scale `3709 × 2722` / `3709 × 2727`). `f. 9v` was not blind-transcribed in this pass.
- **Frozen blind file:** `targets/gondi1594/verification_kubafracek/blind_transcription.txt` (3,257 bytes, Unix LF, protected by `.gitattributes`), **LF SHA-256:** `c373735c3e60d846319b0f072046979fc6042c7e5564f9b9e5838e1afdbb9d37`.
- **Blind-order caveat:** The blind transcription was created and LF-hashed before reading any file under `targets/gondi1594/`, but the blind order rests on our own record since the digest is first published in this PR.
- **AI disclosure:** AI-assisted verification with **Gemini Helium High** (orchestrated by **Gemini Neon**). No human palaeographer checked this verification.
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Script-verified agreement (`compare_blind_kubafracek.py`)
`targets/gondi1594/` contains no raw cipher transcription file; comparison uses a strict 1-to-1 primary crosswalk from our blind tokens to George Lasry's `lasry/report/images/key_1.png` against the physical line slices of `lasry/report/readable.md`:
- **f. 9r:** `177 / 215 = 82.33%` (204 tokens, 11 `?`)
- **f. 10r:** `160 / 182 = 87.91%` (165 tokens, 4 `?`)
- **Total:** **`337 / 397 = 84.89%`** (369 tokens, 15 `?`)

### Verdict & minor discrepancies flagged (no existing reading/key/score modified)
**Confirmed in substance** against raw 3×–4× un-overlaid crops, with minor notes for maintainers:
1. **f. 9r, line 2:** `readable.md` reads `dilla`, while raw cipher ink clearly reads `della` (`a o p+~ 7`, matching interlinear *della*).
2. **f. 9r, lines 2 & 4:** `expeditione`, `medesimi`, and `ascoltando` are printed in plain Roman text (cleartext) in `readable.md` though written in cipher on the scan (only the interlinear glosses are clear).
3. **f. 10r, line 2:** `readable.md` reads `prolongare` (interlinear gloss), while the cipher encodes `q+` (`u`) → `prolungare`.
4. **`key_1.png` variant gaps on f. 10r:** A tall crossed `λ`/`7` sign appears 3× as `n` (`non`, `in`, `alcun`) alongside slashed-`7` = `a` (`duca`, `altra`), and `esser` uses a wide-barred looped `b` for `ss` distinct from the `5`-based `ss` glyph pictured in `key_1.png`.

### Files changed
- `targets/gondi1594/verification_kubafracek/.gitattributes`
- `targets/gondi1594/verification_kubafracek/blind_transcription.txt`
- `targets/gondi1594/verification_kubafracek/compare_blind_kubafracek.py`
- `targets/gondi1594/verification_kubafracek/report.md`
- `targets/gondi1594/NOTES.md` (appended verification section only)
- `targets/gondi1594/profile.json` (added verifier credit, verification entry, model, and `"independent verification"` without altering prior notes/scores/credits)

### Validation
- `python docs/_check_profile.py gondi1594` — `valid, 6 unknown field(s)` (`EXIT=0`)
- `python docs/_check_reading.py gondi1594` — `clean share 0.739, worst gondi1594 0.739` (`EXIT=0`)
- `python docs/_check_terms.py gondi1594` — `0 hit(s)` (`EXIT=0`)
- `_texts.reading_problems` — `([], [])` (`EXIT=0`)
- `compare_blind_kubafracek.py` — `SHA256 matches frozen digest: True` (`EXIT=0`)
- No scan images committed.
