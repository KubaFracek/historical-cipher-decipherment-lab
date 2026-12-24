# A. C. Sloan 1884 Odd Fellows passwords (100% ciphertext-only break)
<!-- year: 1883 -->
<!-- read: 100% -->

![100%](../../../assets/progress/p1000.svg)

- **Group / Grupa:** Americas & Modern Ciphers (1871–1944) (*Ameryki i szyfry nowożytne/XX w. (1871–1944)*)
- **Type / Typ:** Ciphertext-only break (*Złamanie bez klucza (ciphertext-only)*)
- **Upstream PR(s):** CypherSolver catalogue `#11893` · [dbourdeau/cyphersolver#3530](https://github.com/dbourdeau/cyphersolver/pull/3530) (`open`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/americas-modern/sloan1883/`](../../../cyphersolver_targets/americas-modern/sloan1883/)

## Summary & Notes

**Upstream title:** sloan1883 (cat. 11893): ciphertext-only break of A. C. Sloan 1883 Odd Fellows password cipher (6/6 words, 34/34 signs)

### Summary

- **Target:** `targets/sloan1883/` (catalogue `#11893`)
- **Document:** A. C. Sloan, D.D.G.S. (Las Vegas, New Mexico Territory) to a lodge brother, 28 December 1883 — Huntington Library, William G. Ritch Papers, WGR R6-D233 ([UNM Digital Collections `ritchpapers/1953`](https://nmdigital.unm.edu/digital/collection/ritchpapers/id/1953)).
- **Result:** **100% ciphertext-only break** (`34/34` cipher signs, `6/6` enciphered words, `16` distinct geometric/symbolic signs). Although the archival record calls the signs "Masonic secret code", the sender's title (`D D G S`, District Deputy Grand Sire), the abbreviations `A T P W` / `S A P W`, and the recovered plaintext confirm an Independent Order of Odd Fellows (I.O.O.F.) password circular for 1884:
  - `A T P W for 1884.` → **`what cheer`**
  - `Explanation` → **`welcome`**
  - `S A P W` → **`our great`**
  - `Explanation` → **`fraternity`**

### Method & Offline Controls (`targets/sloan1883/scripts/control.py`)

All tests run offline against `lang/lexicons/en.json.gz` (29,657 alphabetic English words), with zero cribs and no external key card:

1. **Exhaustive zero-crib exact-CSP uniqueness:** Exactly **1** bijective mapping from the 16 signs to `a–z` decodes all 6 word-spaced groups to valid English words: `what cheer` / `welcome` / `our great` / `fraternity`.
2. **Shuffled-ciphertext CSP null (`1,000` shuffles):** Random permutations of the 34-token multiset partitioned into the same word lengths `[4, 5, 7, 3, 5, 10]` admit a valid 6-word English bijection **0 / 1,000** times (`p < 0.001`).
3. **Split-half held-out cross-validation:** The two halves share 5 sign types (`BOX=a`, `CARET=o`, `O=e`, `SPIRAL=r`, `Z=t`):
   - Fixing the 10 signs from Half 1 (`A.T.P.W.`) covers **12/18 tokens (66.7%)** of Half 2 (`S.A.P.W.`) and uniquely determines `our great fraternity` (1 valid lexicon solution).
   - Fixing the 11 signs from Half 2 (`S.A.P.W.`) covers **8/16 tokens (50.0%)** of Half 1 (`A.T.P.W.`) and uniquely determines `what cheer welcome` (1 valid lexicon solution).
4. **Random-key control (`10,000` random 16-letter bijections on the real ciphertext):**
   - Lexicon word hits: real **6/6** vs null mean `0.0656`, sd `0.2492`, max `2`, **`z = +23.81`** (`0/10,000 >= real`).
   - Word-padded character-bigram log-probability: real `-5.3717` vs null mean `-8.3731`, sd `0.6917`, max `-6.3231`, **`z = +4.34`** (`0/10,000 >= real`).

### Validation

- `python docs/_check_profile.py sloan1883`: valid, 0 unknown fields (`reading_review` intentionally omitted for maintainer review).
- `python docs/_check_terms.py sloan1883`: `0 hit(s)`.
- `python targets/sloan1883/scripts/decrypt.py`: `6/6` words, `34/34` signs decoded verbatim.
- Note on `docs/_check_reading.py`: the short manuscript letter contains clear date numerals (`28`, `1883`, `1884`) and spaced initials (`A T P W`, `S A P W`, `A C`, `D D G S`), which `_check_reading.py` flags as unrecognized tokens; all 6 enciphered words (`34/34` signs) decode verbatim with zero holes.

### Disclosure

Prepared by `@KubaFracek` with Gemini assistance (visual transcription from the UNM IIIF scan, exhaustive lexicon CSP, statistical controls, and write-up).
