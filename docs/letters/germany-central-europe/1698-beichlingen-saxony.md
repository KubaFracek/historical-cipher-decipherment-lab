# Wolf Dietrich von Beichlingen cipher (transcription & matched controls)
<!-- year: 1698 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Transcription & controlled negative study (*Transkrypcja i kontrolowana analiza negatywna*)
- **Upstream PR(s):** CypherSolver catalogue `#4595` · [dbourdeau/cyphersolver#3114](https://github.com/dbourdeau/cyphersolver/pull/3114) (`merged`)

## Summary & Notes

**Upstream title:** beichlingen1698: transcription, structural analysis, and matched controls for catalogue #4595 (not solved)

Adds target folder `targets/beichlingen1698` for catalogue entry **#4595** (*Anonymous French letter in geometric cipher from the Beichlingen papers, 27 [month enciphered] 1698*; Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv), Loc. 08572/11, Teil 2`, *Chiffern* packet, unnumbered folded sheet after fol. 1071, frames `1198–1200`).

### Outcome
- **Not solved (`not read`)** — no key survives in the packet and no solver configuration beat 12 length-matched shuffled controls. No plaintext is claimed.
- **Packet survey (frames `1195–1201`):** Confirmed the *Chiffern* packet holds only a German nomenclator word list (fol. 1070) and a numeric substitution table (fol. 1071) before the next packet (*Varia*, fol. 1072, frame `1201`).
- **Feature-level transcription:** Clear French phrases plus all **158 geometric cipher tokens** (**84 distinct `FRAME_MARK` glyphs**, `IC = 0.0177`) across frame `1198` (recto), frame `1199` (verso including `27° [BL_eq TL_dd PI_barTop BL_c] 1698` and oversized closing line `V03`), and **frame `1200`** (turned fold, rotated 90° clockwise, 17 additional cipher tokens). Visually doubtful shapes are flagged `?` and itemized in `NOTES.md ## Transcription doubts`.
- **Structural findings (`solve_and_control.py`):**
  - Chao1 estimated vocabulary: **148.8 symbols** (Good-Turing coverage `0.682`, `f1 = 50`, `f2 = 19`), ruling out a simple 26-letter monoalphabetic cipher.
  - Strong frame–mark coupling: `MI(frame, mark) = 1.531 bits` vs. `1.152 ± 0.051` permuted (`p < 0.001`).
  - Repeated full-token excess: 2-gram `9` vs. `2.51` (`p = 0.0010`), 3-gram `1` (`TL_odot TL_dd PI_dd` in `L13` and `L16`) vs. `0.03` (`p = 0.0340`); marks alone and frames alone show no repeat excess.
  - Date month frames `BL TL PI BL` rule out frames alone as 1-to-1 letters.
- **Simulated annealing vs. 12 matched shuffled controls (`fr`/`de`/`la` 4-gram LMs from `lang/lexicons/`):**
  - Best result: `[de] MARKS_RAW` `z = +0.95` (`p = 0.231`). `[fr] FULL_HOMO` overfits both real (`-3.3827`) and shuffled (`-3.3570`) data above clear French (`-3.7971`), `z = -0.61` (`p = 0.846`).

### Files
- `targets/beichlingen1698/transcription.txt` — clear French context and feature-level cipher transcription
- `targets/beichlingen1698/cipher_tokens.txt` — pure 158 cipher tokens (measured with `docs/_check_profile.py --measure`)
- `targets/beichlingen1698/solve_and_control.py` — reproducible statistics, permutation tests, and matched-control SA solver
- `targets/beichlingen1698/NOTES.md` — packet survey, structural findings, control table, transcription doubts, remaining gaps, and escalation notes
- `targets/beichlingen1698/WORKLOG.md` — session log
- `targets/beichlingen1698/profile.json` — validated target profile (`not read`, `not solved`)

No scan images, generated files, or self-assigned `reading_review` are included. Single AI-assisted transcription and analysis (`Gemini Helium High`, orchestrated by `Gemini Neon`); no human palaeographer check has been performed.
Credit: Jakub Frąckiewicz (`kubafracek`).

### Validation
- `python docs/_check_profile.py beichlingen1698` → `valid, 5 unknown field(s)` (`EXIT=0`)
- `python docs/_check_reading.py beichlingen1698` → `EXIT=0`
- `python docs/_check_terms.py beichlingen1698` → `0 hit(s)` (`EXIT=0`)
- `_texts.reading_problems(...)` → `([], [])` (`EXIT=0`)
