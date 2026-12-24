# Amadé / SNA box 136 Saxon cipher (prefix-free grammar & controls)
<!-- year: 1824 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Transcription & controlled negative study (*Transkrypcja i kontrolowana analiza negatywna*)
- **Upstream PR(s):** CypherSolver catalogue `#5300` · [dbourdeau/cyphersolver#3197](https://github.com/dbourdeau/cyphersolver/pull/3197) (`merged`)

## Summary & Notes

**Upstream title:** targets/amade136: transcribe SNA box 136 Saxon cipher (#5300), prefix-free grammar, sibling check, and controls (not solved)

### Summary

Records a complete diplomatic transcription, structural analysis, archival sibling comparison, and controlled cryptanalysis attempt for **catalogue #5300** (*Saxon diplomatic cipher letter from the Amade-Üchtritz papers, box 136*, Slovenský národný archív, Bratislava; HistoCrypt 2023, p. 4, fig. 7).

**Outcome:** `not read` / `not solved`. No key was recovered and no coherent plaintext was produced.

### Key findings
- **Transcription (`transcription.txt`, `transcription_raw.txt`):** All 269 continuous digits across 5 lines (`52, 54, 56, 53, 54`) under the clear heading `Monsieur` verified on 2.2× zoomed crops of the native `1662 × 1484` JPEG XObject, including the Line 2 recto underline spanning `412 377` (`412377`) and both allographs of `5` (flat-topped and hookless S-curve).
- **Prefix-free 1/2/3/4-digit codebook grammar:** Contemporary under-baseline segmentation ticks divide the 5 lines cleanly into **101 tokens** (**66 distinct**, IC `0.0111`, Chao1 `V >= 204.1`):
  - `9` -> 1-digit (`3` tokens; digit `9` never occurs inside any multi-digit group: `0/266`, exact binomial `p = 6.74e-13`),
  - `1x, 2x, 5x–8x` -> 2-digit (`37` tokens, `19` distinct; leading `0` never occurs),
  - `3xx, 4xx` (excluding `35x, 45x`) -> 3-digit (`52` tokens, `38` distinct; `0/52` final `0`, `p = 4.17e-3`),
  - `35xx, 45xx` -> 4-digit (`9` tokens, `8` distinct).
  All 5 lines parse cleanly to the exact final digit with zero carry-over (`1/100,000` per-line digit shuffles, `p = 1e-5`; `0/100,000` with zero internal `9`, `p < 1e-5`), which also rules out periodic mod-10 additive superencipherment.
- **Box-136 sibling & archival key comparisons (`sibling_tmmp2022_fig8.txt`):** Transcribed the separate German plaintext-paired box-136 dispatch in Antal & Marák (TMMP 2022, p. 73 / PDF p. 9, fig. 8; 347 digits, 155 groups, 78 distinct) and recovered partial key values (`558 25 = die`, `582 = si`, `583 = ch/sch`, `776 = zu`, `999 = mehr`, `16 87 = und`). It uses a different key (`8.4%` digit `9` inside groups, 2-digit `3x`, 3-digit `2xx/5xx–9xx`, `0/13` diagnostic 3-digit codes shared). Published Amade-Üchtritz witnesses from boxes 138, 139, 141, and 150 (`uchtritz1805`) are likewise structurally incompatible.
- **Controlled cryptanalysis (`reproduce_controls.py`):** Offline stdlib script using committed `lang/lexicons/{fr,de}.json.gz` confirms solver power on a synthetic 98-char French bijective monoalphabetic control (`z = +3.10`, `beats 20/20`), shows a cardinality-matched homophonic control (`N=98, V=55`) is underdetermined (`z = -0.12`, `10/20`), and shows `#5300` stays inside equal-budget matched shuffled controls across French and German prefix-free (10-seed real mean vs no-self-adjacency shuffles: FR `z = -0.14`, DE `z = +0.14`), monotonic length-preserving, fixed-width 2-digit, and bijective 2-digit-only tests.

### Credits & disclosure
- `antal_eugen` (`new cipher`): published the box-136 facsimile (HistoCrypt 2023 fig. 7) and comparison specimen (TMMP 2022 fig. 8) with Marák, Zajac, Lengyelová, and Duchoňová.
- `kubafracek` (`transcription`, `solution` — attempt recorded, not solved), working with **Gemini Neon High** (no human palaeographer check).

### Local validation
- `python docs/_check_profile.py amade136` -> `valid, 4 unknown field(s)`
- `python docs/_check_reading.py amade136` -> exit 0
- `python docs/_check_terms.py amade136` -> `0 hit(s)`
- `_texts.reading_problems(...)` -> `([], [])`
- `python targets/amade136/reproduce_controls.py` -> `All checks passed`
