# Claes Rålamb second code of 27 Nov 1657 (key rebuilt from period gloss)
<!-- year: 1657 -->
<!-- read: 98.6% -->

![98.6%](../../../assets/progress/p0986.svg)

- **Group / Grupa:** Nordic, Dutch, British & Portuguese Archives (1645–1736) (*Archiwa skandynawskie, niderlandzkie, brytyjskie i portugalskie (1645–1736)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3525](https://github.com/dbourdeau/cyphersolver/pull/3525) (`open`)

## Summary & Notes

**Upstream title:** ralamb1657code2 (new): second code of the Rålamb volume, letter of 27 Nov 1657 read, key rebuilt from the period gloss

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

New folder `targets/ralamb1657code2`: the letter of Clas Rålamb and Gotthard Vellingk to Charles X Gustav, Constantinople, 27 November 1657 (Riksarkivet, SE/RA/2119/2119.1/I/2/2, images 40008933_00049 to _00052, catalogue 2258).

**The reading comes from the decipherment written above the cipher at the time.** New here are the rebuilt key, a transcription of every sign and of the clear text, and an English translation.

- **A different key from `ralamb1657`.** This code has two full alphabets, one of numbers and one of drawn signs, mixed freely. Of the 11 or 12 numbers that both keys value, none has the same value. Hence a separate folder.
- **Key.** Fitted by an automatic alignment on images 50 and 52, frozen by hash, then tested on image 51 (350 signs). It scores 0.930 against the gloss by edit distance. With values shuffled among the signs, the best of 1,000 is 0.231; with the key fitted again on shuffled glosses, the best of 100 is 0.549.
- **Text.** 837 signs, 147 cipher words. 145 follow letter for letter from the key; the other two have one marked letter each.
- **Content.** The envoys have no leave to go. They hold back their answer to Rákóczi and Barcsai until they set out, and will put an earlier date on it. They fear that the Vizier will leave the old maxims of the Porte.

Limits:

- One AI reader made the signs, the gloss and the clear text. The gloss was masked while the signs were copied, but the pages had been seen before at small size, so this was not strictly blind.
- The second pass (291 signs, one difference) was by the same reader.
- The order of the steps rests on our own record.
- Sign 32 (used once) stays open, and one clear word is doubtful.
- Callmer's 1963 edition of Rålamb's diary was not seen.

The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it. The earlier work on this volume is by LcCompany (PR 300).

### Reading checklist (for any document claimed as read, in full or in part)

- [x] The plaintext is given as coherent sentences in Swedish (`reading.md`), with doubtful places marked.
- [x] An English translation (`translation.md`).
- [x] The decryption, line by line against the transcription, both listed in `profile.json`, with `key.tsv` as the key file.
- [x] The decryption is the unedited output of the key; `scripts/check_marks.py` fails on any unmarked change in the reading.
- [x] `python docs/_check_reading.py ralamb1657code2` run; last line:

```
target: clean share 0.116, worst ralamb_1657-11-27 0.116, shapes {'reading': 1}, translated 1/1
```

  This is a low score ("not a reading"). The Swedish word list is of 1800-1920 and does not know spellings such as *wij*, *medh*, *uthi*, *ähr*. Please judge the sentences themselves.

- [x] The reading was checked against the images, and the tools used (AI included) are named in NOTES.md.
- [x] Every doubtful sign is listed in NOTES.md `## Transcription doubts`.
- `python docs/_check_profile.py ralamb1657code2`: valid, 1 unknown field.
- `python docs/_check_terms.py` on the new files: 0 hits.
- `python docs/_validate.py` was not run: the Swedish model could not be downloaded here (certificate error). `validation.tsv` is ready for it.
- Scripts run twice, same output. One line of `FROZEN.sha256` (`fit_key.py`) no longer matches: a crash in a control was fixed after the freeze. The key it writes is unchanged.

### How to credit you

KubaFracek, roles solution and transcription.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
