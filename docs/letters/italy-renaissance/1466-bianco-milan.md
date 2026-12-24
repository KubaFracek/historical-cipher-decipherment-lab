# Bianco cipher correspondence (v4 key refinements & Gallica check)
<!-- year: 1466 -->
<!-- read: 48.8% -->

![48.8%](../../../assets/progress/p0488.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#1321` · [dbourdeau/cyphersolver#2992](https://github.com/dbourdeau/cyphersolver/pull/2992) (`merged`)

## Summary & Notes

**Upstream title:** bianco1466 (cat. 1321): v4 key refinements, Gallica visual checks, and ff. 131-135 check

### Summary

Builds on Andrew Beling's (`ajbeling`) existing `targets/bianco1466/` work for **Catalogue #1321** (Giovanni Bianco → Galeazzo Maria Sforza, Lyon, 6 June 1466; BnF MS italien 1591, f. 348r-v; paired with Cremona, Biblioteca Statale, ms. Albertoni 97, f. 150v, DECODE R2853/R10067). Per the repository's "one key, one entry" rule, this PR extends `targets/bianco1466/` in place without creating a duplicate folder or modifying `ajbeling`'s DigiCert-stamped `verification/freeze/` artifacts.

**Status remains honestly `decoded, not read` (`class: "not read"`)** pending verification of the post-test `v3`/`v4` key corrections against a higher-resolution image of Cremona ms. Albertoni 97 f. 150v and checking printed sources (Ilardi *Dispatches* III, Mandrot IV, Cerioni 1970 II).

### What changed

1. **Negative check on BnF italien 1591 ff. 131-135 (Gallica `btv1b100373919` views 136-143):** visually confirmed all five sheets (including the 1465 key sheets on ff. 131-133) hold different keys (`f. 131/132` *Zifra cum quodam amico*, `f. 133` grid nomenclator, `f. 134` *Sagramoro*, `f. 135` *Nicolao de Secco*) and do not apply to f. 348r-v.
2. **Full-resolution visual checks of f. 348r-v** (Gallica IIIF `btv1b100373919`, views 358-359 at 3869x2724 and 3877x2716; BnF public-domain/non-commercial reuse terms; no large scans committed):
   - `V06_1`: token transcribed `e_` clearly carries both overbar and underbar (`e^_` = `et`).
   - `R05_1`: `x^,` in `adf<x^,>o` shows `x^` (`oc`) with dot/smudge, matching `ad foco et fiama`.
   - `R12_2`: `x~?` in `arogagnano` matches `x"` (`om`) in `R02_2`'s `romagnano`.
   - `V05_1`: `c 4` in `figlia` resembles straight `c t` (`ig`), matching `figlia` / `ligare` / `consilio`.
   - `R06_2` and `V05_1`: `o/` (`dux Venetorum` in `key_B.tsv`) is visually unmistakable on both leaves; noted historical caution for `f. 348v` (Doge Cristoforo Moro had no known unmarried daughter under six years old in June 1466).
   - `V05_2`: `. o', .` shows clear dot below and flanking dots; dot above is faint/uncertain.
3. **`verification/v4/` (`key_v4.tsv`, deterministic replay `decode_v4.py`, `decoded_v4.txt`) & `decryption_f348_v4.txt`:** 9 evidence-backed key updates building on `key_v3.tsv` (`n {dot-dash}=l`, `r 4=in`, `a' 4=as`, `t' 4=un`, `c' t=im`, `e_=et`, `c~=od`, `x' t=od`, `e t {div}=ll`).
4. **Updated docs:** `reading_f348_v4.txt`, `f348_en_v4.md`, `WORKLOG.md`, dated addendum to `NOTES.md` (preserving all prior text), and updated `profile.json` (no `reading_review`, no generated files touched).

### Measured results

| Version | Fixed frozen `lex_italian.txt` coverage | Unparsed key holes | Fuzzy tail matches | `_check_reading.py` clean_share (hole_rate) |
|---|---|---|---|---|
| `key_settled` (frozen, 12 Dec) | `0.2141` | `26` | `36` | `0.429` (`12/28`, holes `0.162`) |
| `key_v3` (ajbeling, 12 Dec) | `0.2772` | `23` | `21` | `0.607` (`17/28`, holes `0.116`) |
| `key_v4` (this PR, 21 Dec) | **`0.3198`** | **`13`** | **`0`** | **`0.724`** (`21/29`, holes `0.068`, `coverage=0.801`) |

`reading_f348_v4.txt`: 116 plain (frozen key, 47.0%) + 87 `~` (`v3`/`v4` corrections or visual re-read) + 44 `?` (holes/one-off emendations) = 247 cipher words (**203/247 = 82.2%** with `v3+v4` corrections).

### Validator outputs (`PYTHONUTF8=1`)

- `python docs/_check_profile.py bianco1466` -> `valid, 0 unknown field(s)`
- `reading_problems('bianco1466', prof)` -> `([], [])` (0 hard, 0 soft)
- `python docs/_check_reading.py bianco1466`:
  - `decryption_f348_frozen.txt`: `0.429` (`12/28`, holes `0.162`)
  - `decryption_f348_v3.txt`: `0.607` (`17/28`, holes `0.116`)
  - `decryption_f348_v4.txt`: `0.724` (`21/29`, holes `0.068`, `it unspaced`)
  - `reading_f348.txt`: `0.1` (`2/20`, holes `0.354`)
- `python docs/_reading_verdict.py bianco1466` -> `no validation.tsv` (unchanged; frozen test remains in `verification/freeze/`)

### Credit & AI disclosure

- Credit: Jakub Frąckiewicz (`kubafracek` / `@KubaFracek`), role `key corrected`, building on Andrew Beling (`ajbeling`), the Milanese ducal chancery, and DECODE.
- AI tools/models used: `Gemini Helium High` orchestrated by `Gemini Neon` with `KubaFracek` (no human palæographer re-check yet; `reading_review` omitted for maintainer grading).
