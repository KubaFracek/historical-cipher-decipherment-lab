# Kassel 4° Ms. chem. 60[3,3 alchemical recipes (ciphertext-only break)
<!-- year: 1586 -->
<!-- read: 93.8% -->

![93.8%](../../../assets/progress/p0938.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Ciphertext-only break (*Złamanie bez klucza (ciphertext-only)*)
- **Upstream PR(s):** CypherSolver catalogue `#11861` · [dbourdeau/cyphersolver#3433](https://github.com/dbourdeau/cyphersolver/pull/3433) (`closed`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/germany-central-europe/kassel1586/`](../../../cyphersolver_targets/germany-central-europe/kassel1586/)

## Summary & Notes

**Upstream title:** kassel1586 (cat. 11861): ciphertext-only break of Kassel 4° Ms. chem. 60[3,3 ff. *1r, 22r, 39v, 43r (30/32 words)

### Summary

First break (ciphertext-only) of **catalogue #11861**: all four alchemical cipher notes in **Kassel, Universitätsbibliothek, `4° Ms. chem. 60[3,3`, ff. `*1r`, `22r`, `39v`, and `43r`** (late 16th century, c. 1586; ORKA images 3, 49, 84, and 91).

- **Method:** `key recovered from ciphertext-only` — Greek-derived cursive substitution alphabet (`138` cipher signs, `19` distinct sign types, `IC = 0.0747`) with non-standard letter swaps (`pi_dbl` double-barred = `m` distinct from single-bar `pi` = `p`; crescent `c_hook` = `c`; three-loop `xi` = `z`) and one positional polyphone (Greek `chi` = `h` in `theil`/`mach`/`fleucht` and word-initial `f` in `flissen`/`feur`/`fleucht`, while `phi` = medial/final `f` in `auf`/`kopfer`), mixed with Arabic numerals (`2`, `3`) and alchemical planet symbols (`☿`, `♃`).
- **Result:** `read in part` (open avenues) — **30 / 32 cipher words read (93.8%)** across all four folios:
  - **f. `*1r` (4/4 = 100%):** *Tintura 2 theil, Venus 3 theil.* ("Tincture 2 parts, copper 3 parts.")
  - **f. `22r` (4/4 = 100%):** *Saltz auf den metalen.* ("Salt upon the metals" — directly glossing *"also hastu ein salz auf die Metalen"* beside it.)
  - **f. `39v` (14/16 = 87.5%, 2 holes):** *Drei theil kopfer, ein theil ☿ et ♃. Las Venus flissen, das ander [?zuah] [...] under ein ander.* (Immediately below a *"Desatio zu silber"* recipe using copper, tin, and mercury; `[psi]as` has hapax `psi` and `[?zuah]` is left marked uncertain.)
  - **f. `43r` (8/8 = 100%):** *☿ zu mach(en), das er das feur nimer fleucht.* ("To make mercury so that it never flees the fire" — directly glossing *"fleust nicht vor feur"* beside it.)
- **Offline statistical control (`control_test.py`):** 2,000 random permutations of the 18 mapped signs scored against `lang/lexicons/de.json.gz` on the 31 fully mapped words:
  - Strict 1:1 unedited key (`chi = h`): 4-gram LM **`z = +10.71`**, lexicon hits `23/31` (**`z = +11.61`**), `0/2000` beats (`p < 0.0005`).
  - With positional rule (`chi = f` word-initially): 4-gram LM **`z = +11.18`**, lexicon hits `25/31` (**`z = +12.71`**), `0/2000` beats (`p < 0.0005`).

### Files added (`targets/kassel1586/`)

- `transcription.txt`, `key.tsv`, `decode.py`, `decryption.txt`, `reading_de.md`, `translation_en.md`, `control_test.py`, `validation.tsv`, `NOTES.md`, `profile.json`, `WORKLOG.md`

### Local checks run

- `python docs/_check_profile.py kassel1586` → **`result: valid, 0 unknown field(s)`**
- `python docs/_check_terms.py kassel1586` → **`0 hit(s)`**
- `python targets/kassel1586/decode.py` & `python targets/kassel1586/control_test.py` → clean deterministic replay.
- `reading_review` intentionally left unset for maintainer review.

### Images & credits

- **Images:** Publicly accessible ORKA digitisation from Universitätsbibliothek Kassel (`https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/`), linked only (no scan images committed).
- **Credit:** Jakub Frąckiewicz (`@KubaFracek`, `kubafracek`), assisted by Gemini (Google DeepMind).
