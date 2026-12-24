# Michel de Seure diplomatic cipher (BnF fr. 3151 key extension)
<!-- year: 1559 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#7045` · [dbourdeau/cyphersolver#2995](https://github.com/dbourdeau/cyphersolver/pull/2995) (`merged`)

## Summary & Notes

**Upstream title:** seure1559 (#7045): extend key from BnF fr. 3151, commit frozen key/control script (No. 5 decoded, not read)

Extends `targets/seure1559` (catalogue #7045, BnF NAF 6638 nos. 4–5, early 1559) in place by matching the 19th-century copyist's redrawn signs against the original `seure1558` scans (`BnF fr. 3151`, Gallica `btv1b9059865k`). No. 5 remains **`not read`** / **`decoded, not read`** (most lines in `reading.md` still contain `[...]` gaps pending sign-by-sign re-transcription).

- **Key & decoder**: `key.tsv` (234 rows: 226 mapped, 8 unassigned `N_*` marks) + deterministic `decode.py` → `decryption.txt` (294 lines, 4,531 tokens, 11 unassigned `?` = 0.24%). Major recoveries include `S027 = s`, `S001 = par`, `L_tas = nauires` (`tae` misread), `S043/S054 = o`, `S050 = m`, `S055 = que`, `S068 = b`, `S089 = faict`, `S111 = vous`, and `f041` copyist eye-skip duplication (`et si necessaires besongnes`).
- **Frozen key & control script**: commits `key_frozen_v1.tsv` (222 entries; committed LF SHA-256 `57636fc7296e3e5a40843b37c5f8d15ee921911ac1a1e3727a120c08fbfd9377`; original CRLF SHA-256 `654a95fd800e824e3f5227a0cb0254162a562c230b72bb183f516ac7c7a00e7d`, fixing a dropped-`0` typo in the earlier 63-char string) and deterministic `control_test.py` (all 43,505 lexicon words sorted + `seure1558` plaintext, 200 matched permuted controls on unmodified `transcription_f053-f055_heldout.tsv`, LF SHA-256 `b3a33806b6e54f3e9bed7072df3cf50d486a52fbdc96dc1b5af9e606a68632bc`):
  - 4-gram LM avg logP/char: `-2.5913` vs CTRL mean `-3.0587` / max `-2.6767` (`z=+2.78`, `200/200`).
  - Word≥4 DP coverage (`L <= 13`): `0.5580` vs CTRL mean `0.3770` / max `0.5204` (`z=+2.98`, `200/200`).
- **Post-test changes & scope**: all 20 value diffs from `key_frozen_v1.tsv` to `key.tsv` are tabulated in `validation.txt` and `NOTES.md`. `key.tsv` is therefore an in-sample refinement on `f041` + `f047–f055`, and `f053–f055` are now spent and cannot serve as an unseen held-out test again. The `0.6152` (`0.615`) figure is DP dictionary letter coverage on raw `decryption.txt`, not share of words read.
- **Status & prior work**: No. 5 is `decoded, not read` (`outcome.class: "not read"`, `fraction_read: 0`, `first_break: false`). Brice Dudout's 9 Dec 2026 `profile.json` text (`title`, `method`, `parts`, `human_role`, `models`, `credits`) and `NOTES.md` are preserved verbatim alongside the 21 Dec update.
