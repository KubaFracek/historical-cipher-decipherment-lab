# Kurtz diplomatic cipher (second separately enciphered copy of 18 Mar 1624)
<!-- year: 1623 -->
<!-- read: 95.8% -->

![95.8%](../../../assets/progress/p0958.svg)

- **Group / Grupa:** Germany, Alchemy & Central Europe (1586–1824) (*Niemcy, alchemia i Europa Środkowa (1586–1824)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3439](https://github.com/dbourdeau/cyphersolver/pull/3439) (`merged`)

## Summary & Notes

**Upstream title:** kurtz1623: a second, separately enciphered copy of the letter of 18 March 1624

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

A second copy of Kurtz's letter of 18 March 1624, sent against `targets/kurtz1623` as asked in #2855.

- `o:kuse.l.hbg.16240318.b` (fol. 112r-113v) is the same letter **enciphered anew**. All three passages are transcribed (1,351 signs), and passages 2 and 3 of the first copy (fol. 115r, 275 signs), which Andreas Jäger noted but did not transcribe.
- **A test of his key, unchanged:** passage 1 of the two copies decodes to the same letters at 0.990 against his transcription x (0.989 against y), although the second copy uses another sign for the same letter in 26% of the places where there is a choice. 100 shuffled keys give at most 0.813.
- **It settles open points in `lesefassung_16240318.md`:** *gelaistet*, not *gelaist* (the second copy writes 4 2 4, so the 2 5 of the first is e t, not the null 25); *imme* and *brichten* are slips for *ihme* and *berichten*; *gnal* with the bar stands in both copies, so it is an abbreviation.
- 72 written as one sign is q (*qualificirten*); the key has no q yet.

**No new text is claimed.** Jäger read passage 1, the edition prints a decipherment of the time, and passages 2 and 3 have one between the lines. His files, the counts and `fraction_read` are unchanged.

The first transcription was made with the key and the decipherments known. A second reading from the images, without them, gave 1,406 of 1,627 signs the same; most differences are its naming of three shapes, and the rest were looked at on the image. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No person has checked the signs.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Doubtful words are marked in `reading_16240318b.md` and listed in `NOTES.md`; differences between the copies are in `variants.tsv`.
- `python docs/_check_profile.py kurtz1623`: valid, the same 2 unknown fields.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py kurtz1623` runs; it reads only the existing files, which are unchanged.
- `compare.py` writes `result.txt`.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
