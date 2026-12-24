# Wolfenbüttel HAB 123 Blank. alchemical recipes (System 2 key extension)
<!-- year: 1700 -->
<!-- read: 62.7% -->

![62.7%](../../../assets/progress/p0627.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#3807` · [dbourdeau/cyphersolver#3191](https://github.com/dbourdeau/cyphersolver/pull/3191) (`merged`)

## Summary & Notes

**Upstream title:** hab123blank (#3807): decode ff. 48v-49v, extend System 2 key, and validate statistically

### Summary

Extends `targets/hab123blank` (Wolfenbüttel, HAB `Cod. Guelf. 123 Blank.`, catalogue `#3807`), building on Brice Dudout's earlier solution and partial reading of `f. 59v` (PR #1027). All prior files, transcriptions, key (`key.tsv`), reading (`reading.md`/`reading.tsv`), maintainer `reading_review` (grade B), and credits from Brice Dudout and Hans Butzmann are preserved untouched.

### What this PR adds
1. **Earlier cipher passages on `ff. 48v–49v` (scans `00098–00100`):**
   - Transcribed and decoded 214 cipher tokens (1,174 symbols; 211 words after joining three line-break splits) in `transcription_98_100.txt`, deterministic unedited `decryption_98_100.txt`, `reading_98_100.md`, and `translation_en_98_100.md`.
   - Contents: alchemical ingredient lists (*oleum vitrioli*, *sal borax*, *alumen plumosum*, *sal armoniacum*, *sanguis draconis*, *sal alkali*, *salnitri*, *sal alenbrot*, cinnabar, sublimed mercury), recipe headings (*a cristoffero monacho*, *flamberger*), and short dissolution/coagulation notes.
   - Strict read-bar count (every supplied/altered letter, single-letter slip, and polyphonic `9 -> q` / `x -> x` marked and counted as a hole): **115 of 211 cipher words strictly sure (`0.545`, 96 holes)**. Marked **`decoded, not read`** in `profile.json` (no self-assigned `reading_review`).
2. **Completed System 2 substitution key (`key_extended.tsv`) + deterministic decoder (`decode.py`):**
   - Preserves Brice Dudout's frozen `key.tsv` untouched and adds `key_extended.tsv` (27 rows), confirming the previously open/rare signs from scans `00098–00104`:
     - **`4 = f`** (*cristoffero*, *fundo*, *flamberger*, *hofmenen*, *critoffero*) — completes the `1..9 = b..m` consonant series.
     - **`7 = k`** (*alkali* twice on `00098`, *khrolo* on `00101`, alongside *schlacken* on `f. 59v`).
     - **`z = z`** (*zinobrii* on `00100`); **`y = y`** (*rostayscherin* on `00103`); allographs `j = b`, `s = g`, `T = r`, `e = t`.
   - Cross-folio spot checks (`control_test.py`): scan `00101` r. 72 (`b 76tp8p` → *a khrolo*, matching facing index *aquae Caroli*), `00103` r. 81 (*hofmenen rostayscherin*), `00104` r. 88 (*a critoffero*), `00117` (*margaret*).
   - Independent cross-check of `f. 59v` in `transcription_59v.txt`, `decryption_59v.txt`, `reading_59v.md` (**104 of 152 cipher words strictly sure, `0.684`, 48 holes**), and `translation_en_59v.md` (alongside Brice Dudout's primary `reading.md`, `106/169 = 0.627`).
3. **Statistical validation & matched/negative controls:**
   - **Official `docs/_validate.py hab123blank`** on `validation.tsv` (fresh 1,167-sign corpus of scans `00098–00100`, 24 types, 48.62 tokens/type, `la` order-4 model, polyphony `0.0`): reading `-2.733` per letter vs 200 random keys (mean `-5.836`, SD `0.511`, max `-4.190`, **`z = 6.1`**, `p = 0.005`) and 6 annealed shuffled-ciphertext refits (mean `-3.572`, SD `0.041`, max `-3.525`, **`z = 20.7`**, `p = 0.1429`); annealer power `-2.680` → **verdict: `pass`**.
   - **Cross-folio control (`control_test.py`):** 22-entry `verification/key_from_98_100.tsv` scored `-8.1686` per trigram on `verification/transcription_59v_frozen.txt` vs 200 shuffled random keys (mean `-13.0789`, SD `0.8788`, max `-10.9826`, **`z = 5.59`**, beats **200/200**). Negative control: scan `00096` reciprocal table scores `-16.2418` (`z = -3.60`), reproducing Brice Dudout's 2 Dec 2026 finding of at least two systems in the volume.
   - *Order caveat:* All three frozen files in `verification/` (LF SHA-256 in `verification/SHA256SUMS`, protected via `.gitattributes -text`) and the `control_test.py` result are submitted together in this PR rather than pre-published on GitHub before running (and `f. 59v` K1 was already on `main`), so the internal blind/held-out ordering rests on our own record.

### Sources, image terms & credits
- **Images:** Herzog August Bibliothek Wolfenbüttel digital library (`http://diglib.hab.de/mss/123-blank/start.htm?image=00098`, `00099`, `00100`, `00120`; HAB scans carry a CC BY-SA 3.0 DE footer badge). Studied online only; **no manuscript images or crops are committed**.
- **Attribution & AI disclosure:** Prior solution and `f. 59v` reading by Brice Dudout (`dudout`, PR #1027); catalogue identification by Hans Butzmann (`butzmann`, 1966). This extension by Jakub Frąckiewicz (`kubafracek`) using **Gemini Helium High** (Google; image inspection, transcription, key extension, control test) and **Gemini Neon** (Google; strict read-bar audit, deterministic decode check, statistical validation). No human palaeographer check was performed.

### Local validation gates
- `python docs/_check_profile.py hab123blank` → `result: valid, 0 unknown field(s)`
- `python docs/_check_reading.py hab123blank` → `translated 2/2, plus 1 decoded, not read`
- `python docs/_check_terms.py hab123blank` → `hab123blank: 0 hit(s)`
- `_texts.texts_problems` → `[]`; `_texts.reading_problems` → `[]` hard errors
- `python -I targets/hab123blank/decode.py --check` → `MATCH` on both `decryption_59v.txt` and `decryption_98_100.txt`
- `python targets/hab123blank/control_test.py` → all 3 SHA-256 `[OK]`, `z = 5.59` (`200/200`), 00096 negative control `z = -3.60`
- `python docs/_validate.py hab123blank` → `verdict: pass`
