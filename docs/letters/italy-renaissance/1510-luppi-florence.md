# Luppi cipher dispatch (full transcription & VI/82 decode)
<!-- year: 1510 -->
<!-- read: 0% -->

![0%](../../../assets/progress/p0000.svg)

- **Group / Grupa:** Italy & Renaissance Diplomacy (1464–1593) (*Włochy i dyplomacja renesansowa (1464–1593)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** [dbourdeau/cyphersolver#2990](https://github.com/dbourdeau/cyphersolver/pull/2990) (`merged`)

## Summary & Notes

**Upstream title:** luppi1510: full-letter transcription and deterministic VI/82 decode (#2520)

Full-letter transcription of BNCF Carte Machiavelli I/3 (32 cipher lines on c. 1r, 8 cipher lines on c. 1v, clear opening `Car.me`, clear date line `valete Ex florentie die xiiij 1510`, and 8-sign cipher signature; 1,769 tokens, frozen SHA-256 `014f9a5ccca8d0533478e50e999568f8a3548823f348e61d5cd0f09273f219cb`) and unedited deterministic `VI/82` decode (`key.tsv` + `decode.py` → `decryption_blind.txt`).

Transcribed with AI assistance (`Grok Build`) without consulting the print, on our own record, after earlier work with the print on 131 groups in issue `#2520` (`OpenAI Codex`). No person has checked the full transcription or decode against the images. `fraction_read` remains `0` (`class: "not read"`, `state: "decoded, not read"`); `0.993` (`1,757/1,769`) is the share of signs that have a key value, not the share read.

**Maintainers' test (review of PR #2990):** comparing `decryption_blind.txt` with Fachard doc. 269, 49% of its letters fall in matching runs of four or more, against 6% at most for other passages of the same volume—confirming that the signs and the `VI/82` key decode this letter, though too noisily to read without the print.
