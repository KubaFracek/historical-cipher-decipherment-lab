# Niccolò Machiavelli · V/125 full 17-line collation & VI/82 notes
<!-- year: 1510 -->
<!-- read: 94.4% -->

![94.4%](../../../assets/progress/p0944.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#2910` · [dbourdeau/cyphersolver#2986](https://github.com/dbourdeau/cyphersolver/pull/2986) (`merged`)

## Summary & Notes

**Upstream title:** machiavelli1510v134: full 17-line V/125 (cat. 2910) collation and VI/82 3r nomenclator notes

### Summary

Expands `targets/machiavelli1510v134/` with the full 17-line (**707 tokens**, 94 distinct local labels) transcription, deterministic mechanical replay decode, Italian reading, and English translation of **BNCF Carte Machiavelli `V/125` (f. 252 / 5r, catalogue `2910`, 22 August 1510)**, plus `VI/82 c. 3r` nomenclator notes (`32=re`, `43=papa`, `3name=ciamonte`).

- **`V/134` (`2911`) is completely untouched** to avoid any conflict with open PR #2614 (`@BenHammersley`).
- Frozen `key/KEY.tsv`, `key/decode.py`, `key/KEY.sha256`, `protocol/*`, and generated files (`docs/*.html`, `catalogue.json`, `RESULTS.md`, `contributors.json`, `research/leads.json`) are completely untouched.
- No BNCF images or derivatives are committed (Teca links only).
- `outcome.class` remains `"not read"` and **`reading_review` is not assigned** (left for maintainers to grade).

### Files Added / Updated

- Added `targets/machiavelli1510v134/transcription/V125_full_l1-17.txt` — full 17-line sign-by-sign transcription (707 tokens, 94 distinct labels, EXP20 post-review labels).
- Added `targets/machiavelli1510v134/key/V125_key_map.tsv` — exact local-label mapping against `key/KEY.tsv`, explicitly documenting the 3 `VI/82 c. 3r` nomenclator entries absent from `KEY.tsv` (`32=re`, `43=papa`, `3name=ciamonte`) and `tri={d/cc}`.
- Added `targets/machiavelli1510v134/key/decode_v125.py` — deterministic replay decoder (zero post-hoc edits).
- Added `targets/machiavelli1510v134/reading/V125_decoded_raw.txt` — unedited mechanical replay output (13 `{d/cc}` forks and line 14 cancellation `[?ink]` preserved verbatim).
- Added `targets/machiavelli1510v134/reading/V125_reading_it.md` — coherent Italian reading (268/284 unmarked words = 94.37%; 258/284 if every word with a `{d/cc}` fork is excluded) with all 13 `{d/cc}` forks listed.
- Added `targets/machiavelli1510v134/reading/V125_translation_en.md` — full English translation with matching `[?word]` markings and historical summary.
- Added `targets/machiavelli1510v134/WORKLOG.md` — chronological log preserving Brice Dudout's entries and documenting the EXP18–20 V/125 expansion.
- Updated `targets/machiavelli1510v134/NOTES.md` — preserved all existing Brice Dudout / V/134 content; added dedicated V/125 17-line section, `## Transcription doubts`, `## Remaining gaps`, `## Escalation`, BNCF credit line, and flagged stale `catalogue.json` entry `2910` ("not deciphered") for maintainer update to Fachard VI doc. 276.
- Updated `targets/machiavelli1510v134/profile.json` — updated `V125_1510-08-22` measured length (`707` tokens, `94` distinct), appended `solution[]` step, added `outcome.texts[]` entry (`state: "decoded, not read"`), updated `outcome.gaps[]`, added `key/V125_key_map.tsv` to `outcome.key_file`, and credited `kubafracek` alongside `dudout`.

### Honesty / Provenance Disclosure

- **Not blind / not ciphertext-only:** Prior EXP18–19 tables (86 local labels derived from V/136 5r/7r/7v and V/130 14r) were frozen before locating **Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), [doc. 276, §§3–8, pp. 505–507](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4533)** (EXP19 V/125: 199 edits / 83.73% on 1,223 normalised chars vs best of 200 shuffled keys = 984 edits). During EXP20, Fachard VI doc. 276 and BNCF **VI/82** (2r/3r/3v) were consulted for the global crosswalk (124 edits / 89.86%) and text-informed review (78 edits / 93.62%).
- **Existing key method:** `outcome.method` remains `"read with known key"` (matching the existing `profile.json` convention).
- **Credit requested:** `Jakub Frąckiewicz (KubaFracek)` (alongside existing contributor `Brice Dudout`).
- **Tools & AI models:** Python, Pillow, two pre-existing Italian language models, OpenAI Codex (EXP18–20 collation/translation scripts), and Gemini Helium High (PR packaging and local validation).

### BNCF Image Terms

*Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro.*

- V/125 f. 252 (5r): https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856940&azione=showImg (909 × 1266 px)
- VI/82 2r (writing key): https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858592&azione=showImg
- VI/82 3r (names): https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858594&azione=showImg
- VI/82 3v (reading key): https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858595&azione=showImg

### Local Replay & Validation

```bash
PYTHONUTF8=1 python targets/machiavelli1510v134/key/decode_v125.py targets/machiavelli1510v134/key/V125_key_map.tsv targets/machiavelli1510v134/transcription/V125_full_l1-17.txt
PYTHONUTF8=1 python docs/_check_profile.py --measure targets/machiavelli1510v134/transcription/V125_full_l1-17.txt --drop-first
PYTHONUTF8=1 python docs/_check_profile.py machiavelli1510v134
PYTHONUTF8=1 python docs/_check_reading.py machiavelli1510v134
PYTHONUTF8=1 python docs/_reading_verdict.py machiavelli1510v134
```

Results:
- `decode_v125.py` replay diff vs `reading/V125_decoded_raw.txt`: **EXACT MATCH**
- `_check_profile.py --measure`: `tokens: 707, distinct: 94, ic: 0.0192, separation: spaces`
- `_check_profile.py machiavelli1510v134`: `valid, 0 unknown field(s)` (exit `0`)
- `_check_reading.py machiavelli1510v134`: `reading/V125_decoded_raw.txt` `1.0 (29/29 sentences, holes 0.009, it unspaced, tr=y)`; `reading/V125_reading_it.md` `0.479 (34/71 sentences, it reading, tr=y)` (exit `0`; English headers/fork notes included in file)
- `_reading_verdict.py machiavelli1510v134`: `no validation.tsv` (exit `2`, unchanged — target uses `protocol/PREREG.md` / `MESURE_V131.txt`)
- `_texts.reading_problems` (CI `reading-check.yml` simulation): **`hard=0 []`, `soft=0 []`**, `texts_problems: []` (exit `0`)
- Local hash manifests (`key/KEY.sha256`, `protocol/PREREG.sha256`, `protocol/TRANSCRIPTION.sha256`): all checked files `OK`.
