# Ariosto correspondence (independent blind verification)
<!-- year: 1559 -->
<!-- read: 62.8% -->

![62.8%](../../../assets/progress/p0628.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#2989](https://github.com/dbourdeau/cyphersolver/pull/2989) (`merged`)

## Summary & Notes

**Upstream title:** ariosto1559: independent blind verification of July c. 1r & April B=z spot check

### Summary

Second transcription of `ariosto1559` July (`campori-a-1`, 15 July 1559, Estense Campori A c. 1r, IIIF manifest `f3fe3e9c-fffd-4baf-87d9-d5e2d4160635`) and post-freeze native spot check of `campori-e-39-41` (`39v:06`, `40r:22`), AI-assisted with Gemini Helium High (orchestrated by Gemini Neon); no human palaeographer review.

- **Frozen blind file (left unchanged):** `targets/ariosto1559/blind_transcription_kubafracek_20261221.txt` (SHA-256 `5b0d0d9b0d2277e40ba424975fabf1791d710b0cf4b6087b47249e16197c98d3`). The blind order rests on our own record, since the hash was first published together with the result.
- **Reproducible comparison:** `python targets/ariosto1559/compare_blind_kubafracek.py` maps our notation to `july_transcription.txt` and replays `key.tsv` (`value_reading`) on both.
  - **52 / 58 (89.66%)** aligned base positions match (**52 / 60 = 86.67%** raw marks, counting `1r:1` `o+ε` split of ligated `e` and trailing `^/`).
  - All **6** mismatches are three adjacent superscript left-shifts on `1r:2` after `ambassat` (positions 41–44 and 46–47: raised `3`, `6`, `9` placed over `σ`, `θ`, `α` instead of `θ`, `π`, `ν`). On the Estense scan, those marks stand where `july_transcription.txt` places them; this is a transcription slip in our frozen blind pass.
  - Decoding with `key.tsv` unchanged matches `july_decryption.txt` on `1r:1` (`hadettoils`) and `1r:3` (`che`), and on `1r:2` gives `alesandrogoneagaalllambassatoridamnottamadice` instead of `alesandrogoneagaalllambassatordimantotamadice` (**9 / 12** draft words match).
- **Spot check for `B = z` (not applied; `key.tsv` unchanged):** two clear cases (`40r:22` `senza mostrar`, `1r:2` `Gonzaga`) and one possible case (`39v:06` gives `apparesza` with apparent `s ^7` instead of `t ^7`, and `l` still standing before `B ^6`).
- **Status & pinned files:** no `SHA256SUMS.txt` file or `key.tsv` entry was modified. `campori-a-1` remains **decoded, not read** and `campori-e-39-41` remains **read in part**.
- **Files added/updated:** `blind_transcription_kubafracek_20261221.txt`, `compare_blind_kubafracek.py`, `verification_kubafracek.md`, `NOTES.md` (verification section placed after `Credits`), `profile.json`.

### Verification

- `python targets/ariosto1559/compare_blind_kubafracek.py` (52/58 aligned, 52/60 raw, SHA-256 verified)
- `python docs/_check_profile.py ariosto1559` — valid (1 pre-existing unknown field)
- `python docs/_check_reading.py ariosto1559` — pass
- `python docs/_check_terms.py ariosto1559` — 0 hits
- `_texts.reading_problems(Path('targets/ariosto1559'), profile)` — 0 errors (1 pre-existing April warning)
- `replay.verify_files()` — `SHA256SUMS OK`
