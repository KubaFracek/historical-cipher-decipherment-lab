# Antoni Piasecki to Teodor Wessel (paleographic audit & grille check)
<!-- year: 1771 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Poland & Eastern Europe (1771–1921) (*Polska i Europa Wschodnia (1771–1921)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#4938` · [dbourdeau/cyphersolver#2988](https://github.com/dbourdeau/cyphersolver/pull/2988) (`merged`)

## Summary & Notes

**Upstream title:** piasecki1771: paleographic audit of #4938/#4980 and C4_CCW grille verification (#2712)

Independent high-resolution Polish paleographic audit and `C4_CCW` turning-grille verification for `targets/piasecki1771/` (catalogues `#4938` and `#4980`, closing/updating claim #2712).

### Summary of Findings

1. **Grille verification (`targets/piasecki1771/verify_grille.py`, `lang.lm` `pl-modern` order-4 unspaced):**
   - Geometry confirmed: `counts=[100, 100, 100, 100]`, `hadj=0`, `vadj=0`, `c4_cells=400/400`, `strict_C4_CCW=True` (`3 -> 0 -> 2 -> 1`).
   - Matched controls (`N=500`, seed `20261221`):
     - `random_C4_CCW`: unedited `v16` `z=+14.18` (`0/500`), `blind4` `z=+16.93` (`0/500`).
     - `within_row_perm`: unedited `v16` `z=+14.70` (`0/500`), `blind4` `z=+18.02` (`0/500`).
   - Single-orbit perturbations (`100 × 3 = 300`): **`0/300`** improve both `v16` and `blind4`.
   - Non-`C4` single-cell defects (`400 × 3 = 1,200`): `26/1,200` show small dual-positive deltas (`+0.00022` to `+0.00568`) under `pl-modern o4 ns`; inspection shows these are modern-Polish orthographic/abbreviation artifacts (e.g., `R06c12` `4938_p1:Jzbie`, `R16c09` `mo`/`zał`/`też`/`brać`, `R14c02` `JW`), not stencil defects.

2. **High-resolution scan audit of all `16` `[?]` spans on `#4938` + `4980_p3 R04` + `#4980` short `[?]` spans:**
   - Every cell departure from the prior `transcription_v26d.txt` (`19` cells total: `9` on `#4938`, `10` on `#4980`) is visually verified on 3x–5x Lanczos crops of the full-resolution AP Łódź scans (`4938_10.jpg`, `4938_11.jpg`, `4980_2.jpg`, `4980_3.jpg`, `4980_4.jpg`, `4980_5.jpg`) and logged verbatim in `targets/piasecki1771/cell_changes_v26d_to_v27.tsv` and `WORKLOG.md`.
   - **`#4938` (`[?]` spans `16 → 9`, all `[...]` `29 → 22`):**
     - Full clears (7): `naszych` (`R18c19 nych→szych`), `teraz` (`R05c01 tem→teraz`), `krajowi` (`R16c13 tra→jo`), `jakowys`, `konkludowane,` (`R08c02 ną→klu`), `na nogę` (`R04c02 że→na`, `R04c08 noż→nogę`, flattened `g` top bowl noted in doubts), `à temu`.
     - Partial clear (1): split `Bardzo by` out of `Q08` (`R14c13 Kur→Bar`, `R14c15 ste→dzo`, matching `4980_p1 R20c14 Bar` and `4938_p1 R20c06 dzo`).
     - Post-fit error reverted (1): `4938_p1_R14_c12` `tys. → zJW` (matches `4980_p1_R03_c14` `z JW.`, restoring `gdyż tylko 4. z JW wielunskim rachuią,`).
     - Remaining `9` `[?]` spans (`resp.onnie`, `Gato`, `nienieszą`, `wieić`, `btdprępiędzeybybomogłwłynie,`, `ieszonnienieKamienieterotys.`, `Konbylis`, `nieali`, and syntactically redundant `4938_p2 [?w]`) are kept honestly marked `[?]`.
   - **`#4980` (`[?]` spans `86 → 76`, all `[...]` `110 → 100`):**
     - Confirmed `4980_p3 R04` ink (`senatorskiey`, `konfidencya,`, `sessyi`).
     - Resolved `10` `[?]` spans: `z JW:` (`p1 R03c14`), `JW:` (`p1 R06c06`), `Chełmski` (`p2 R05c16`), `iachać` (`p2 R10c05`), `do obozu` (`p2 R19c13`, `R19c19`), `JW` (`p2 R20c01`), `takich` (`p4 R03c12`), `innych` (`p4 R10c08`, compressed final minim noted), `Xcia` (`p4 R17c16`).

3. **Before / After Replay Metrics (`docs/_replay.py` self-decode alignment; status remains `not read` / `decoded, not read`):**
   - `#4938`: `286/310 (92.26%)` → **`298/315 (94.60%)`** (`marked=8, unread=9, silent=0, dropped=0`; units `526/565 = 93.10%`).
   - `#4980`: `561/661 (84.87%)` → **`572/662 (86.40%)`** (`marked=14, unread=76, silent=0, dropped=0`; units `1134/1363 = 83.20%`).
   - Full 6-document `replay.json`: `1548/1868 (82.9%)` → **`1571/1874 (83.8%)`** words (`2952/4062` → **`2987/4062`** units, `0.0%` unmarked, `0` dropped).

### Scope & Integrity
- Only files inside `targets/piasecki1771/` are modified/added; `verification/`, `transcription_v16.txt`, `lang/`, and generated `docs/*.html` are untouched.
- Existing credits preserved; `kubafracek` added; no `reading_review` self-grade.
- `NOTES.md`, `WORKLOG.md`, `translation.md`, `profile.json`, `replay.json`, `replay.tsv`, and `SHA256SUMS.txt` updated cleanly.

### Validation (`PYTHONUTF8=1`)
- `python docs/_check_profile.py piasecki1771` → `result: valid, 4 unknown field(s)`
- `python -B docs/_replay.py piasecki1771 --check` → `result: reproduces (every difference marked)` (`0.0%` unmarked, `0` dropped)
- `python -B targets/piasecki1771/verify_4980.py` → `OK: verified 61 files in SHA256SUMS.txt, 12 replay segments, 0 bytecode/image artifacts.`
- `_texts.reading_problems('piasecki1771', prof)` → `([], [])` (zero hard/soft problems)
- `python docs/_check_reading.py piasecki1771` → `target: clean share 0.461, worst aplodz-4980 0.014, shapes {'reading': 2, 'unspaced': 4}, translated 6/6, plus 6 decoded, not read` (`pl-1790.txt` lexicon artifact documented in `NOTES.md`; holes dropped `#4938` `0.413 → 0.387`, `#4980` `0.548 → 0.540`).
- `python docs/_reading_verdict.py piasecki1771` → `no validation.tsv` (expected for turning grille).

Refs #2712.
