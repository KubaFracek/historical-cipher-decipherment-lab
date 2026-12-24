# Fersen correspondence in Riksarkivet (independent blind verification)
<!-- year: 1677 -->
<!-- read: 95.9% -->

![95.9%](../../../assets/progress/p0959.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3106](https://github.com/dbourdeau/cyphersolver/pull/3106) (`merged`)

## Summary & Notes

**Upstream title:** Verify fersen1677 blind from Riksarkivet scans (5787 full, 5786 00371L)

Independent blind verification of `targets/fersen1677` (Fabian von Fersen to Karl XI, Malmö, June 1677) from the raw Riksarkivet IIIF scans (`R0003389_00367`, `_00368`, `_00371`, Public Domain Mark / CC0):

- **AI disclosure:** AI-assisted verification with `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check.
- **Blind-order caveat:** Both blind transcriptions were frozen before opening any file in `targets/fersen1677/` (which was also absent from the worktree sparse checkout until Phase 2), but because their SHA-256 digests are first published here, the blind order rests on our own record.
- **Frozen SHA-256 digests (LF bytes):**
  - `blind_transcription_5787.txt`: `2639d3ec916b4ebfee9210404e0853044a905c9432d462937c29223b77ba04c7`
  - `blind_transcription_5786_00371L.txt`: `3e945afa4eb5154bffb87e926d5525c39d38962a6221842a81ea6e40fdb3e63e`

### Agreement (`compare_blind_kubafracek.py`, stdlib-only)
| Scope | Blind | Repo | Exact aligned | `SequenceMatcher` | Mismatches |
|---|---|---|---|---|---|
| `5787` (full: `367R L01`–`368L L14`) | 383 | 383 | **379 / 383 (98.96%)** | 0.98956 | 4 |
| `5786` (`371 L01`–`L09` only) | 183 | 183 | **182 / 183 (99.45%)** | 0.99454 | 1 |
| **Combined** | **566** | **566** | **561 / 566 (99.12%)** | — | **5** |

### Findings
- **Zero errors found** in `transcription_5787.txt` (100% checked) or `transcription_5786.txt` folio `00371L`. All 5 blind mismatches resolved unambiguously in favour of the existing transcription on raw 4×/8× ink crops (see `targets/fersen1677/verification_kubafracek/report.md`).
- **Previously flagged doubts independently confirmed on raw 8× ink:**
  - `367R L06` tok 13 genuinely reads **`35`** (writer's slip for *meine*, properly counted as a hole).
  - `368L L13` tok 5 (previously noted in `NOTES.md` as not re-checked here) genuinely reads **`75`** (*t* in *sturtze*).
  - `367R L08` tok 4 (`84`) is visibly blotted/overwritten but confirms `84`.
- Folios `00369R` and `00370` of `5786` were not transcribed in this pass.
- No existing transcriptions, key, readings, translations, replay files, or scores were altered; no scan images are committed.

### Metadata & validation
- Appended `## Independent verification (22 Dec 2026, Jakub Frąckiewicz)` at the end of `targets/fersen1677/NOTES.md`.
- Added `kubafracek` (`role: "verification"`), a `verification` step in `solution`, `"independent verification"` in `outcome.verification`, and `Gemini Helium High` note in `conditions.models` to `targets/fersen1677/profile.json`.
- Credit: Jakub Frąckiewicz (`kubafracek`).
- All checks pass: `_check_profile.py` (valid, 3 pre-existing unknown fields), `_check_reading.py` (clean share 0.757, 2/2 translated), `_check_terms.py` (0 hits), `_texts.reading_problems` (`([], [])`), `_replay.py --check` (`reproduces (every difference marked)`), and `compare_blind_kubafracek.py` (SHA-256 OK).
