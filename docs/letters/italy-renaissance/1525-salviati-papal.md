# Cardinal Giovanni Salviati (second reading & extended values test)
<!-- year: 1525 -->
<!-- read: 91.4% -->

![91.4%](../../../assets/progress/p0914.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3512](https://github.com/dbourdeau/cyphersolver/pull/3512) (`open`)

## Summary & Notes

**Upstream title:** salviati1525: second reading of seven pages, 14 corrections, test of the extended values

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

The notes for `salviati1525` name a second reading of the shapes of the other pages as the next step. Only f. 56r had one. This does the other seven pages (ff. 54r-55v, 56v, 57r, 57v) from the Gallica images.

- **2,470 of 2,503 signs agree (98.7 %).** The 31 places that differ were looked at again on the image. The first transcription is right in **11**, the second in **14**, 2 are the same unknown sign, 4 stay open.
- **Four probable words become sure:** *Desidera* and *sospetti* (a missed dot over the 3), *d'epso* and *n'è*. 49 stay probable and *disporre* is weaker. In 15 of the 54 the signs are clear, so the slip is the writer's.
- **Small changes in the reading:** *discorso* for *discorse*, *da Reggio* for *di Reggio*, *sigillata* for *sagillata*. Two words counted as sure (*possessione*, *diudicata*) lose a sign.
- **The values set by grid or context were tested** against every other value of the same length, in all their places. At rank 1: 5 of 13 grid values and 10 of 19 context values, against 40 of 46 of George Lasry's sure values. Eight rare signs, among them `lr` ba, `mx` bb and `s2` pp, get no support. The values were chosen on these same pages, so this is a test of consistency only.
- The first run of that test was unfair to longer values. The rule was changed after seeing it; both runs are kept and `NOTES.md` says what changed.
- The seven code signs KK.1, KK.6, PP.10, SS.2, SS.3, GG.3 and VV.13 stay open.

The main files and `fraction_read` are unchanged. With these changes the strict count would be 876 of 956 in place of 874; that is left to you.

The second reading was hashed before the first transcription was opened. That rests on our own record (its SHA-256 is in `NOTES.md`). George Lasry's key picture, with his values, had been seen before. The second look at the 31 places was not blind. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

No new reading is claimed; this checks an existing one.

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every doubtful sign is listed with what the scan shows (`corrections.tsv`, `probable_words.tsv`).
- [x] `_check_profile.py salviati1525`: valid. `_check_reading.py salviati1525`: `reading_it.md` readable, 0.812, as before.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
