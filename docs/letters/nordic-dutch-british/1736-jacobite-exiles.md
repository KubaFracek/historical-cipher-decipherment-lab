# Jacobite exiles cipher 1736 (full blind transcription check)
<!-- year: 1736 -->
<!-- read: 97.7% -->

![97.7%](../../../assets/progress/p0977.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Independent blind verification (*Niezależna ślepa weryfikacja*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3437](https://github.com/dbourdeau/cyphersolver/pull/3437) (`merged`)

## Summary & Notes

**Upstream title:** exiles1736: blind check of the whole transcription on the scans; code group 136 is 156

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

This checks prabal's transcription of AGAD 1/338/0/1/1401 against the scans, which the project had not been able to do.

- All 139 cipher rows (pages 1 to 8) were transcribed from the scans before the existing files were opened, then compared by script: **2,843 of 2,844 signs agree**, and 2,661 of 2,673 word divisions.
- The one sign difference is a code group. In p5.22 the scan has **156, not 136**, the same group as in p7.24. The evidence for "Warszawa" (they go "do [156]", and the clear text says they left for Warsaw) therefore belongs to 156. Warsaw, or the court there, also suits p7.24, which was unread. This is proposed from context: two uses, no control possible.
- The value of 142 (Warszawa) now looks less sure. It rests on one place.
- 11 word divisions are corrected and one is left open. No letter of the reading changes.
- A few clear-text words are corrected or confirmed on the scan. "Czehryńska" is proposed for [?Pekrzyńska].
- Still open: the other eight code groups, 675, and the signature.

The main files and `fraction_read` are unchanged. The corrected text is `verification_kubafracek/transcription_v2.txt`, with the reasons in `corrections.tsv`. `NOTES.md` has a dated section and `profile.json` a `verification` entry and credit.

That the blind file came first rests on our own record (its SHA-256 is in `NOTES.md`). The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

No new reading is claimed; the reading, its translation and `fraction_read` are as they were.

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Every doubtful sign is listed with what the scan shows (`corrections.tsv`).
- `python docs/_check_profile.py exiles1736`: valid, 3 unknown fields, as before.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `python docs/_check_reading.py exiles1736` prints its "not a reading" label both before and after this change.
- `compare.py` run twice, same output.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
