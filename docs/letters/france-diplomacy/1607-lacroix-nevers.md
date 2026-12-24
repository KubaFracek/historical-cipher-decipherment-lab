# La Croix cipher letter 1607 (clear copy on f. 62 & 164/170 groups read)
<!-- year: 1607 -->
<!-- read: 96.5% -->

![96.5%](../../../assets/progress/p0965.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3440](https://github.com/dbourdeau/cyphersolver/pull/3440) (`merged`), [dbourdeau/cyphersolver#3519](https://github.com/dbourdeau/cyphersolver/pull/3519) (`open`)

## PR #3440 — lacroix1607: clear copy of the cipher passage found on f. 62; 164 of 170 groups read, four readings corrected

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

**A clear copy of this cipher passage is in the same volume.** It is a small leaf numbered f. 62 (BnF Français 16913, Gallica views [f486](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f486.item) and [f485](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f485.item)), from "Le Comte de fuentes ne desarme point" to "le filz aysné du Duc de Mantoue". The notes said no such leaf had been found. We do not know whether anyone has noticed or printed it before.

- **164 of 170 cipher groups can now be read** (the main files have 85 of 171): 150 are spelled by values from the clerk's glosses, twelve of them new sign values (*qui*, *les*, *ce*, *et*, *est*, *faire* ...); 14 need at least one value from the leaf; six are not read.
- **Four of the 85 strict readings change:** B02.08 and B11.08 *forces* (not *frais*), B08.04 *frère* (not *forces*), M02.05 *pays* (not *Espagnols*).
- **Cover names solved by the leaf:** *plombier* the Sultan, *juillet* the Duke of Savoy, *fourniment* the Emperor, and others.
- **Signs:** both cipher pages were copied from the images before the existing transcription was opened. 420 of 446 signs agree; the 24 differences were looked at on the image and four stay open (`differences.tsv`).
- **Control:** 95.4% of the letters of the 150 groups are found in order in the leaf; 1,000 keys with shuffled values reach 57.1% at best.

**Limits.** The new gloss values were not written down before the leaf was seen, so the leaf is not a blind test of them, and the order of work rests on our own record. The agreement with the leaf (144 of 150 groups) was judged by us. The leaf paraphrases in places: at B11.10 the cipher spells *souspeson* where the leaf has *les trouppes dudit conte de fuentes*. No palaeographer has checked this.

**For you to decide:** whether to move the main files to this reading. We left them, `fraction_read` and the review grade as they are. If they move, `plaintext`, `prior_solution`, `gaps` and `fraction_read` in `profile.json` are out of date.

It builds on the transcription, key and gloss table directed by Craig Vander Galien. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek).

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Groups not read and words resting on the leaf alone are marked in `reading_v2.md`, which has the French and the English.
- `python docs/_check_profile.py lacroix1607`: valid, the same 2 unknown fields.
- `python docs/_replay.py lacroix1607 --check`: reproduces. `_validate.py`: passes with the figures already recorded.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py lacroix1607`: "not a reading" on two main files, before and after this change.
- `compare.py` and `check_v2.py` give the same output on a second run.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## PR #3519 — lacroix1607: main files moved to the reading of 23 December; 150 of 170 groups from the glosses, 164 with the clear leaf

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This is the second PR you asked for in the review of #3440. The main files now have the reading made there.

- **Signs and values.** The corrected signs, words and values are in `transcription.tsv`, `key.tsv` and `decryption.tsv`. `key.tsv` is built from `glosses.tsv`, so the corrected and new glosses are there too. `replay.json`, `replay.tsv` and `validation.tsv` are rebuilt.
- **Count.** 150 of 170 groups (88.2%) come from the gloss values alone, and this is `fraction_read`. With the clear leaf it is 164 of 170 (96.5%). Six groups are not read. `replay.py` counts this from the files.
- **The 14 words that rest on the leaf** stand in braces in the group table and the French. Their values in `key.tsv` have the grade "clear leaf f. 62 only". They are left out of the statistical test, and the replay shows them as marked or as signs with no value.
- **French and English.** `reading_fr.md` and `translation_en.md` now have the text of `reading_v2.md`, unchanged. They stay two files so that the reading check does not score the English as French.
- **Credit.** The solution stays Craig Vander Galien's. The transcription, key, group table, French and English of 11 December are kept in `main_20261211/`.

`NOTES.md` has a new section with every changed sign, reading, gloss and key row, and the reason for each sign.

**Please look at these:**
- `replay.py` had to change. A sign with competing glosses now takes its commonest value (before, it had none). One group, B08.03 *Léopold*, needs another attested value of its first sign, and this is declared in the file.
- `fraction_read_unit` is now "words", because the share counts groups. By signs it is 386 of 466 (82.8%), and `_reading_verdict.py` notes the difference.
- `prior_solution.used` is now true, because 14 words draw on the leaf.
- The review grade in `profile.json` was given to the old reading. We left it for you to renew.
- `docs/_manifest.py` still says 85 of 171 are credited. We did not edit it.

The gloss values were not written down before the leaf was seen, so the leaf is not a blind test of them. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No palaeographer has checked it.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Groups not read and words resting on the leaf are marked in the French and the English.
- `python docs/_replay.py lacroix1607 --check`: reproduces, 150 exact, 0 unmarked differences.
- `python docs/_validate.py lacroix1607`: pass (z 7.7 against random keys, 10.9 against refitted keys; before 6.9 and 6.3).
- `python docs/_check_profile.py lacroix1607`: valid, the same 2 unknown fields.
- `python docs/_check_reading.py lacroix1607`: `reading_fr.md` goes from "not a reading" (0.308) to "marginal" (0.677). `decryption.tsv` is still "not a reading", because it is a group table.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `compare.py` and `check_v2.py` now read the files in `main_20261211/` and give the same figures as before.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
