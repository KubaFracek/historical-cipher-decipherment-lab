# Kassel 4° Ms. chem. 60[5,2 f. 1r alchemical heading (100% blind break)
<!-- year: 1594 -->
<!-- read: 96.2% -->

![96.2%](../../../assets/progress/p0962.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Ciphertext-only break (*Złamanie bez klucza (ciphertext-only)*)
- **Upstream PR(s):** CypherSolver catalogue `#11858` · [dbourdeau/cyphersolver#3390](https://github.com/dbourdeau/cyphersolver/pull/3390) (`merged`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/germany-central-europe/kassel1594/`](../../../cyphersolver_targets/germany-central-europe/kassel1594/)

## Summary & Notes

**Upstream title:** kassel1594 (cat. 11858): ciphertext-only break of Kassel 4° Ms. chem. 60[5,2 f. 1r (26/26 words, 100%)

### Summary

First break (ciphertext-only) of **catalogue #11858**: the six-line ciphered alchemical heading at the top of **Kassel, Universitätsbibliothek, `4° Ms. chem. 60[5,2`, f. 1r** (late 16th century; ORKA image 9).

- **Method:** `key recovered from ciphertext-only` (`1:1` monoalphabetic substitution in 19 base invented/alchemical signs + 2 capital variants, `110` cipher signs, `IC = 0.0724`, plus 3 clear Arabic numerals `10`, `100`, `1000`).
- **Result:** `read` — **26 / 26 cipher words read (100.0%, 0 holes)**, giving two coherent Early New High German sentences that serve as the encrypted title and projection ratio for the clear German transmutation recipes directly below on f. 1r:
  > *Wie du den lapitem brauchen und auf ein oder ander metal werffen solt. Das ein theil 10 und von den 100 theilen ein theil 1000 theilen gut golt gibt.*
  > ("How you shall use the philosophers' stone (*lapitem*) and cast it upon one or another metal. So that one part yields 10, and of the 100 parts one part gives 1,000 parts of good gold.")
- **Offline statistical control (`control_test.py`):** 2,000 random bijective permutations of the 19 base letters scored against `lang/lexicons/de.json.gz` (merging the 3 line-wrapped words):
  - Exact lexicon hits: **25 / 26 (96.2%)** (only Latin `lapitem` absent from `de.json.gz`) vs. null `2.66 ± 2.08` (**`z = +10.72`**, `0/2000` beats, `p < 0.0005`).
  - Smoothed 4-gram character LM: `-2.6872` vs. null `-5.7269 ± 0.2906` (**`z = +10.46`**, `0/2000` beats, `p < 0.0005`).
- **Key check on f. 125v:** Inspected ORKA image 258 (`f. 125v`, noted in catalogue vetting) and confirmed it is an unrelated 9-digit-plus-symbol vowel/consonant substitution table (`a e i o u l m n r s t`).
- **Faded right margin (`L1`):** Confirmed `[C_HOOK]? [H_BAR]?` (`ch` in `brauchen`) via `(R - B)` blue-channel enhancement of the native 4312×5433 ORKA IIIF scan; documented in `NOTES.md` (`## Transcription doubts`).

### Files added (`targets/kassel1594/`)

- `transcription.txt` — neutral visual glyph IDs (`110` cipher signs, `21` glyph shapes / `22` surface tokens with `?`)
- `key.tsv` — complete 1:1 substitution table with visual descriptions and sign counts
- `decode.py` — deterministic sign-by-sign decoder producing `decryption.txt` and `validation.tsv`
- `decryption.txt` — strictly unedited raw key output
- `reading_de.md` & `translation_en.md` — normalised German reading and English translation
- `control_test.py` — reproducible offline 2,000-permutation control script (`lang/lexicons/de.json.gz`)
- `validation.tsv`, `NOTES.md`, `profile.json`, `WORKLOG.md`

### Local checks run

- `python docs/_check_profile.py kassel1594` → **`result: valid, 0 unknown field(s)`**
- `python docs/_check_terms.py kassel1594` → **`0 hit(s)`**
- `python docs/_check_reading.py kassel1594` → ran; note that the checker flags clear Arabic numerals (`10`, `100`, `1000`) in Sentence 2 as numeric tokens (no actual unread holes).
- `python targets/kassel1594/decode.py` & `python targets/kassel1594/control_test.py` → clean deterministic replay.
- `reading_review` intentionally left unset for maintainer review.

### Images & credits

- **Images:** Publicly accessible ORKA digitisation from Universitätsbibliothek Kassel (`https://orka.bibliothek.uni-kassel.de/viewer/image/1543834707658/9/`), linked only (no scan images committed).
- **Credit:** Jakub Frąckiewicz (`@KubaFracek`, `kubafracek`), assisted by Gemini (Google DeepMind) for image inspection, transcription, key recovery, and scripting.
