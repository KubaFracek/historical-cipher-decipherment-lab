# René de Birague cipher letter of 1571 (independent blind verification)
<!-- year: 1571 -->
<!-- read: 100% -->

![100%](../../../assets/progress/p1000.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3121](https://github.com/dbourdeau/cyphersolver/pull/3121) (`merged`)

## Summary & Notes

**Upstream title:** birago1571: independent blind verification (kubafracek)

### Summary

Independent blind verification (`#verify`) of `birago1571` (Lodovico Birago to Duke of Nevers, 5 April 1571, Bibliothèque nationale de France, Département des manuscrits, Français 3252, ff. 36r–37r; Gallica `ark:/12148/btv1b9060232m`, OpenAPI IIIF v3 canvases `f37` and `f38`).

- **AI disclosure:** AI-assisted verification with `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check.
- **Blind-order caveat:** The blind order rests on our own record, since the LF SHA-256 digest of `blind_transcription.txt` is first published together with this verification in this PR.
- **Archive credit:** Bibliothèque nationale de France, Département des manuscrits, Français 3252, ff. 36r–37r (`https://gallica.bnf.fr/ark:/12148/btv1b9060232m/f37.item`).
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Blind artifact & script-verified results

- `targets/birago1571/verification_kubafracek/blind_transcription.txt` (LF SHA-256: `c161a54ff7320ad1491887831ec13abc257ebcc41293d0d50aa8ac97d0243149`, protected by `.gitattributes` `-text`, 3,810 bytes, 0 CRLF).
- **Coverage:** all 6 cipher passages across ff. 36r–37r (28 cipher lines, 932 tokens vs 923 reported by Lasry, 59 unique base signs vs 60 reported).
- **Replay (`compare_blind_kubafracek.py`, stdlib-only):** `908 / 932 = 97.4%` mapped via `lasry/report/images/key_2.png`; strict single-value replay aligned against bold deciphered spans in `lasry/report/readable.md` yields **708 / 797 = 88.8%** (`f36r`: 436/494 = 88.3%; `f36v`: 243/268 = 90.7%; `f37r`: 29/35 = 82.9%).
- Because `targets/birago1571` holds no machine-readable cipher transcription or JSON key file, the script replays `key_2.png` directly and prints the full symbol crosswalk, polyphone notes, line-by-line decode output, and every non-equal span.

### Highlights for maintainers

- Visual polyphones/homophones confirmed on 3× raw-ink crops: `≠` (`o`/`t`), single-bar `θ-` (`f`) vs double-bar `θ=` (`r`), `b` (`s`/`l`/`m`), `Bbar` (`t`/`r`), `x` (`l`/`b`), plain `8` (`et`/`a`).
- Extra readable cipher text omitted or marked `?` in `readable.md`: `f36r.2.7` plain `8` between *il* and *hauendomi*; `f36r.2.10` 9 tokens (`guiuacesa`) + closing `◇` after *non se?*; `f36v.1.6` (*come noi* plus `2 7`, `4 7`, `ng`); `f36v.3.2` horizontal strike-through across `f ρ my +` and `ng`; `f37r.1.1` 16 tokens (`secosnuireuscise`) before *et di subito sarebe*.
- Existing scores, readings, translations, and Lasry report files are unchanged; new `verification` credit (`kubafracek`), dated `solution` entry, and `gemini-helium-high` model entry added to `profile.json`, and `## Independent verification (22 Dec 2026, Jakub Frąckiewicz)` appended to `NOTES.md`.

### Validation

- `python docs/_check_profile.py birago1571` → valid (EXIT=0)
- `python docs/_check_reading.py birago1571` → clean share 0.856 (EXIT=0)
- `python docs/_check_terms.py birago1571` → 0 hits (EXIT=0)
- `_texts.reading_problems(...)` → `([], [])` (EXIT=0)
- `python targets/birago1571/verification_kubafracek/compare_blind_kubafracek.py` → PASS (EXIT=0)
