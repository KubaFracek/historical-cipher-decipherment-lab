# Antonio da Trezzo to Francesco Sforza (Cremona key replay)
<!-- year: 1464 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#1320` · [dbourdeau/cyphersolver#2993](https://github.com/dbourdeau/cyphersolver/pull/2993) (`merged`)

## Summary & Notes

**Upstream title:** trezzo1464 (cat. 1320): first f. 392 Cremona+kv1 replay, 8 zoom corrections, Di Maio regesto

### Summary

Advances existing target `targets/trezzo1464/` (**Catalogue `#1320`**, Antonio da Trezzo's cipher slip of 8 Sept 1464, BnF italien 1590, f. 392) by running the **first deterministic replay of f. 392** with the Cremona 1460 key sheet (`cremona_key_f101v.md`) merged with `key_full_v1.json`, verifying 8 glyph corrections on the high-res Gallica IIIF scan, and documenting a newly found online **regesto** (summary, not a decipherment).

**`outcome.class` remains `"not read"`** (honest: 1 coherent sentence + 3 mostly clear clauses + 4 partial clauses; ~15 rare/unattested signs and lumped `kv1` shapes still block a full sentence reading). No generated files are edited, no Gallica images are committed, `reading_review` is omitted, and no existing contributor files (`c392.txt`, `key_full_v1.json`, `dudout/`, `cremona_key_f101v.md`) are overwritten.

### What changed

All new replay artifacts live in `targets/trezzo1464/kuba_f392_2112/`, with updates to `NOTES.md`, `WORKLOG.md`, and `profile.json`:

- **First deterministic Cremona + sibling replay (`decode.py`, `key_cremona_1464.tsv`, `decryption.txt`)**: pure Python stdlib, sign-by-sign, zero language model and zero regesto input (`missing=0`).
  - Table coverage: `377 / 398` tokens (`94.7%`), explicitly flagged as **not** % prose read because lumped `kv1` labels (`p`, `q`, `o~`, `o-`, `pz`, `δ~`) remain.
  - Resolves two of the three Cremona/1464 disagreements directly on f. 392:
    - `ar = en` (not `ug`), confirmed in `-atamente` / `onestamente` (`392.01-03`).
    - `δ = id` (not `ib`), confirmed in `desiderio` (`392.06`).
  - Updates `L^a` from 1460 `la Ex.tia sua` to `la Maesta sua` (15x in `c283` vs 14 `maestasua` in `t281_full.txt`); `L^u = la S.V.` (12 vs 12); `Lu = perche` (13 vs 15).
  - Tentative assignments clearly marked: `4f = uc` (`392.01 d[uc]a`), `p- = r` (`392.11 vost[r]i`).
- **8 image-verified corrections (`c392_v2.txt`)**, checked at 2x-3x zoom on `openapi.bnf.fr` IIIF view 393 (`btv1b10037390v`):
  - `392.04 #1`: `h` -> `y`
  - `392.05 #10`: `Lt` -> `t`
  - `392.05 #18`: `Lt?` -> `E` (matches `392.07 #4`)
  - `392.06 #8`: `to?` -> `đ`
  - `392.07 #5`: `to` -> `đ`
  - Independently confirms all 3 findings from Brice Dudout's blind sign plate 2511 (PR #994): `392.07 #10 δ^u`, `392.09 #14 δ^u`, `392.10 #14 L^?` (L with caret).
  - Also notes scribal strikeouts at `392.05 #6 fo` and `392.05 #11 ff?`.
- **Honest partial reading & English translation (`reading_partial.md`, `translation_partial_en.md`)**:
  - 1 coherent sentence (`392.11`: `che io a la S.V. sono esposte cioe poco vostri amici`)
  - 3 mostly clear clauses (`392.06`, `392.07`, `392.13`)
  - 4 partial clauses (`392.04`, `392.05`, `392.08`, `392.10`)
- **Prior-art discovery (missed in 11 Nov vetting and earlier passes)**:
  - **Emilia Di Maio's regesto** of `BNF, Italien, 1590, 392`, *Dispacci Sforzeschi da Napoli, Regesti: Inventario 1590* (`https://www.cdlstoria.unina.it/storia/dipartimentostoriaold/sforza/inventario1590.html`, marked *"Da pubblicare in Dispacci Sforzeschi, VI"*). Found **after** the independent decode; zero words supplied from it. Recorded honestly in `profile.json` (`conditions.prior_solution.exists = "partial"`, `found = "after reading"`, `used = false`).
  - **f. 393r covering letter** (Gallica view 394): place-date reads `Ex felicibus castris regijs apud castrum amonis die viij Septembris 1464` (Vasto Aimone / Vasto, Abruzzo).

### Remaining blockers

- ~15 rare/unattested signs (`Lo`, `Lo~`, `fo`, `-δ^o`, `-δ^u`, `q-^a`, `ct`, `r^a`, `f`, `4'`, `pπ`, `go`, `4p`, `o~^u`, `L^?`) and lumped shapes (`p`, `q`, `o~`, `o-`, `pz`, `δ~`).
- High-res image of Cremona, Biblioteca Statale, ms. Albertoni 97, f. 101v (DECODE R9981) / R5329-R5344 still login-gated; Cerioni (1970) still print-only; *Dispacci Sforzeschi da Napoli*, vol. VI still unpublished.

### Source & reuse terms

- BnF, MS italien 1590, f. 392 (view 393) and f. 393r (view 394): `https://gallica.bnf.fr/ark:/12148/btv1b10037390v` (IIIF via `openapi.bnf.fr`). Public-domain / non-commercial reuse terms per BnF Gallica; no images committed.

### Local checks

- `kuba_f392_2112/decode.py`: exit `0`, `398 tokens | table-mapped: 377 (94.7%) | missing=0`
- `docs/_check_profile.py` schema, `credit_errors`, and measured-file check (against worktree `profile.json`): `VALID, 4 unknown field(s)` (the same 4 historical `unknown` fields already on `upstream/main`)
- `reading_problems('trezzo1464', prof)`: `NONE (0 hard, 0 soft)`
- `reading_review`: omitted

### AI & contributor disclosure

Done by `KubaFracek` (`kubafracek`) using `Gemini Helium High` orchestrated by `Gemini Neon`. Credit for earlier work remains with `arya` (14 Nov 2026), Brice Dudout (25 Nov 2026, PR #994), and `ajbeling` (12 Dec 2026).
