# La Garde to William of Orange (period-7 bidirectional DOMINUS break)
<!-- year: 1577 -->
<!-- read: 94.6% -->

![94.6%](../../../assets/progress/p0946.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Ciphertext-only break (*Złamanie bez klucza (ciphertext-only)*)
- **Upstream PR(s):** CypherSolver catalogue `#11564` · [dbourdeau/cyphersolver#3434](https://github.com/dbourdeau/cyphersolver/pull/3434) (`merged`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/france-diplomacy/lagarde1577/`](../../../cyphersolver_targets/france-diplomacy/lagarde1577/)

## Summary & Notes

**Upstream title:** lagarde1577 (cat. 11564): ciphertext-only break of La Garde to William of Orange (1577), period-7 bidirectional DOMINUS key (37/37 words)

### Summary

First break (ciphertext-only) of **catalogue #11564** (`targets/lagarde1577/`): **La Garde to William of Orange, 28 November 1577** (`Koninklijk Huisarchief, The Hague, A 11/XIV C/G-1`, WVO nr. 6179; Groen van Prinsterer, *Archives* VI, pp. 249–251, where all six cipher passages were left blank).

- **Method:** `key recovered from ciphertext-only` — **Period-7 bidirectional polyalphabetic substitution** on the 24-letter 16th-century French/Latin alphabet (`abcdefghiklmnopqrstuvxyz`, `i/j` and `u/v` merged, `w` omitted) using the Latin keyword **`DOMINUS`** (`[3, 13, 11, 8, 12, 19, 17]` 0-based), reset at the start of each passage:
  - **Bare `n` (1–24):** `P = (K[pos mod 7] + (n - 1)) mod 24` (forward count from key letter)
  - **Overlined/macron `n_` (1–24):** `P = (K[pos mod 7] - (n - 1)) mod 24` (backward count from key letter)
  - **Homophonic macron check:** `n = 1` (`0/11` barred) and `n = 13` (`0/4` barred) are never overlined, while distances `1..11` mix bare and barred freely (`43/171 = 25.1%` barred).
  - **Manuscript separators:** tall vertical marks (`;`, `/`, `†`, `||`, and crossed-circle marks) sit strictly at 7-letter `DOMINUS` cycle boundaries.
- **Result:** `read` — **37 / 37 cipher words read** across all six passages on pp. 2–3 (**186 numeric tokens**; **183 / 186 digits [98.4%] exact** and **34 / 37 words [91.9%] strictly literal**, with three single-letter scribal slips/omissions bracketed transparently: `d'occ[a]sion`, `lettre[s]`, `l[e]tre`):
  - **P1 (p. 2):** `{Quant aux}` **seigneurs et chefz du camp**
  - **P2 (p. 2):** `{de bien faire la guerre et}` **n'y aperceoy poinct d'occ[a]sion de defiance**
  - **P3 (p. 2):** `{qu'il est necessaire qu'elle}` **continue a les entretenir des plus honnestes lettre[s] qu'elle pourra**
  - **P4 (p. 3):** `{que ung bon moyen de}` **lever la defiance audict sieur de Lalaing** (35/35 exact)
  - **P5 (p. 3):** `{seroit bon de luy escripre}` **de sa main quelque bonne l[e]tre**
  - **P6 (p. 3):** `{ou il y eust quelque chose}` **qui luy gouste** (12/12 exact)
- **Matched equal-budget statistical validation (`validate_dominus.py`, `lang/lm.py` `fr-1600-letters`, order 4, no spaces):**
  - Real `DOMINUS` (bidirectional): **`-1.7946`** nats/char (ignoring macrons drops to `-3.4884`, `Δ = +1.6938`; inverting macrons drops to `-4.9244`, `Δ = +3.1298`).
  - Blind coordinate ascent (`L = 7`, zero cribs): recovers exact **`dominus`** (`-1.7946`).
  - Null 1 (200 random 7-letter keys): mean `-5.5612 ± 0.3497`, max `-4.5776` → **`z = +10.77 sd`**.
  - Null 2 (12 token-shuffled controls, equal-budget blind refit): mean `-4.0933 ± 0.1029`, max `-3.8725` → **`z = +22.35 sd`**.
  - Period sweep `L = 1..10`: sharp unique peak at **`L = 7`** (`-1.7946` vs. next best `-3.8851` at `L = 10`).
  - Flattened compound-token `docs/_validate.py lagarde1577` run (117 types on 186 tokens) is also reported transparently in `NOTES.md` and `profile.json`.

### Files added (`targets/lagarde1577/`)

- `transcription.txt`, `key.tsv`, `decode.py`, `decryption.txt`, `reading.md`, `translation_en.md`, `validate_dominus.py`, `validation.tsv`, `NOTES.md`, `profile.json`, `WORKLOG.md`

### Local checks run

- `python docs/_check_profile.py lagarde1577` → **`result: valid, 0 unknown field(s)`**
- `python docs/_check_terms.py lagarde1577` → **`0 hit(s)`**
- `python docs/_check_reading.py lagarde1577` → `reading.md` (`92.2%` known, 16th-c. spellings `chefz`, `aperceoy`, `occ[a]sion`).
- `reading_review` intentionally left unset for maintainer review.

### Images & credits

- **Images:** Publicly accessible WVO digitisation from Huygens ING / Koninklijk Huisarchief (`https://resources.huygens.knaw.nl/media/wvo/images/06000-06999/06179.pdf`), linked only (no scan images committed).
- **Credit:** Jakub Frąckiewicz (`@KubaFracek`, `kubafracek`), assisted by Gemini (Google DeepMind).
