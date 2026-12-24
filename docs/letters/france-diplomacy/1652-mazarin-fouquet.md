# Mazarin–Fouquet correspondence (independent transcription & Chéruel test)
<!-- year: 1652 -->
<!-- read: 92.3% -->

![92.3%](../../../assets/progress/p0923.svg)

- **Group / Grupa:** France & Early Modern Diplomacy (1559–1737) (*Francja i dyplomacja wczesnonowożytna (1559–1737)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#3451](https://github.com/dbourdeau/cyphersolver/pull/3451) (`merged`)

## Summary & Notes

**Upstream title:** mazfouquet1652: independent transcription, and the table tested on six more leaves against Chéruel's print

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->

_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

### What this adds

An image check of the Mazarin-Fouquet target (BnF Français 23202), and a larger test of its table on other leaves of the volume in the same cipher. It builds on Brice Dudout's transcription and table and on S. Tomokiyo's published table.

**The letters already in the target**

- Signs were transcribed from the images before the target's files were opened (except the key's sign column). 127 of 129 signs agree on the bare runs of f. 23, and 351 of 363 on ff. 26r-27r. No word changes.
- `key.tsv`, unchanged, on the old glosses of ff. 27v-28r: 0.958 on the 8 fully covered runs (68 letters; best of 1000 permuted tables 0.485), 0.582 on all 21 runs with missing signs as errors.
- One more bare run deciphered, f. 28r: "Madame la princesse palatine".
- f. 23v: by the target's own count 49 of 52 words are now sure (94.2%).
- Address leaf, a proposal only: ten groups fit "abbé Fouquet" with the values in alphabetical order. The fit was found after seeing the numbers.

**Ff. 34v-35r, 50r-52r, 63r-v (2,139 signs, no old decipherment)**

- **No new letter text.** All four letters turned out to be printed by Chéruel (*Lettres de Mazarin* V, nos. XXVIII, XXXVII, XXXVIII, CLXXIV; *Mémoires sur Fouquet* I, p. 208-210). The signs were transcribed and hashed before the print was looked for. The letters were read in the print only after our reading was hashed, with one leak: a keyword search of vol. V had shown about forty single lines, two of them from the letter of ff. 50r-52r. They bear on f. 50r l. 15 (*distribution*, *canaille*) and on the values 64 = bu and 72 = di (`NOTES.md`, Order of work).
- The unchanged `key.tsv` has a value for 92.7% of the signs. Of 946 cipher words, 736 (77.8%) needed no guessed value, 124 use a value guessed from context that fits two or more places, 44 are probable and 42 were left unread.
- Against the print, 937 of 971 words agree (the script splits elided words). The other 34 are differences of wording, word division, titles or numerals; one of them is a sign that is off.
- Control: log-probability per letter -2.316 for `key.tsv`, best of 1000 permuted tables -2.519.
- 13 values come from the print, not from us, and are listed separately (`print_values.tsv`). `key.tsv` is not changed.
- Still open: 17 signs in seven places have no counterpart in the print. They may be padding.

New files are in `verification_kubafracek/`, with the full text and an English translation. The main files and `fraction_read` are unchanged. `NOTES.md` has two dated sections, and `profile.json` two `verification` entries and a credit.

That our transcription and reading came first rests on our own record. The clear passages around the cipher were visible, and a language model may have met Chéruel's text in training. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it.

### Reading checklist

- [x] Checked against the images; the tools used (AI included) are named in `NOTES.md`.
- [x] Guessed values, values from the print and unread signs are listed apart from the table's own values.
- [x] Earlier decipherments and prints are cited; nothing in print is called new.
- `python docs/_check_profile.py mazfouquet1652`: valid, 1 unknown field, as before.
- `python docs/_check_terms.py`: 0 hits on the page, `NOTES.md`, `profile.json`, the translation and `print_values.tsv`.
- `python docs/_check_reading.py mazfouquet1652`: `f23_reading.txt` readable (0.875); it labels the two run tables "not a reading".
- `compare.py`, `read_f34-63.py` and `print_check.py` give the same output on a second run.
- `python docs/_validate.py mazfouquet1652` could not be run here: its corpus download stops on a certificate error. `validation.tsv` is unchanged.

### How to credit you

KubaFracek, role verification.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
