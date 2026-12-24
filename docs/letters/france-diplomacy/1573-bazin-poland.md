# Bazin cipher letters 1573 (twelve missing lines & //=c recovery)
<!-- year: 1573 -->
<!-- read: 91.2% -->

![91.2%](../../../assets/progress/p0912.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3524](https://github.com/dbourdeau/cyphersolver/pull/3524) (`open`)

## Summary & Notes

**Upstream title:** bazin1573: twelve missing lines found, // read as c, and pp. 191-192 transcribed again

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This checks the transcription of Bazin's letter to Henri d'Anjou (Cracow, September 1573) against the scans. Pages 191 and 192 were transcribed again in full with a separate sign list, then compared by script.

- **Twelve cipher lines are missing from `pp191_198_transcription.txt`**: seven on p. 192, two on p. 193, one each on pp. 194, 195 and 198. They are transcribed in `missing_lines.tsv`. The seven on p. 192 agree with the 1867 print at 307 of 324 letters.
- **`//` (G02) is the letter c, not a null.** With the existing transcription and key on all eight pages, the print has c there at 198 of 251 testable places. Between signs with no slash the figure is 6 of 8,533. `/` (G01) is a null. The old decipherment in the margin of p. 189 agrees: the "number group 723" is *comme* spelled out.
- **The mixed labels split by shape.** For 21 of 23 labels, one letter per shape fits better than any of 10,000 shuffles. For example, G25 covers three signs (l, m, n) and G27 two (u, m).
- **Differences:** 4,063 signs pair as usual and 453 do not. With the print as referee, the new sign is right at 272, the old one at none, and the rest are undecided. In a random 60 looked at again on the image, the new sign stood at 55 and 5 stay open.
- **Unread signs:** 6 of the 20 `?` on p. 192 are read from the shape alone; 14 stay open (fold, one blot).
- **Cover words:** p198.05 has *maia* (Vostre), not *mars*. Missing line 32 of p. 192 has a new open one, *Coram*, where the 1867 edition prints only dots.

Still open: the 82 `?` on pp. 193-198 and a corrected transcription of those pages. The other 366 differences were not looked at a second time on the image.

The main files and `fraction_read` are unchanged: these are proposals for the key and the transcription. Everything is in `verification_kubafracek/`; `NOTES.md` has a dated section and `profile.json` a `verification` entry and credit.

This builds on tttzqw's transcription and key and on dudout's comparison with the print. That the blind files came first rests on our own record (SHA-256 in `NOTES.md`), and a few key remarks had been seen by accident before; they are listed there. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

No new reading is claimed; the reading, its translation and `fraction_read` are as they were.

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every sign still open on p. 192 is listed (`question_marks.tsv`).
- `python docs/_check_profile.py bazin1573`: valid, 0 unknown fields, as before.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py bazin1573`: same output as before; it prints "not a reading" for pp. 191-198 both times.
- `python docs/_validate.py bazin1573`: pass, same figures as recorded in `profile.json`.
- All scripts run twice, same output.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
