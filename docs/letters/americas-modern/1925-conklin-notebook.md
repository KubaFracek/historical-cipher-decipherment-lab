# Conklin 1925 cipher (HD transcription, structural analysis & controls)
<!-- year: 1925 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Americas & Modern Ciphers (1871–1944) (*Ameryki i szyfry nowożytne/XX w. (1871–1944)*)
- **Type / Typ:** Transcription & controlled negative study (*Transkrypcja i kontrolowana analiza negatywna*)
- **Upstream PR(s):** CypherSolver catalogue `#850` · [dbourdeau/cyphersolver#3195](https://github.com/dbourdeau/cyphersolver/pull/3195) (`merged`)

## Summary & Notes

**Upstream title:** conklin1925: structural analysis, HD transcription, and controls (cat. 850)

Investigates catalogue entry **#850** (*W. H. Conklin's 'C.C. characters' cryptogram of the Declaration of Independence, 1925*, NYPL MssCol 176) in new target folder `targets/conklin1925` (`outcome.class`: `not read`, `outcome.method`: `not solved`).

### Summary of findings
- **Verbatim high-resolution footer & bibliographic identification:** Reading Schmeh's 2731×277 px footer photograph reveals the fine print omitted from earlier summaries: the 1,339-word Declaration and its 56 signers are explicitly **"keyed with a study in high finance, a story of love and devotion, a history of successful effort ([3/8]000 words in all) in 1636 C.C. characters"** (`William H. Conklin, M.D.`, `COPYRIGHT 1925`). Joseph S. Galland (1945) identifies the author as **Dr. William Homer Conklin, M.D.** of **Ansonia, Connecticut** (M.D. 1882; practiced 1883–1935) and catalogs both this broadsheet and his companion booklet *The code-word, the true cipher and the cryptogram* (Ansonia, Conn., [1925], LoC George Fabyan Collection; Xerox copy and letter in the NCM Lou Kruh Collection).
- **Scope check:** Confirmed to be a genuine 1925 invented geometric cipher script ("A True Cipher"), not shorthand.
- **Grid geometry correction:** Exact row-by-row stem counts show **3 title lines (5 + 5 + 12 = 22)**, **39 full rows × 41 columns = 1,599** (correcting the transposed "39 columns × 41 rows" catalogue estimate), and **13** on partial Row 40 = **1,634** characters in the title and grid (plus a separate 2-mark bottom-margin endorsement). FFT correlation places Schmeh's close-up `bar.jpg` (`r = 0.858`) at Rows 11–18, Columns 12–28 (inside the `"He has ..."` / `"For ..."` grievances).
- **Glyph architecture & controlled repeat tests:**
  - Connected-component stem-normalized analysis of all 128 interior glyphs in `bar.jpg` shows a 5.4× mid-stem gap on the left side (`0.068` vs. `0.339` top / `0.367` bottom) separating Upper-Left and Lower-Left zones, while right-side strokes span upper, middle, and lower zones (`0.426`, `0.243`, `0.334`).
  - `transcription.txt` encodes all **56 unclipped high-resolution glyphs** (22 title, 10 Row-39 footer, 24 `bar.jpg` rows 1–2) in explicit 4-quadrant feature notation (`UL.UR.LL.LR`): **56/56** distinct (`IC = 0.00000`, marginal quadrant entropy sum `12.41` bits/glyph; 10,000-trial independent-quadrant permutation control `P(0 repeats) = 0.4875`).
  - Controlled tests against the official Stone-engraving Declaration of Independence (1,338/1,339 title+body words; 1,458 with 56 signers) rule out unkeyed word-for-word substitution: 0/1,403 contiguous 56-word windows and 0/1,331 contiguous 128-word windows have zero repeats (128-word windows have 33–202 repeat pairs, median 105), whereas `bar.jpg` (128 HD glyphs) has 0 exact duplicates (max stem-masked cosine `0.780`, 0 pairs ≥ `0.80`) and the full 1,599-glyph body has max cluster degree 1 at cosine ≥ `0.85` (vs. `of` ×79, `the` ×76).

### Files added
- `targets/conklin1925/NOTES.md` (with `## Transcription doubts`, `## Remaining gaps`, and `## Escalation` to LoC Fabyan, NCM Kruh, and NYPL MssCol 176)
- `targets/conklin1925/WORKLOG.md`
- `targets/conklin1925/profile.json`
- `targets/conklin1925/transcription.txt`
- `targets/conklin1925/analyze_conklin.py` (standalone stdlib script reproducing all transcription, quadrant-entropy, permutation-control, and Declaration baseline metrics; optional `--images` flag for local scan verification)

### Validation & disclosure
- AI-assisted work by Jakub Frąckiewicz (`kubafracek`) with `Gemini Neon High`; no independent human palaeographer check.
- `python docs/_check_profile.py conklin1925` -> `valid, 4 unknown field(s)` (exit 0)
- `python docs/_check_reading.py conklin1925` -> exit 0
- `python docs/_check_terms.py conklin1925` -> `0 hit(s)` (exit 0)
- `_texts.reading_problems(...)` -> `([], [])` (exit 0)
- `python targets/conklin1925/analyze_conklin.py` -> exit 0
