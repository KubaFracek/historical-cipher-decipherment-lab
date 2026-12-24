# XVI Army 1921 radio dispatches 6196-6204 (independent blind verification)
<!-- year: 1921 -->
<!-- read: 66.8% -->

![66.8%](../../../assets/progress/p0668.svg)

- **Group / Grupa:** Poland & Eastern Europe (1771–1921) (*Polska i Europa Wschodnia (1771–1921)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3117](https://github.com/dbourdeau/cyphersolver/pull/3117) (`merged`)

## Summary & Notes

**Upstream title:** xviarmy1921: independent blind verification of dispatches 6196, 6197, 6204, 6198

Independent blind re-transcription, raw-ink visual adjudication, and replay check of four complete Sixteenth Army liaison dispatches (`6196`, `6197`, `6204`, `6198`; 222 groups total) in `targets/xviarmy1921`.

### Source & Disclosure
- **Archive:** Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (CAW-WBH), Warsaw, NDWP Division II, `I.301.8.657`, Part 3 (`I_301_8_657_3.pdf` via Wayback Machine: pp. 131, 130, 105, 103–104). No PDF or scan PNGs are committed.
- **AI disclosure:** AI-assisted verification with `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check.
- **Blind-order caveat:** `targets/xviarmy1921` was kept out of sparse checkout until `targets/xviarmy1921/verification_kubafracek/blind_transcription.txt` was saved (strict LF, protected by `.gitattributes` `-text`) and hashed (`aa9050f53b2db1eab43919bd8974c896046e64799e76d58f363b923e7fb25a1b`). The blind order rests on our own record, since the LF SHA-256 digest is first published together with the result in this PR.
- Existing `texts/*`, `key.json`, `cipher.py`, `replay.*`, `SHA256SUMS.txt`, and scores are unchanged.
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Results (`compare_blind_kubafracek.py`)
| Doc | Primary witness | Groups | Exact groups (strip `?`) | Exact groups (strict) | Digit match (strip `?`) | `?` |
|---|---|---:|---:|---:|---:|---:|
| `6196` | `@train` | 49 | 47/49 (95.92%) | 47/49 (95.92%) | 290/292 (99.32%) | 1 |
| `6197` | `@reserve` | 32 | 30/32 (93.75%) | 21/32 (65.62%) | 191/193 (98.96%) | 11 |
| `6204` | `@train` | 53 | 51/53 (96.23%) | 49/53 (92.45%) | 313/315 (99.37%) | 2 |
| `6198` | `@reserve` | 88 | 88/88 (100.00%) | 87/88 (98.86%) | 527/527 (100.00%) | 1 |
| **Combined** | — | **222** | **216/222 (97.30%)** | **204/222 (91.89%)** | **1321/1327 (99.55%)** | **15** |

- `6198` (`@reserve`): **88/88 groups (100.00%)** and **220/220 decoded pairs identical**.

### Genuine Discrepancies Flagged for Maintainers (not modified here)
1. **`6204` #22 (PDF 3.105 L4) — payload error:** Raw ink shows **`495967`**, not `496967` (a pencil circle around `49` touches the top-left of `5`). Changing `496967` → `495967` changes slot 54 from `69='в'` to `59='к'`, turning `!своба=)` in `texts/6204/division.txt` into exact **`скоба`** ("parenthesis"), matching `!скоба=(` before `горького`. (`6204` is `decoded, not read`, so the `235/352` headline is unchanged.)
2. **`6204` #20 (PDF 3.105 L3) — null digit:** Raw ink shows **`545987`**, not `345987` (discarded first digit; no decode change).
3. **`6196` #30 (PDF 3.131 L5) — skipped repeat run:** Raw ink shows **`083341`**, not `085341` (inside fields 22–31, skipped by `edition()`; no edition/score change).

Full adjudication table and doubts are in `targets/xviarmy1921/verification_kubafracek/report.md`.

### Local Validation
All passed with exit 0:
- `python docs/_check_profile.py xviarmy1921` (`valid, 1 unknown field(s)`)
- `python docs/_check_reading.py xviarmy1921` (`translated 15/15, plus 5 decoded, not read`)
- `python docs/_check_terms.py xviarmy1921` (`0 hit(s)`)
- `_texts.reading_problems(...)` (`([], [])`)
- `python -B docs/_replay.py xviarmy1921 --check` (`reproduces (every difference marked)`)
- `python targets/xviarmy1921/verification_kubafracek/compare_blind_kubafracek.py` (`SHA-256 verification: OK`)
