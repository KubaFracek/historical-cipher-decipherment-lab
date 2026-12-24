# Lars Cantersten Westphalia dispatches (independent blind verification)
<!-- year: 1648 -->
<!-- read: 98.3% -->

![98.3%](../../../assets/progress/p0983.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3119](https://github.com/dbourdeau/cyphersolver/pull/3119) (`merged`)

## Summary & Notes

**Upstream title:** cantersten1648: independent blind verification of 00032R, 00011L, and 00009L

Independent blind verification (`#verify`) of `cantersten1648` (Lars Cantersten, Warsaw, 1648; Riksarkivet Diplomatica Polonica `SE/RA/2115/I/5/17`, series `R0003211`, Public Domain Mark / CC0).

### Disclosure & blind-order caveat
- **AI disclosure:** AI-assisted verification performed with `Gemini Helium High` (orchestrated by `Gemini Neon`). No human palaeographer has inspected the scans.
- **Blind-order caveat:** `targets/cantersten1648/` was kept excluded from sparse checkout until `blind_transcription.txt` was written (strict Unix LF, protected with `-text`) and hashed. Because the LF SHA-256 digest is first published together with this report in the same PR, the blind order rests on our own record.
- **Credit:** Jakub Frąckiewicz (`kubafracek`).

### Scope & results
- Scans used (Riksarkivet IIIF, no images committed):
  - `https://lbiiif.riksarkivet.se/arkis!R0003211_00032/full/max/0/default.jpg` (`00032R`, 330/330 tokens)
  - `https://lbiiif.riksarkivet.se/arkis!R0003211_00011/full/max/0/default.jpg` (`00011L`, 129/129 tokens)
  - `https://lbiiif.riksarkivet.se/arkis!R0003211_00009/full/max/0/default.jpg` (`00009L`, 189/189 tokens)
  - `https://lbiiif.riksarkivet.se/arkis!R0003211_00010/full/max/0/default.jpg` (orientation)
- Frozen blind file: `targets/cantersten1648/verification_kubafracek/blind_transcription.txt` (`3340` bytes, LF SHA-256 `7a8d231bbeaa3dfe939ba6f2e9f5fcc8faa0c0b9a1a8bcee24e7065db0ae5851`).
- Exact aligned agreement (`compare_blind_kubafracek.py`):
  - `00032R`: **299 / 330 (90.61%)**
  - `00011L`: **119 / 129 (92.25%)**
  - `00009L`: **184 / 189 (97.35%)**
  - **Grand total: 602 / 648 (92.90%)** (exact token counts on every page; zero insertions/deletions).

### Visual adjudication (3×–5× raw crops, no overlay)
Of the 46 mismatched tokens:
- **22 genuine discrepancies in `contributor_kvant/D/*.tsv`** (ink supports blind reading: 13 on `00032R`, 5 on `00011L`, 4 on `00009L`)
- **1 token where both missed the ink** (`00032R L16b`: `35` = `g` in *olägenheten*, vs repo `37` and blind `34?`)
- **13 blind slips** (ink supports repo reading)
- **10 genuinely ambiguous** (crossed by interlinear strokes or blots)
- Post-adjudication agreement on unambiguous tokens: **615 / 638 (96.39%)**.

Correcting the 23 flagged digit misreadings consistently improves the decoded Swedish under `nyckel_1648.tsv` (notably `00011L L05b` `74/94` → `77/97` *förmodeligen*; `00009L L06/L08` `73` → `33` *blifva*/*uthlofvar*; `00009L L06` `59?` → `50`, removing a hapax in `nyckel_1648.tsv`; `00009L L09b` `36?` → `35` *svergie*; `00032R L11b` `76?/5/6` → `78/8/8` *fördelachtige*; `00032R L16b` `37/13` → `35/73` *olägenheten*; `00011L L03` `3710?` → `3716`; `00032R L18b` `5935?` → `3935`). Full mismatch table is in `targets/cantersten1648/verification_kubafracek/report.md`. Existing transcriptions, keys, readings, translations, and scores were left untouched.

**Verdict:** Key (`nyckel_1648.tsv`), cipher structure, and `read` status of both letters are confirmed.

### Validation
- `docs/_check_profile.py cantersten1648`: valid (2 pre-existing `unknown` fields)
- `docs/_check_terms.py cantersten1648`: 0 hits
- `_texts.reading_problems`: `[]` (0 hard errors; 2 pre-existing advisories)
- `targets/cantersten1648/verification_kubafracek/compare_blind_kubafracek.py`: `SHA-256 check: PASS`
