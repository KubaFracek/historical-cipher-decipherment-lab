# Hurault de Maisse ff. 406 & 410-411 (second blind reading)
<!-- year: 1593 -->
<!-- read: 90.8% -->

![90.8%](../../../assets/progress/p0908.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3522](https://github.com/dbourdeau/cyphersolver/pull/3522) (`open`)

## Summary & Notes

**Upstream title:** maisse1593: second blind reading of the cipher lines of ff. 406 and 410-411; y separated into two signs

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

A second blind reading of the cipher lines of ff. 406 and 410-411, which had one reading each (first item under Remaining gaps), and an answer on the signs the first readers could not separate.

- All 148 cipher lines were read again from the Gallica images and compared by script with Andrew Beling's transcription: **5,840 of 6,267 aligned signs agree (0.932)**.
- 265 places change a value under the key. Each was looked at again on the image: 102 go to the new reading, 98 to the existing one, 11 to a third, and **54 stay open**.
- With the key unchanged, the settled reading matches the clear copies at **0.921 (f. 406, was 0.906) and 0.922 (ff. 410-411, was 0.908)**. This is in-sample: the key was built on the same lines, and the copy was open while the differences were settled.
- **The `y` sign is two signs.** With a u-shaped head the copy has o (52 of 66, never y or i alone); with a v-shaped head it has y or i (50 of 59, never o alone). Tomokiyo's key already draws them apart.
- **Two shapes had no value of their own:** a crossed `yy` is mm (7 of 7 places; 0 of 41 for the plain one), and `6b` with a bar on top is nn (4 of 4; 0 of 8 without the bar). With these and the `y` split the match is 0.928 and 0.931. No held-out lines are left to test them on.
- `4` and `a~` alone cannot be settled from these leaves. The three open copy readings in Brienne 13 were not looked at.

The main files and `fraction_read` are unchanged. The settled reading is `verification_kubafracek/settled_transcription.tsv`, with every decision in `corrections.tsv`. `NOTES.md` has a dated section and `profile.json` a `verification` entry and credit.

That the blind file came first rests on our own record (its SHA-256 is in `NOTES.md`). The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

No new reading of the letters is claimed; the French, its translation and `fraction_read` are as they were.

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every place that differs in value is listed with the decision (`corrections.tsv`).
- `python docs/_check_profile.py maisse1593`: valid, 8 unknown fields, as before.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py maisse1593`: same output as before (clean share 0.905).
- `python docs/_validate.py maisse1593`: verdict pass, the figures already in `NOTES.md`.
- `settle_and_test.py` run twice, same output; it reproduces the repository's own 2,509/2,768 and 0.9083 for the existing reading.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
