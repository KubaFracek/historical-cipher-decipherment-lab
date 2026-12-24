# György Rákóczi cipher (codebook check & blind transcription)
<!-- year: 1644 -->
<!-- read: 85.6% -->

![85.6%](../../../assets/progress/p0856.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3447](https://github.com/dbourdeau/cyphersolver/pull/3447) (`merged`)

## Summary & Notes

**Upstream title:** rakoczi1644: key.tsv checked against the codebook facsimile, blind transcription, two corrections proposed

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This works on the two gaps of rakoczi1644 that were marked workable because the sources could not be reached.

- **Codebook compared.** `key.tsv` was checked against the facsimile on Wikimedia Commons. **49 of 50 word codes agree**; 454 is *Defectio*, not *Defectus*, and the reading stays the same. 114 of 120 letter values agree. The other six come from three numbers written wrongly in the surviving copy (26 for 28, 70 for 76, 55 for 15), where `key.tsv` has the corrected values. The letter itself confirms 28 and 76.
- **Blind transcription.** The letter was transcribed from the image before the existing files were opened: **348 of 349 groups and 43 of 48 endings agree** with minimumnz's transcription. Three of the five other endings were weak readings on my side.
- **Two corrections proposed.** In L21 the ending over 1220 is *es*, not *ii*: *ordines confoederatos*, "the confederate Estates", in place of [?ordinarios]. In L22 the unnamed first sign is the sign for o.
- **The letter to Axel Oxenstierna is not online.** Riksarkivet lists E 692 as not digitised, and its image collection is empty. That gap needs an order from the archive.
- **Open codes.** 694 as a slip for 649 (*exercitu*) is well supported. For 199 and 1037 there are new conjectures (*moturos*, *nomine*), but a chance fit is likely with so many neighbouring codes, so they stay open. So do 1994, the digit 20 or 50, and *enabsenniawsd*. The D before 1756 is probably the clear *Domino*.

The main transcription, key, reading and `fraction_read` (0.856) are unchanged. If you accept *ordines*, one of the 17 holes closes. The "Remaining gaps" list and `gaps` in `profile.json` still call both items workable; I left them for you to change.

That the blind files came first rests on our own record (their SHA-256 values are in `NOTES.md`). The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

No new reading is claimed; the reading, its translation and `fraction_read` are as they were.

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every doubtful sign is listed with what the image shows (`verification_kubafracek/corrections.tsv`).
- `python docs/_check_profile.py rakoczi1644`: valid, 0 unknown fields.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py rakoczi1644`: same output before and after this change (0.554, "not a reading" label for `reading_f08.md`).
- `verification_kubafracek/compare.py` run twice, same output.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
