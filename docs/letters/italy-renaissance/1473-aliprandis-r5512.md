# Aliprandis cipher dispatch (DECODE R5512, Family K & blind sign audit)
<!-- year: 1473 -->
<!-- read: 83.8% -->

![83.8%](../../../assets/progress/p0838.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#2638` · [dbourdeau/cyphersolver#2987](https://github.com/dbourdeau/cyphersolver/pull/2987) (`merged`), [dbourdeau/cyphersolver#3190](https://github.com/dbourdeau/cyphersolver/pull/3190) (`merged`)

## PR #2987 — aliprandis1473 (cat. 2638, DECODE R5512, Family K): read in part with prabal-rje key and AP AP -> p correction

Closes #2736. Follow-up to #2699.

This PR adds **`targets/aliprandis1473/`** for **DECODE R5512** (ASMi, Carteggio Visconteo-Sforzesco, cart. 1598, no. 38; catalogue `2638`, Family K — Pietro de Aliprandis to the Duke of Milan, Ghent, 12 February [1473?]), plus a one-line pointer in `targets/sforza1598/NOTES.md`.

Following the project's precedent for split Sforza families (`genova1458`, `verulano1514`, `capituli1520`, `bonus1453`, `nicolobologna1472`, `montefeltro1458`, `ottocarretto1458`, `gradi1461`), `prabal-rje`'s decodes of sibling Family K records **R5511** and **R5513** (PR #825) remain untouched in `targets/sforza1598/outside_prabal-rje_2026-11-19/` as `decoded, not read`. No DECODE images are included.

### Summary of contents

- **Transcription & deterministic replay (`r5512_signs.txt`, `key.tsv`, `decode.py`, `r5512_decryption.txt`, `slots.tsv`, `r5511_ap_checks.tsv`):**
  - 20 lines, 391 word slots (1,597 single-character working labels + 21 bracketed groups).
  - `python targets/aliprandis1473/decode.py` reproduces `r5512_decryption.txt` exactly (`20 lines, 391 slots, 0 mismatch`), byte-identical to `exp45_sforza_review/sample_replay.txt`.
  - Credits **Prabal Gupta (`prabal-rje`)** for the Family K key (PR #825) and **Jakub Frąckiewicz (`KubaFracek`)** for the R5512 reading and the `AP AP -> p` correction (`K = p`), verified across R5511's 11 `AP AP` pairs and 10 singles (*alissrandum* → *aliprandum*).
- **Reading & translation (`reading.md`, `translation.md`):**
  - Full coherent Italian reading (`reading.md`) and English translation (`translation.md`).
  - `[22]` (L06.14, *"a li [22] del messe"*) is reclassified as a **plain date numeral** rather than a nomenclator code-group:
    - **348 read / 379 non-code slots = 91.8%** (excluding 12 certain unexpanded code-groups: `[Lxxxx]`, `[80]` × 7, `[20]`, `[70]` × 2, `[90]`).
    - **348 / 391 = 89.0%** of all 391 slots.
    - 31 open holes (23 unclear/non-word slots including *apreoia* and *becho*, plus 8 `?`-marked bracketed groups).
    - Earlier `exp49_r5512/count.py` convention (keeping `[22]` as a code-group) gave `347/378 = 91.8%` / `347/391 = 88.7%`.
    - Strict editorial alignment check against `r5512_decryption.txt`: `89` marked (`{...}` or `[...]`), `302` unmarked, `0` unmarked differences.
- **Provenance, reconciliation, and external collation (`NOTES.md`, `WORKLOG.md`):**
  - **`K1.letters` provenance:** created in local session `HistoricalCiphers/scratch/e45/` on **17 Dec 2026** (`18:48:44` `crop.py`, `18:49:41` `D1.txt`/`sol.py`, `18:53:40` `z.py`, `18:54:09` `D2.txt`, `18:58:21` `K1.letters`). Verified zero *CSP Milan* borrowing (`parlamento`, `iruxela`, `apresia`, `strache`, `hecho`, `cleueo`, `alipandis`, `silice`, and unexpanded codes); cannot rule out consulting PR #825 R5511/R5513 decodes.
  - **`13` vs `14` bracketed numerals:** 21 bracketed groups total = **14 Arabic numerals** (`[80]` × 7, `[80?]`, `[70]` × 2, `[70?]`, `[22]`, `[20]`, `[90]`) + **6 Roman numerals** (`[Lxxxx]`, `[M?]`, `[Lxx?]` × 2, `[Lx?]`, `[DC?]`) + **1 `[?]`**. Split by `?` flag: 13 without `?` (which included `[22]`) and 8 with `?`. Removing plain date `[22]` leaves 12 certain + 8 uncertain code-groups.
  - ***CSP Milan* vol. 1 (1912), no. 245 collation** (Hinds, pp. 172–173, *ASMi, Potenze Estere, Borgogna*, via [British History Online](https://www.british-history.ac.uk/cal-state-papers/milan/1385-1618/pp172-177)): kept **strictly separate** as external calendar glosses (confirming date, signer, `[80]` = Duke of Burgundy, `[70]` = King of England, *astorlini* = Easterlings/Hansa, plus 8 textual divergences: `parlamento`/`parentato`, `iru?ela`/`Rudella`, `apreoia`, `a li populi`, `in rota`, `becho`/`strache`, `[90]` in L15, and L16–L20 omitted in CSP).
  - Includes `## Transcription doubts`, `## Remaining gaps`, and `## Escalation`.
- **Profile (`profile.json`):**
  - Strictly schema-valid; credits `prabal`, `kubafracek`, and `decode`; discloses tools and AI models (`OpenAI Codex (GPT-6)` for `exp45`/`exp49` and `#2736`; `Gemini` for PR assembly and CSP Milan collation).
  - `reading_review` intentionally omitted for maintainer review on merge.

### Local validator results (`PYTHONUTF8=1`)

- `decode.py`: `OK: 20 lines, 391 slots, 0 mismatch`
- `docs/_check_profile.py aliprandis1473`: `result: valid, 2 unknown field(s)` (`documents[0].year`, `system.key_order`)
- `docs/_check_reading.py aliprandis1473`: `marginal 0.676 23/34 sentences holes 0.113 it reading tr=y reading.md [read in part]`
- `docs/_reading_verdict.py aliprandis1473`: `no validation.tsv (the pairs file; see docs/_validate.py)`
- `texts_problems`: `[]`
- `reading_problems`: only the intentionally omitted `reading_review` hard check + 1 soft note (`68% of sentences clean in reading.md`).

### Credits & disclosure

- **Jakub Frąckiewicz (`@KubaFracek`)** — R5512 working transcription, reading, English translation, `AP AP -> p` correction, and CSP Milan collation (AI-assisted: OpenAI Codex GPT-6; PR assembly & collation: Gemini). No independent human second transcription or blind test.
- **Prabal Gupta (`prabal-rje`)** — Family K ciphertext-only key on R5511 and R5513 (PR #825).
- **DECODE (DECRYPT project)** — archive image access for R5512 (I30581).

## PR #3190 — aliprandis1473: blind R5512 sign audit (316/377 = 83.8% strict; read in part, open avenues)

Follow-up to #2987 (and #2699 / #2736) answering the review invitation for a sign-by-sign transcription and audit of DECODE R5512 P1.

### Summary of changes
- **Fresh blind sign-by-sign transcription:** added `targets/aliprandis1473/transcription_r5512_fresh_kuba.txt` (LF SHA-256 `6ec49f463f6578bda3e037883e3d4221ffe3494403dcffdcb74f590a289ccea3`, protected by `targets/aliprandis1473/.gitattributes` `-text`), transcribed across all 20 lines directly from the native embedded JPEG (`1876 × 1275`) of `IMG_R5512_I30581_P1.pdf` with `targets/aliprandis1473/` excluded from the sparse checkout.
  - *Blind-order caveat:* the blind order rests on our own session record because this LF SHA-256 is first published in this PR (no prior external freeze timestamp).
- **Revised v2 sign stream & deterministic replay:** added `r5512_signs_v2.txt` (9 raw-ink updates verified on 5× native-JPEG crops) and `r5512_decryption_v2.txt` (reproduced via `python targets/aliprandis1473/decode.py --v2`, 20 lines, 391 slots, 0 mismatches). Original PR #2987 files (`r5512_signs.txt`, `r5512_decryption.txt`, `slots.tsv`, `key.tsv`, `r5511_ap_checks.tsv`) remain untouched.
- **Strict count progression (read-bar rules):**
  - **Before (PR #2987):** `302/379 = 79.7%` (77 holes, 12 certain unexpanded code-groups; `in progress`).
  - **After (v2 audit):** **`316/377 = 83.8%`** (61 strict holes, 14 certain unexpanded code-groups; **`read in part, open avenues`**). *(Even on the prior 379 denominator, `316/379 = 83.4%` clears 80%.)*
  - Settled 6 `?`-marked cipher words on crisp 5× crops (`L04.17 manda`, `L07.02 risposta`, `L12.16 omni`, `L18.11 risposta`, `L18.15 mandati`, `L19.01 poi`), confirmed 2 `?`-marked code-groups (`L04.02 [80]`, `L05.03 [70]`), and un-braced 8 already-exact mechanical decodes (`Ielandia` × 2, `astorlini`, `partie`, `mesi`, `Aliprandis`, `vosuto`, `Silice`).
  - Updated `L11.10 hLRv?5` → `hLRv1O5` (`strac[b/h]e`, kept strictly as a `[b/h]` hole) and confirmed `L05.06 parlamento` on 5× raw ink (authentic divergence from *CSP Milan* no. 245 *parentato*).
  - **Retracted EXP49 loop-`O` rightward-bar hypothesis:** a 5× comparison of 12 expected-`b` vs 12 expected-`h` sites showed no systematic stroke distinction, so all 39 `O`-containing words (41 occurrences) remain strictly unresolved `[b/h]` holes.
- **Metadata & write-up readiness:** updated `reading.md`, `translation.md` (preserving the marked *Easterlings* gloss on L11), `NOTES.md` (`## Transcription doubts`, `## Remaining gaps`, `## Open avenues`, `## Escalation`), `WORKLOG.md`, and `profile.json` (`outcome.gaps`, updated counts; prior PR #2987 maintainer `reading_review` preserved untouched for re-review). No DECODE images or generated site files are included.

### AI disclosure & credits
- Blind transcription, 4×/5× native-JPEG audit, and file updates were performed with **Gemini Helium High** (orchestrated by **Gemini Neon**); no human palaeographer has checked the updated crops.
- Existing credits (`prabal-rje` for the Family K key from PR #825; `kubafracek` for the R5512 reading and `AP AP -> p` correction; DECODE) and *CSP Milan* vol. 1 no. 245 separation are preserved intact.

### Local checks run
- `python targets/aliprandis1473/decode.py` → `OK: 20 lines, 391 slots, 0 mismatch`
- `python targets/aliprandis1473/decode.py --v2` → `OK: 20 lines, 391 slots, 0 mismatch`
- `python docs/_check_profile.py aliprandis1473` → `valid, 2 unknown field(s)` (`documents[0].year`, `system.key_order`)
- `python docs/_check_reading.py aliprandis1473` → `clean share 0.618, worst R5512 0.618, shapes {'reading': 1}, translated 1/1`
- `python docs/_check_terms.py aliprandis1473` → `0 hit(s)`
- `_texts.reading_problems(...)` → `([], [soft 62% note])`
- `_check_writeup.py` target checks: `open_avenues_ok` = `(True, [])`, `doubt_problems` = `[]`
