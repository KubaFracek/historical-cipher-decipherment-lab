# Brulart de Sillery to Nevers (BnF fr. 3983-3984, Nevers key no. 40)
<!-- year: 1593 -->
<!-- read: 88.9% -->

![88.9%](../../../assets/progress/p0889.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3520](https://github.com/dbourdeau/cyphersolver/pull/3520) (`open`)

## Summary & Notes

**Upstream title:** brulart1593 (new): Brulart de Sillery to Nevers, March and July 1593 (BnF fr. 3983 f. 196, fr. 3984 f. 198), read with Nevers key no. 40

### What this adds

A new folder, `targets/brulart1593/`, with two letters from Nicolas Brulart de Sillery, the King's ambassador to the Swiss, to the Duke of Nevers, and the key sheet they use (Nevers key no. 40, BnF Français 3995 f. 75r).

**This is not a first break.** The key is a sheet of 1591. Satoshi Tomokiyo paired it with the letters on Cryptiana and printed a value for each sign of the July cipher. He gave no running text or translation.

New here:

- Full transcription, reading and English translation of both letters. Neither has a decipherment of the time.
- The complete key sheet as a file: 195 entries, transcribed twice.
- In the July letter (f. 198), Sillery hopes soon to send "un regiment de Suisses au Roy, un en Provence et un en Daulphiné", and asks Nevers to make use of "leur passage".
- Two differences from Tomokiyo's list for f. 198. One sign is 35 (r), not 31 (i), which gives "leur passage". The end of the first line is read xxvi (Roy) instead of xx + 61 (Duke of Mantua, soldiers). The second is probable, not sure.
- The March passage (f. 196), which Tomokiyo decoded with doubt, fits its sentence: Swiss troops are being sought for the Duke of Savoy.

**How much it proves:** the cipher has only 50 signs and 18 words; 16 words are sure and 2 probable. `_validate.py` says "too short". In our control the sheet's key gives 12 of 13 spelled words as French words, and the best of 20,000 shuffled keys gives 6. This supports the pairing, not each value.

The letter f. 198 was transcribed before the key sheet and Tomokiyo's page were opened (hash in `NOTES.md`; the order rests on our own record). Two signs were changed after the key was known. Both are marked and explained. f. 196 was not blind.

Still open: the two probable words, and whether the letters are printed in the *Mémoires de Nevers* (1665), which was not paged through. There is no catalogue number; `held.json` of the 21 December hunt lists f. 198 as held because of Tomokiyo's note.

The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it. Images: Gallica (BnF), linked, not stored.

### Reading checklist

- [x] Plaintext as coherent sentences, holes and probable words marked in place.
- [x] English translation with the same marks.
- [x] Decryption against the transcription, both in `outcome.texts`; key in `outcome.key_file`.
- [x] The decryption is the unedited output of the key; the one supplied letter (regimen[t]) is marked.
- [x] `python docs/_check_reading.py brulart1593`:

```
target: clean share 0.897, worst f198 0.889, shapes {'reading': 2}, translated 2/2
```

- [x] Read against the images; tools (AI included) named in `NOTES.md`.
- [x] Doubtful signs listed in `## Transcription doubts`.
- `python docs/_check_profile.py brulart1593`: valid, 0 unknown fields.
- `python docs/_check_terms.py` on the changed files: 0 hits.
- `decode.py --check`: same output.

Both texts are entered as "read" under the short-text rule (July: 2 holes in 15 cipher words). `reading_review` is left to the reviewer.

### How to credit you

KubaFracek, roles solution and transcription. Satoshi Tomokiyo is credited with the prior solution.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
