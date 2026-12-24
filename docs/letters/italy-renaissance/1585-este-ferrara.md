# House of Este cipher letters (further reading, clear copy & glosses)
<!-- year: 1585 -->
<!-- read: 84.6% -->

![84.6%](../../../assets/progress/p0846.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#2991](https://github.com/dbourdeau/cyphersolver/pull/2991) (`merged`)

## Summary & Notes

**Upstream title:** este1585: further reading (p. 523 73.0% -> 84.6%, p. 515 clear copy, f. 272 glosses)

Further reading for **`targets/este1585/`** (Cardinal Luigi d'Este's French cipher, 1584–85; BnF Cinq Cents de Colbert 338 pp. 513, 517–518, 523 and BnF fr. 16041 ff. 271–272 v).

**All seven passages remain `read in part` (<95% strict).** Every change was visually verified on public BnF Gallica IIIF scans (`btv1b10033937d`, `btv1b9060909s`; source: gallica.bnf.fr / BnF, reuse allowed with credit; **no images committed**). Frozen transcriptions/decryptions and `dudout/` / `kc05-frozen/` archives were untouched, and existing `reading_review` entries were preserved untouched for maintainers to grade.

### Strict read shares (certain words only, README bar)

| Passage | Before (PR #767) | After (this PR) | Change | C / P / R / U = total | Certain + probable |
|---|---|---|---|---|---|
| Colbert 338 p. 523 (`reading.md`) | 146/200 = **73.0%** | 165/195 = **84.6%** | **+11.6 pp** | 165 / 16 / 2 / 12 = 195 | 181/195 = 92.8% |
| Colbert 338 p. 517 (`reading-p517.md`) | 203/231 = **87.9%** | 207/229 = **90.4%** | **+2.5 pp** | 207 / 20 / 2 / 0 = 229 | 227/229 = 99.1% |
| Colbert 338 p. 518 (`reading-p518.md`) | 87/108 = **80.6%** | 96/108 = **88.9%** | **+8.3 pp** | 96 / 7 / 5 / 0 = 108 | 103/108 = 95.4% |
| Colbert 338 p. 513 (`reading-p513.md`) | 39/47 = **83.0%** | 41/47 = **87.2%** | **+4.2 pp** | 41 / 2 / 0 / 4 = 47 | 43/47 = 91.5% |
| fr. 16041 f. 271 v (`reading-f16041-271.md`) | 136/160 = **85.0%** | 137/160 = **85.6%** | **+0.6 pp** | 137 / 15 / 3 / 5 = 160 | 152/160 = 95.0% |
| fr. 16041 f. 272 r (`reading-f16041-272r.md`) | 125/179 = **69.8%** | 128/179 = **71.5%** | **+1.7 pp** | 128 / 30 / 0 / 21 = 179 | 158/179 = 88.3% |
| fr. 16041 f. 272 v (`reading-f16041-272v.md`) | 79/120 = **65.8%** | 82/120 = **68.3%** | **+2.5 pp** | 82 / 11 / 1 / 26 = 120 | 93/120 = 77.5% |

- On **pp. 517–518**, **337/337 (100%)** of words are now confirmed word by word against the contemporary clear French copy on **Colbert 338 p. 515** (`p515-clear-copy.md`). `p. 517`'s denominator drops `231 → 229` because `‹ue› ‹iles› ‹?e›` are the single word `[vueillez]`.
- On **p. 523**, `200 → 195` after removing 5 non-word null tokens (`oob` ×4, L4 `M`).

### Summary of verified findings & gaps closed

1. **Cross-page key & visual audit**:
   - `oob` = **null** in **23/23** places (confirming Tomokiyo, refuting K-C01's `e`).
   - `ven` = **`o`** in **3/3** genuine places (`p. 517 L1`, `p. 518 L5`, `f. 271 L23`); zoomed scan shows `p. 523 L15` is **`venT = [faire]`** and `p. 517 L28` is a distinct double-barred sign **`‡`**.
   - `y` = **`[Espagne]`** in **8/8** places (attested by p. 513 margin and p. 515 clear copy); `p. 523 L4 t32` corrected `Z7 → y` and `L4 t4` corrected `m → M` (null) on zoomed `btv1b10033937d/f275`. Historical identity beyond the literal cipher reading is left open.
   - `A` = **`[fait]`** (confirmed directly by the contemporary `f. 272 v L07` gloss `destre fait vicaire`); `p. 523 L11` boxed `A` kept as restored `[Florence]` (not entered in `key.tsv`).
   - `g8` (**37 places** audited): two distinct glyphs share one label (`m` ×2 on `f. 271`, `e` ×35 on `f. 272 r/v`).
2. **Colbert 338 p. 515 clear copy (`p515-clear-copy.md`)**: full diplomatic transcription (incl. French postscript) + word-by-word comparison tables for `p. 517` (0 unresolved left) and `p. 518` (0 unresolved left).
3. **Negative result — clear-copy search for p. 523**: checked Colbert 338 views `f260–f269`, `f274` (p. 521, unrelated Jan 1585 letter mentioning Brulart & absolution), and `f276–f280`. No clear copy of p. 523 found.
4. **fr. 16041 f. 272 r & v interlinear glosses** (informative only — K-C04/K-C05 verdicts untouched): transcribed from zoomed Gallica IIIF crops (`btv1b9060909s/f552`, `f553`), showing they are a contemporary 16th-century decipherment in the same hand as `f. 271 v` (`doute`, `tel`, `nostre parti[...]`, `si a napgles reci[?] ee`, `gli n di`; `destre fait vicaire`, `resp[o]nd[i]`, `d'entretan[i] en cor[es]`, `est ... respe[ct]`, `troit`/`jamai`, `reus`), plus the clear French foot after `M eps oob Z` on `f. 272 v` (not pooled).
5. **Key/decryption separation**: `p. 523` reading copy `transcription.txt`, `key.tsv` (`value_reading` only; `value_measured` untouched), and regenerated `decryption.txt` kept cleanly separated from `reading.md` and `translation.md`.
6. **Remaining open gaps** (kept honest): 12 unresolved words on `p. 523` (incl. L1 cipher name), 4 opening/cut groups on `p. 513`, 4 `g8` blind-sheet words on `f. 272 r`, `ff. 271 r`/`273 r` (outside the 7 measured passages), and external frozen pre-registration files for `K-C02`/`K-C03`/`K-C03.1` (held only by Brice Dudout).

### Validation (`PYTHONUTF8=1`)

- `python docs/_check_profile.py este1585`: **`result: valid, 0 unknown field(s)`** (exit 0)
- `python docs/_check_reading.py este1585`: exit 0 (`shapes {'reading': 7}, translated 7/7`, `clean share 0.531`)
- `python docs/_reading_verdict.py este1585`: `targets/este1585: no validation.tsv (the pairs file; see docs/_validate.py)` (exit 2 — expected; target uses `validation.txt`)
- `reading_problems(folder, prof, score=True)`: **0 hard problems** (only the expected soft sentence-cleanliness notes for shape readings)

### Disclosure & Credits

- Contributed by **`KubaFracek`** (`kubafracek` in `contributors.json`), preserving all existing credits (`tomokiyo`, `dudout`, `bourdeau`).
- AI tools used honestly: **Gemini Helium High** orchestrated by **Gemini Neon** (Google) assisted with Gallica crop inspection, transcription, Python auditing, and drafting.
- Generated files (`docs/*.html`, `catalogue.json`, `RESULTS.md`, `contributors.json`, `research/leads.json`) are untouched.
- BnF Gallica scans (`btv1b10033937d`, `btv1b9060909s`) are public domain / reuse allowed with credit (`source gallica.bnf.fr / BnF`) and are linked, not committed.
