# Sormano cipher no. 63 f. 115r (blind reading & rr/z split)
<!-- year: 1593 -->
<!-- read: 64% -->

![64%](../../../assets/progress/p0640.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3446](https://github.com/dbourdeau/cyphersolver/pull/3446) (`merged`)

## Summary & Notes

**Upstream title:** sormano: no. 63 f. 115r lines 1-27 transcribed blind and read; the looped b-sign is two signs (rr and z)

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This works two open gaps of no. 63 (BnF fr. 3096): f. 115r lines 1-27, read only in part so far, and the looped b-sign, z in no. 63 and rr in no. 66.

**f. 115r lines 1-27**
- 887 cipher signs were transcribed from the Gallica image before the folder's texts were opened. On the four lines that overlap Brice Dudout's sign file, **124 of 133 signs agree**; two of the nine differences stay open.
- With the key unchanged, **139 of 149 cipher words are sure**, 8 probable, 1 restored and 1 group unread. A translation is included.
- Gaps closed: *l'habia mo[s]tro [...]* is **l'habiamo trovata non si voler rimovere** (we found him unwilling to move); *dovesi [...] ben risoluta* is **dovesi o fosi ben risoluta** (word cut probable).
- Control: dictionary-word chains cover 0.925 of the letters, against at most 0.383 in 400 permuted-key and shuffled-sign runs.
- Shape alone separates pi/n, pi/square pi and Y/y in these lines (labels shuffled inside each pair). For T/tau the test is weak: 11 signs.

**The looped b-sign is two signs**
- A small plain B is **rr** in all 12 places. A large B with a flourish is **z** in all 23. All 35 places are listed in `two_b_signs.tsv`.
- The rr has outside evidence: in no. 62 the plain B stands under the contemporary decipherment "ala carrica".
- This gives four words elsewhere in no. 63: *l'error* and *carrica* (both unread before), *guerra* (written out at the line end, where the sign file had missed two signs), and *rimarra* on f. 123r (was *rima{s}a*).
- The forms were sorted with the words known, so this part is not a blind test.

Still open: the three signs *t u n* before *oltra ne excluse*. `KEY.md`, the earlier files, their word counts, `fraction_read` and the state are unchanged; whether to update them is left to you.

That the blind file came first rests on our own record (its SHA-256 is in `NOTES.md`). The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every word is listed as the signs have it, with its status (`reading_words.tsv`); slips in the enciphering are listed in `reading_f115r.md`.
- `python docs/_check_profile.py sormano`: valid, 10 unknown fields, as before.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py sormano`: same output as before; the new reading alone scores 0.629 (marginal), in the range of the folder's other readings.
- `check.py` run twice, same output.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
