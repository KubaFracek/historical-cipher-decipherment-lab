# René de Lucinge ff. 134r & 139r-v (second transcription & reading)
<!-- year: 1588 -->
<!-- read: 93% -->

![93%](../../../assets/progress/p0930.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3517](https://github.com/dbourdeau/cyphersolver/pull/3517) (`open`)

## Summary & Notes

**Upstream title:** lucinge1588: ff. 134r and 139r-139v transcribed a second time, divided into words and read with George Lasry's key

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

Two whole letters from the open range ff. 126r-139v of BnF Italien 2242, both "decoded, not read" before: **f. 134r** (Paris, 16 August 1588) and **ff. 139r-139v** (no date; written after the deaths of the Duke and the Cardinal of Guise in December 1588). The second letter was done by a transcriber who had not seen the decoded text of its pages.

### f. 134r
One whole letter from the open range ff. 126r-139v of BnF Italien 2242: f. 134r, Paris, 16 August 1588. It was "decoded, not read".

- **Second transcription:** made from the BnF image before the first one was opened. 1,232 signs each, 54 differences, **agreement 0.956**. 12 differences are only sign names. In the 38 that change a letter, the image supports the second copy (about 15 places checked at three times the size, the rest on full-size crops). One sign at a torn edge stays open and one beside a tear is doubtful.
- **Reading:** George Lasry's key is unchanged. Of 251 cipher words, **242 are sure and 3 probable**, 6 are the number 93, and none is unread. A script checks that the words spell the decoded letters. An English translation is included.
- **Content:** an abbé who promises "de si rares secrets" and the sieur de Beaujeu want to go to the Duke, and Lucinge cannot hold them much longer without an answer.
- **93 = V. A. (Vostre Altesse), proposed.** It is the person written to, the words that refer to it are feminine (*la rendront merveilleusement contente*), and the clear text has "a V. A.". S. A. would fit the grammar too. `key.tsv` is unchanged.
- **The null marks a stop.** On this page the null and a bold B (not in the key table) stand only between clauses, in 9 of 9 places. On the other 19 pages an opening word such as *et*, *car* or *mais* follows 39% of these marks, against 6% at random places. The word list was made after looking, so this is a description and not a blind test.
- **Control:** words of four letters or more from Lasry's own pages cover 0.531 of the letters with his key, and at most 0.030 with 1,000 shuffled keys.

**Not established (f. 134r)**

- Whether the letter is in print. Supple's edition (*Lettres de 1588*, Droz, 2006) may well contain it; only the publisher's sample was seen, without the letters.
- Of the other 19 pages, only 139r-139v are read here (below); 14 have no second transcription.

The earlier files, `fraction_read` and the state of the target are unchanged. The new files are in `verification_kubafracek/`. `NOTES.md` has a dated section, and `profile.json` has three entries and a credit.

That the blind file came first rests on our own record (its SHA-256 is in `NOTES.md`). The transcriber had seen the key table, so the copy is independent of the first transcription, not of the key. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### ff. 139r-139v

- **Extent** from the clear text on the images: opens with "Monseigneur" on 139r, closes with the subscription and signature on 139v.
- **Second transcription** made from the BnF images before the first one was opened (SHA-256 in `NOTES.md`; the order rests on our own step log). **Agreement 0.929 (139r, 1,769 signs) and 0.915 (139v, 528 signs): below the 0.95 of the protocol.** Leaving out the 38 differences that are only names, it is 0.948 and 0.922.
- **Settled on the image.** The second copy was right in 43 places, which are changed in `transcription_139r_v2.txt` and `transcription_139v_v2.txt`. The first copy was right in 58, mostly signs the second copy misnamed (script n as C2, bold null D as S1). 31 places stay open, 12 of them the round loop on a stem: the first copy calls it Q1, and the first copy is kept. Every difference is listed in `differences_139r.tsv` and `differences_139v.tsv`.
- **Reading** with George Lasry's key unchanged. A script (`check_letters.py`) checks that the words spell the decoded letters. Of 546 cipher words, **475 are sure, 32 probable and 12 unread**, and 27 are code numbers. An English translation is included.
- **Content.** News of the killings at Blois: the cardinal strangled, 37 and 38 locked up, the Archbishop of Lyon in prison, Brissac and Bois-Dauphin set free. Lucinge weighs what Orléans, Paris and 43 will do. 25 is the king: he has Melun, Charenton and Mantes seized and means to starve Paris. The Cardinal of Bourbon is said to be dying. Lucinge writes that he is of no further use in Paris.
- **93 = V. A.** fits 5 of its 6 places. But on 139r line 17, both copies have "et 93 se pourroit joindre a 93", which names two different parties. That speaks against 93 always meaning V. A., unless one number is a slip of the writer. Left open; `key.tsv` is unchanged.

**Not established (ff. 139r-139v)**

- Agreement below 0.95 on both pages, so some signs of the v2 files may still be wrong. Most probable words have one decoded letter that does not fit.
- No printed edition was searched for this letter.
- The nine-page letter ff. 126r-130r and the letter from f. 135r are not done.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every sign difference is listed with what the image shows (`differences.tsv`, `differences_139r.tsv`, `differences_139v.tsv`).
- [x] Unsure words are marked in `reading_134r.txt` and `reading_139r-139v.txt`, and the counts come from those files (`check_reading.py`, `check_letters.py`).
- `python docs/_check_profile.py lucinge1588`: valid, 5 unknown fields, as before.
- `python docs/_check_reading.py lucinge1588`: same output as before.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- The scripts were run twice, same output.

### How to credit you

KubaFracek, role verification. The key is George Lasry's and the first transcriptions are Brice Dudout's.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
