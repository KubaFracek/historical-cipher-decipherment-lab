# Birago to Nevers 1572 (double-cross e/n split & corrected readings)
<!-- year: 1572 -->
<!-- read: 90.7% -->

![90.7%](../../../assets/progress/p0907.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3441](https://github.com/dbourdeau/cyphersolver/pull/3441) (`merged`), [dbourdeau/cyphersolver#3515](https://github.com/dbourdeau/cyphersolver/pull/3515) (`open`)

## PR #3441 — birago1572: the double cross sorted (one bar = e, two bars = n), second transcription, passages corrected

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This takes up the open "retry" line in the notes of `birago1572` (BnF Français 3251): the sort of the 196 undecided double crosses, and a new look at the holes of nos. 71, 85, 86 and 90.

- **The double cross is two signs.** One bar = e, two bars = n. 161 of the 196 were sorted by shape before the sign files were opened, 32 later with the files open; 3 are no double cross or cannot be told. 147 of 150 blind forms agree with the letter the older readings had chosen by sense. With the forms shuffled inside each letter the mean is 75.3 and the best of 20,000 runs is 99.
- **Key:** the theta with two bars is *da* (3 cases); the 4 is *g* in all 8 cases, which closes "g or t"; two small rings are c or cc (4 cases).
- **Transcription:** nos. 71, 85 (f. 168r), 86, 87 (f. 178r-v) and 90 (ff. 184r-185r) were transcribed by shape first. 2,585 of 2,625 paired signs agree (98.48%). The corrections are in `corrections.tsv`.

**Readings that change**

- No. 86: "il servigio del [Re] io non aquisti la mala gratia" (was "di Dio ... acquistarsi"); "con Costanzo Cordero, di manie[ra] che".
- No. 90: "sopraintendente, meno venutone" (was "temeno"); "depende da la casa di Memoransi e favorise li [Ugonotti] a ogni suo potere"; "prattica" and "effetto" are no slips of the clerk.
- No. 71: "f[a]vore et agiutto da [Bellegarde]". F. 166: "il castello non vale nulla" (was "e va annulla").

**Limits.** Most second looks at the image were made knowing the reading, and ff. 168v, 185v, nos. 73, 77, 82 and f. 166 are marked as not blind. The order of work rests on our own record. Codes 53, 58, 67 and 15 stay open (one case each), as do the letters hidden in the gutter.

The earlier files and `fraction_read` are unchanged; everything new is in `verification_kubafracek/`. It builds on the readings and key of Brice Dudout and on S. Tomokiyo's key. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No palaeographer has checked it.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Open signs and codes are listed in `NOTES.md`; changed passages are in `readings_revised.md`.
- `python docs/_check_profile.py birago1572`: valid, 0 unknown fields.
- `python docs/_check_terms.py`: 0 hits. `python docs/_check_reading.py birago1572`: same target line as before.
- `compare.py`, `test_double_cross.py` and `build_v2.py --check` give the same output on a second run.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## PR #3515 — birago1572: corrected passages carried into the main readings, words counted again (721/831 to 758/836)

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This follows the comment on PR #3441: the corrected passages are carried from `verification_kubafracek/` into `texts/*_reading.md`, and the words are counted again.

- **Readings and translations of nos. 71, 77, 85, 86, 87 and 90 are corrected.** Every sign behind a changed word was looked at again on the Gallica images, including nos. 71 and 85 and f. 185r, which had not been checked in the review. This second look was made knowing the reading, so it is not blind. The image refused none of the corrections.
- Two words are carried over only as probable: "servigio" in no. 85 (written "reruigio") and "è" in no. 86 (partly in the gutter).
- **The count goes from 721 of 831 words (0.868) to 758 of 836 (0.907).** `count_words.py` calls the project's own `v10_relabel.py`. On the files before this change it gives the published 721 of 831 and the published share of each letter, so `fraction_read` is updated.

| letter | before | now |
|---|---|---|
| no. 71 | 0.780 | 0.860 |
| no. 77 | 0.879 | 0.939 |
| no. 85 | 0.784 | 0.892 |
| no. 86 | 0.834 | 0.895 |
| no. 87 | 0.900 | 0.914 |
| no. 90 | 0.889 | 0.913 |

`NOTES.md` has a dated section with every changed line (old, new, reason, folio). `profile.json` has one new `solution` entry, and its transcription and decryption links for these six letters now point to `signs_v2/`, as they already did for f. 166. The older sign files, notes and credits are kept.

**For you to decide:** no. 77 (24 cipher words) now has two holes, which is within the floor for short texts. I left it as "read in part". The review grades were given to the older readings and are not changed.

Still open: codes 53, 58, 67 and 15, the cross with four dots in no. 71, a few unread groups in nos. 85 and 90, and the letters in the gutter.

The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every changed line is listed with what the image shows; doubtful words stay marked and count as not read.
- `python docs/_check_profile.py birago1572`: valid, 0 unknown fields.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py birago1572`: target clean share 0.533, the same before and after. The label of no. 86 goes from "not a reading" to "marginal", that of no. 77 from "marginal" to "not a reading" (0.5 to 0.447; the file is scored with its notes).
- `build_v2.py --check`: 16 files, 0 different. `count_words.py` run twice, same output.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
