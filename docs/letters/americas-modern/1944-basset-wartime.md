# Basset 1944 cipher (verified transcription & controlled negative tests)
<!-- year: 1944 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Americas & Modern Ciphers (1871–1944) (*Ameryki i szyfry nowożytne/XX w. (1871–1944)*)
- **Type / Typ:** Transcription & controlled negative study (*Transkrypcja i kontrolowana analiza negatywna*)
- **Upstream PR(s):** CypherSolver catalogue `#6106` · [dbourdeau/cyphersolver#3200](https://github.com/dbourdeau/cyphersolver/pull/3200) (`merged`)

## Summary & Notes

**Upstream title:** basset1944 (cat. 6106): verified transcription, A-Z/WOK diagnostics, and controlled negative tests

### Summary

Investigation, independent scan verification, structural cipher-family proof, and controlled negative tests for catalogue entry **#6106** (*Raymond Basset (Gourmette) to the BCRA via St George Violet, 1 August 1944*, SHD `GR 28 P 11 75` / `GR 28 P 11 77`, Musée de la Résistance en ligne `media 9312 verso`).

- **Outcome:** `not read` (`not solved`; no key or reading claimed).
- **Files added (`targets/basset1944/`):**
  - `A2398_77.txt` — diplomatic transcription of all 58 five-letter groups (290 letters), full teleprinter header/footer, marginalia, and the three printed Morse reception alternatives.
  - `solve_and_control.py` — deterministic script (`lang/lm.py`, `fr-modern` order-4 no-space LM) reproducing all structural statistics, planted power controls, and equal-budget matched shuffled controls.
  - `NOTES.md`, `WORKLOG.md`, `profile.json` — full archival/cryptanalytic record (AI model: `Gemini Neon High`; no independent human palaeographer check; no self-assigned `reading_review`).
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Key findings

1. **Independent transcription & comparison vs ShadowWolf (2021):**
   - Verified 100% agreement (**58/58** base five-letter groups, 290/290 letters) against ShadowWolf's 4 Dec 2021 Cipherbrain transcription from full and 3x zoomed crops of `9312 verso`.
   - Recorded the three printed parenthetical Morse alternatives omitted in the 2021 transcript: `NEEV(U)N` (grp 17), `T(E)JELR` (grp 25), and `FRPES(D)` (grp 50), plus the `GR: 59` vs 58 five-letter groups + trailing `290` count discrepancy.
2. **Archival proof of A-Z (Worked-Out Key) use in August 1944 (`media 9317`):**
   - Inspected sibling Gourmette dispatch `media 9317` (SHD `GR 28 P 5 49`, 15 August 1944), whose header explicitly prints **`A Z D 1`**, confirming that Gourmette was still using the SOE/BCRA A-Z worked-out-key double-transposition system in August 1944 (and matching the parenthetical Morse-alternate notation and teleprinter layout of `A 2398/77`).
   - Confirmed `media 9312 recto` (18 Sep 1942, Réseau Johnny) is unrelated and checked neighbouring museum media `9308`–`9321` for any parallel `ERMAS` witness (none found).
3. **Structural proof & controlled negative tests (`solve_and_control.py`):**
   - Inner 275-letter body (excluding repeated `ERMAS` indicator and group 2 `XERRB`): **IC = 0.07339** (290 letters: `0.07360`), 24 distinct letters (`W = 0, Y = 0`), 42.55% vowels, chi-squared = `273.84` vs uniform, flat periodic IC (`0.0666–0.0794`), French unigram Pearson `r = 0.9185` / cosine `0.9600` — ruling out OTP and polyalphabetic substitution and confirming a transposition of French plaintext.
   - Affine/Caesar/Atbash, Vigenère/Beaufort (`p = 1..25`), MASC SA (planted `9317` control `-3.0230` vs real `-4.0711` inside 10 shuffles `-4.1726 ± 0.1221`, `z = +0.83`), Rail Fence, Route/Scytale, periodic block permutations, contextual keywords, the 1942 recto 22-column key, and single columnar transposition SA (`W = 2..30`, both directions; planted controls recover cleanly while real `-4.0110` matches shuffled `-4.0487`) all fail.
   - Same-key DCT SA recovers planted `W = 7` (`-2.6567`) while real sits in noise (`-4.8140`), and loses power at `W >= 10` and on two-key WOK widths; without the A-Z silk key sheet or depth under `ERMAS` (and given London's own `THIS IS INDECIPHERABLE-` notice), the message remains open.

### Validation

- `python docs/_check_profile.py basset1944` → `valid, 0 unknown field(s)`
- `python docs/_check_reading.py basset1944` → exit `0`
- `python docs/_check_terms.py basset1944` → `0 hit(s)` (`NOTES.md` and `WORKLOG.md` also linted: `0` rule hits, `0` em-dashes)
- `_texts.reading_problems(...)` → `([], [])`
- `python targets/basset1944/solve_and_control.py` → deterministic pass (exit `0`)
