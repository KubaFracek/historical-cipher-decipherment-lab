# Roberto Acciaiuoli diplomatic cipher (G120 key shapes & reading)
<!-- year: 1513 -->
<!-- read: 95.5% -->

![95.5%](../../../assets/progress/p0955.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#11296` · [dbourdeau/cyphersolver#2994](https://github.com/dbourdeau/cyphersolver/pull/2994) (`merged`)

## Summary & Notes

**Upstream title:** acciaiuoli1513sep (#11296): 61 visual corrections, G120 key-hand shapes, reading, and reproducible control

### Summary

Upgrades existing target **`targets/acciaiuoli1513sep/`** (Catalogue **`#11296`**, BNCF Ginori Conti 29.79, cc. 1r–2v, Roberto Acciaiuoli to Niccolò Capponi, Amiens, 10 September 1513) in place per **"one key, one entry"** — `#11296` was already added in PR #2791 using `../acciaiuoli1513/key.tsv` (Gabbrielli no. 120, DECODE R5807) unchanged. Checked open PRs on `#11296`, `acciaiuoli1513sep`, and `29.79`: none open.

**Historical content:** Acciaiuoli reports on the winding down of the Pisa–Lyon schism and negotiations between King Louis XII and Pope Leo X (after the death of Julius II), noting the cardinals' fear of submitting their cases to four hostile judges, defending the honor of the French crown, and discussing the French position on the castle of Milan.

### What changed (only under `targets/acciaiuoli1513sep/`)

- **`corrections.tsv`** (new): **61 visually verified token corrections** on `transcription.txt` from 2x–4x enhanced crops of the BNCF scans (825 px public ceiling confirmed across `reduce`/`height` viewer parameters), plus dropping the non-cipher comment row `2vL20` → **70 cipher lines**, 2,594 symbol tokens (excl. `‹…›` markers), 142 distinct tokens:
  - `ϕ` → `Ø` (24×): *contro, altre, nostra/nostri/nostro, altri, rimet[tere], altrui, mostrere, vostro, altro, mostra, mostrassi*
  - `5^4` → `S^4` (15×) and `5^5` → `S^5` (1×): *questi, quello, quella, questo, questa, quattro*
  - `g#` → `t#` (10×): *tutti, tutto, quattro, sotto*
  - `[Cu]` → `Q^u` (3×): *più*
  - `D^3` → `D^n` (2×), `D^2` → `D^e` (1×), `D^n` → `D^e` (1×)
  - `t` → `Γ` (2×, *chiesa*), `6#` → `g#` (1×, *di già*), `[p barré]` → `p#` (1×, *sappiamo*)
- **`key-hand.tsv`**: added **5 G120 / `key.tsv`-documented shapes** (`bare g = a`, `bare Ø = t`, `bare t# = tt`, `bare p# = pp`, word `Q^u = più`). Open signs `T^5`, `M^1`, `D^3`, `[~°]`, `[&]`, `0^2`, `0^5`, `σ^2`, `σ^5`, and `h^3`/`h^4`/`n^2`/`n^3`/`Γ^5`/`ϖ^4` remain honestly unmapped.
- **`literal.txt`**: regenerated deterministically via `decode.py` (byte-identical replay verified).
- **`score_control.py`** (new): reproducible 200-key matched shuffled control against `lang/lexicons/it.json.gz` (18,464 words len ≥ 4, count ≥ 20; DP max non-overlapping character coverage; seed `20261221`):
  - PR #2791 baseline (70 lines, 4,255 letters): `S = 0.5420` (2,306/4,255)
  - **Updated (70 lines, 4,320 letters): `S = 0.5741` (2,480/4,320)** — **`+3.21 pp`**
  - Shuffled controls (200 keys): median `0.3217`, p95 `0.4014`, max `0.4315`, margin **`+0.1425`** (**beats 200/200**)
  - Subset `2vL01–L05` (307 letters): `S = 0.5407` (166/307)
- **`reading.md`** & **`translation_en.md`** (new): first full partial Italian reading and English translation of all 70 cipher lines (clear framing italicized, MiC/BNCF credit line included):
  - Exact cipher-word breakdown: **749 plain (75.7%) + 8 code (0.8%) = 757 (76.5%)** unedited key output, **+ 138 `[?proposed]` (13.9%) = 895 (90.4%)**, **95 `[...]` gaps (9.6%)**, **990 total cipher words**.
  - Folded substring audit against `literal.txt`: **499/543 (91.9%)** exact + **10 (1.8%)** `ff`/`ss` key equivalence = **93.7%**.
- **`NOTES.md`**, **`WORKLOG.md`** (new), **`profile.json`**: prior PR #2791 notes and all prior credits (`dudout`, `aymeloglu`, `gabbrielli`, `bourdeau`) preserved; `kubafracek` added; no generated files touched; no BNCF images committed.

### Conservative status & `reading_review`

`reading_review` is **omitted** for maintainers to grade. Because `docs/_check_reading.py` reports `clean_share: 0.25` (32/128 sentences) on `reading.md` due to conservative bracketing of `[?word]` and `[...]` at 825 px, `profile.json` conservatively retains `outcome.class: "not read"` (`state: "decoded, not read"`). Maintainers may grade and promote it to `"read in part"` if they judge the coherent prose and 76.5% unedited key output (90.4% with proposals) sufficient.

### Validation (`PYTHONUTF8=1`)

- `python docs/_check_profile.py acciaiuoli1513sep` → **`result: valid, 2 unknown field(s)`**
- `python docs/_check_reading.py --file targets/acciaiuoli1513sep/reading.md` → `lang: it, coverage: 0.814, shape: reading, sentences: 128, clean: 32, clean_share: 0.25, words: 1759, hole_rate: 0.244`
- `python docs/_check_reading.py --file targets/acciaiuoli1513sep/translation_en.md` → `lang: en, coverage: 0.975, shape: reading, sentences: 110, clean: 58, clean_share: 0.527, words: 1303, hole_rate: 0.131`
- `python docs/_reading_verdict.py acciaiuoli1513sep` → `targets/acciaiuoli1513sep: no validation.tsv` (expected for `decoded, not read`)
- `reading_problems('acciaiuoli1513sep', prof)` → `hard: []`, `soft: []`
- `python targets/acciaiuoli1513sep/decode.py` → byte-identical `literal.txt` replay: **`True`**

### Image credit & AI disclosure

- Source viewer: [BNCF0003831109](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003831109). No images committed.
  *Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro.*
- Tools/models (21 Dec 2026 pass): `Gemini Helium High` orchestrated by `Gemini Neon` with `KubaFracek`, Python 3 / Pillow (temp crops outside repo), `decode.py`, `score_control.py`, `lang/lexicons/it.json.gz`. Prior PR #2791 work by Brice Dudout (`Claude Opus 5.5` and `Claude Fable 5.2`) and `key.tsv` by Andrew Aymeloglu (PR #841, Gabbrielli no. 120) preserved and credited.
