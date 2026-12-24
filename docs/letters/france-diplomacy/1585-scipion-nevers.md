# Scipion to Nevers (BnF fr. 4696 transcription & key table)
<!-- year: 1585 -->
<!-- read: 68.9% -->

![68.9%](../../../assets/progress/p0689.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3443](https://github.com/dbourdeau/cyphersolver/pull/3443) (`merged`)

## Summary & Notes

**Upstream title:** scipion1585: sign transcription and key file for fr. 4696 ff. 5r, 62r-v, tested on the period gloss of f. 5r

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

The three BnF Français 4696 pages of `scipion1585` (ff. 5r, 62r, 62v) had only George Lasry's deciphered runs, without a sign transcription or a key file. This adds both and tests them.

- **Transcription:** all 952 cipher signs, by shape from the Gallica images, before any file of the folder was opened.
- **Key file:** Lasry's runs on ff. 62r-v (326 signs) set against the transcription give 43 sign values. With six code groups from his key image, 912 of the 952 signs have a value.
- **Held-out test on f. 5r**, which was kept out of the key and carries a decipherment of the time between the lines: 532 of 537 valued signs agree (99.1%); 10,000 matched shuffled keys reach 151 at best. A key from 62r alone gives 170 of 172 on 62v, and one from 62v alone 134 of 134 on 62r.
- **New values,** each fitting every place the sign occurs: the sharp sign is f (5), the dotted lozenge o (8), one sign is *et* (5). A few more rest on the f. 5r gloss only and are marked so in `new_values.tsv`.
- **Readings that change Lasry's text:** 62r "guardar di pigliar gente", "dovranno far" (he has "car?"); 62v "le guide et compagnia pratica ... forieri", "si offerisce", "che tiene la casa con Re di Spagna"; 5r "prima ch'io mi doglia". The reading and an English translation mark every hole.

**Limits.** The f. 5r gloss was on the page while the signs were transcribed, and it was aligned by hand after the key was built. The order of work rests on our own record. Français 4698 ff. 30r-31r and 104r (about 2,100 of the 3,078 groups, mostly code figures with dots and bars) are not transcribed. Paolo Rosson's Français 4696 glosses were not compared with the holes. No palaeographer has checked this.

Earlier files and `fraction_read` are unchanged. It builds on George Lasry's decipherment and on the records of Paolo Rosson and Brice Dudout. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek).

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every hole and every value resting on one place is marked.
- `python docs/_check_profile.py scipion1585`: valid, the same 7 unknown fields.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py scipion1585`: unchanged (0.678).
- `key_tools.py build`, `decipher` and `test` give the same output on a second run.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
