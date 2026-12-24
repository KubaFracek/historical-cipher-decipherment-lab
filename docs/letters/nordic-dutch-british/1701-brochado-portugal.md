# José da Cunha Brochado 309 groups (independent blind verification)
<!-- year: 1701 -->
<!-- read: 81.3% -->

![81.3%](../../../assets/progress/p0813.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3111](https://github.com/dbourdeau/cyphersolver/pull/3111) (`merged`)

## Summary & Notes

**Upstream title:** Verify brochado1701a: independent blind transcription of all 309 groups (2 discrepancies in 17020731)

Independent blind transcription and raw-ink verification of all **309** cipher code groups across all four letters of `brochado1701a` (Academia das Ciências de Lisboa, Série Azul 554, [`ma0554_md.pdf`](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf), PDF pp. 45–46, 49, 228, and 275), expanding the earlier 59-group blind check in `evidence/`.

- **Disclosure:** AI-assisted verification by Jakub Frąckiewicz (`kubafracek`) using **Gemini Helium High** (orchestrated by **Gemini Neon**); no human palaeographer checked the readings.
- **Blind-order caveat:** `verification_kubafracek/blind_transcription.txt` was written and LF SHA-256-hashed before checking out or reading `targets/brochado1701a/`. The blind order rests on our own record, since the digest is first published together with the comparison result in this PR.
- **Images:** No scan crops are committed, respecting the Academia das Ciências de Lisboa reuse rules (`Regulamento de obtenção e utilização de imagens`, 2 November 2023).

### Summary of results
- Frozen blind file LF SHA-256: `49f22efb7631002e571af313620fba5952e22821298efe3acdb497a9dbad2dad` (protected by `verification_kubafracek/.gitattributes` `-text`).
- Exact script-verified agreement (`compare_blind_kubafracek.py`): **304/309 (98.38%)** raw exact; **307/309 (99.35%)** normalized (stripping 1 blind `?` flag and 2 scribal `1:` colon separators):
  - `17010330` (pp. 45–46): **85/85 (100.00%)**
  - `17010406` (p. 49): **125/125 (100.00%)** normalized (`124/125` raw; 1 blind `?` resolved to `1`)
  - `17020426` (p. 228): **50/50 (100.00%)** normalized (`48/50` raw; two scribal `1:` colons)
  - `17020731` (p. 275): **47/49 (95.92%)**

### Two discrepancies in `17020731` (PDF p. 275, adjudicated at 1000 dpi)
Existing repo transcriptions, keys, readings, translations, replay files, and scores are left unchanged for maintainer review:
1. **Token #2 (`275R.1-2`): ink reads `36` (`a`), not `56` (`i`).** `41 36 46` decodes to **`nam`** (*não*, "not") — *"*(e esta nova ja)* **nam** he boa pera nos"* — matching the existing English translation and resolving the open `[?nim]` slot.
2. **Token #26 (`275R.3-5`): ink reads `26` (`c`), not `16` (`e`).** The clerk wrote the same cursive `2` as in `26.` at the start of line 4 (ligatured into `6`), yielding literal `ncutros` — a probable one-digit scribal slip for intended *neutros* ("neutral").

### Files added / updated
- `targets/brochado1701a/verification_kubafracek/.gitattributes`
- `targets/brochado1701a/verification_kubafracek/blind_transcription.txt`
- `targets/brochado1701a/verification_kubafracek/compare_blind_kubafracek.py`
- `targets/brochado1701a/verification_kubafracek/report.md`
- `targets/brochado1701a/NOTES.md` (appended `## Independent verification (22 Dec 2026, Jakub Frąckiewicz)`)
- `targets/brochado1701a/profile.json` (added `kubafracek` verification credit, dated verification entry, `independent verification`, and `Gemini Helium High` without altering prior entries)

### Validation
- `docs/_check_profile.py brochado1701a`: valid, 0 unknown fields
- `docs/_check_reading.py brochado1701a`: exit 0 (unchanged)
- `docs/_check_terms.py brochado1701a`: 0 hits
- `_texts.reading_problems`: `([], [...])` (0 hard errors)
- `targets/brochado1701a/verification_kubafracek/compare_blind_kubafracek.py`: SHA-256 PASS, 307/309 (99.35%)
- Credit: Jakub Frąckiewicz (`kubafracek`).
