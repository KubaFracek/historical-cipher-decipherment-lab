# Badalocchio cipher letter (rechecked transcription & matched controls)
<!-- year: 1593 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Transcription & controlled negative study (*Transkrypcja i kontrolowana analiza negatywna*)
- **Upstream PR(s):** CypherSolver catalogue `#3995` · [dbourdeau/cyphersolver#3000](https://github.com/dbourdeau/cyphersolver/pull/3000) (`merged`)

## Summary & Notes

**Upstream title:** Add badalocchio1593 (catalogue 3995): rechecked transcription, caret pattern, Pangoleen key test, fr. 3995 check, and matched controls

Submission of **`badalocchio1593`** (catalogue **3995**, BnF MS Français 4687, no. 41, f. 89r, Gallica `btv1b90075058` views 97–98) as **`not read`** (`not solved`).

### Summary
- **Full 11-line transcription (rechecked 2026-12-22):** 453 active visual sign tokens (67 distinct raw base+diacritic tokens, plus 1 struck-out mark on `L02`). Confirms the full decimal range `0–9` (double-loop `w` = `8`, `g`-shaped `9`, tall long-`s` `S` distinct from `5`), correcting the earlier `0–7` note.
- **Caret (`^c`) strong pattern (not proof of a null):** `33/33` on even digits (`p = 1.16e-10`) and `32/33` at even run positions (`p = 3.96e-09`, sole exception `L01` `2^c` at index 3). In 2,000-shuffle repeat tests, removing `^c` raises `bigram_pairs` (`z = +3.21` vs. `+2.77`) and `4gram_pairs` (`z = +14.87` vs. `+12.87`), but does **not** raise `trigram_pairs` (`z = +6.69` vs. `+6.94`).
- **Earlier work & key checks:**
  - Tests **Pangoleen's rebuilt 1592–93 Badalocchio key** (`BnF fr. 4700 ff. 85r, 65r, 80r`) and **Nevers's 1 May 1593 minute key** (`f. 72r`) in `test_pangoleen_key.py`. Digits `8` and `9` are only 9.5% of `f. 89r`, and Italian bigram scores sit inside 200 digit shuffles (`z = -0.02` to `+1.06`, Nevers `z = +0.45`).
  - Checks **BnF MS Français 3995** (key **no. 56**, Jan 1592 Badalocchio key, plus nos. 57, 62–64, 73, 74, 76). No. 56 uses division-sign nulls over both odd and even numbers and number+symbol word codes; it does not support the caret rule or capital-letter codes and does not decrypt `f. 89r`.
  - Credits **Gennaro Cassiani (2014)**, **Pangoleen / Paolo Rosson (`rosson`)**, **Brice Dudout's lead (`dudout`)**, and **Satoshi Tomokiyo (`tomokiyo`)**.
- **Reproducible scripts & matched controls:**
  - `analyze_and_control.py`: raw counts, caret pattern, `12..55` mutual information (`n = 163`, `MI = 0.4536 bits`), `B -> 25..32` (`9/10`, `p = 0.00001` uncorrected post-hoc window) and all-capital follower lists, 2,000-shuffle repeat tests, and 4-language (Italian, Latin, French, Spanish) equal-budget homophonic SA controls (`z = +0.11, +1.94, +0.66, +1.70`; no coherent plaintext).
  - Earlier exploratory monoalphabetic, bigram, Caesar/Vigenère, and columnar transposition sweeps are marked as not reproducible from the repository.
