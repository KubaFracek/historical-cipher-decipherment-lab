# H. W. Rumpf to Abel Tassin d'Alonne (235 groups, archival find & controls)
<!-- year: 1716 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Transcription & controlled negative study (*Transkrypcja i kontrolowana analiza negatywna*)
- **Upstream PR(s):** CypherSolver catalogue `#11836` · [dbourdeau/cyphersolver#3533](https://github.com/dbourdeau/cyphersolver/pull/3533) (`open`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/nordic-dutch-british/rumpf1716/`](../../../cyphersolver_targets/nordic-dutch-british/rumpf1716/)

## Summary & Notes

**Upstream title:** rumpf1716 (cat. 11836): scan-verified transcription (235 groups), missing June 1712 key discovery, and matched-control cryptanalysis (not solved)

### Summary

- **Target:** `targets/rumpf1716/` (catalogue `#11836`)
- **Documents:** H. W. Rumpf (Stockholm) to Abel Tassin d'Alonne (The Hague), 14 November 1716 (*Briefwisseling Anthonie Heinsius* vol. 18 no. 142, pp. 94–95; 208 groups, 64 distinct, range `1–77`) and 16 March 1712 (vol. 13 no. 219, pp. 155–156; 27 groups, 17 distinct, range `11–60`).
- **Outcome:** **`not read` / `not solved`** (honest negative result with full scan-verified transcription, archival findings, structural diagnostics, and matched-control cryptanalysis).

### Key Findings

1. **Scan-verified transcription (`targets/rumpf1716/transcription.txt`):** All 208 groups of 1716 and 27 groups of 1712 verified directly against zoomed crops of the Huygens ING page scans (`vol18_p104.jpg`, `vol13_p164.jpg`; zero OCR errors; footnote marker `70^3` stripped to `70`).
2. **Archival discovery (`Briefwisseling Anthonie Heinsius` vols. 12, 13, 18):**
   - Vol. 13 no. 690 (16 June 1712, H.A. 1725): Rumpf enclosed a **new French cipher sheet** between the March 1712 and November 1716 letters (*"Je lui ai fait dresser un nouveau chiffre pour plus de commodité quand nous nous écrirons en françois. Je le joins ici..."*), with editorial note *"Geen bijlagen aangetroffen"* (enclosure missing).
   - Vol. 13 no. 333 (9 April 1712): d'Alonne's reading note *"Prusse (ou Angleterre s'il n'y a pas faute dans le chiffre)"* indicates close nomenclator/homophonic code groups.
   - Vol. 18 no. 233 (26 January 1717): near-parallel clear-text letter discussing the seized mail and Baron Müllern.
3. **Structural diagnostics (`targets/rumpf1716/control_test.py`):**
   - 1716 (`208` groups, `64` distinct, `IC = 0.01863`, `0` lag-1 repeats): strong within-segment bigram repeats (**30** vs `7.06 ± 2.72` shuffled, **`z = +8.44`**; masked `d=1` repeats remain `18` vs `6.44 ± 2.61`, `z = +4.43`).
   - 1712 (`27` groups): all 27 tokens lie in `11..60` (`p = 0.000033` under 1716's band distribution), consistent with a different cipher before June 1712 (no. 690) or a restricted proper-name band.
4. **Matched-control cryptanalysis & power benchmark:**
   - Using a verified pure-French early-modern order-4 LM (`3.38M` chars), monotonic alphabetical-block `1..77` (like `rumpf1675`) gives `z = -0.71` (ruled out); unconstrained homophonic SA `z = +1.80` and regularized homophonic SA `z = +2.11` remain inside matched shuffled controls.
   - Synthetic power benchmark on pure French prose (same 6 segment lengths, 208 tokens) confirms blind homophonic SA over 64–77 types cannot reliably recover the key (`0.5%–18.3%` accuracy).

### Validation

- `python docs/_check_profile.py rumpf1716`: valid (`4` explicit `"unknown"` fields for unresolved system properties; `reading_review` omitted).
- `python docs/_check_reading.py rumpf1716`: exit 0.
- `python docs/_check_terms.py rumpf1716`: `0 hit(s)`.
- `_texts.reading_problems(pathlib.Path('targets/rumpf1716'), p)`: `([], [])`.

### Disclosure

Prepared by `@KubaFracek` with Gemini assistance (scan verification, archival survey, structural and matched-control cryptanalysis, and write-up).
