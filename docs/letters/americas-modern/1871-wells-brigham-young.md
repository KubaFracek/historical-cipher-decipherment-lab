# Daniel H. Wells to Brigham Young (ciphertext-only break, Sister Grover)
<!-- year: 1871 -->
<!-- read: 87% -->

![87%](../../../assets/progress/p0870.svg)

- **Group / Grupa:** Americas & Modern Ciphers (1871–1944) (*Ameryki i szyfry nowożytne/XX w. (1871–1944)*)
- **Type / Typ:** Ciphertext-only break (*Złamanie bez klucza (ciphertext-only)*)
- **Upstream PR(s):** CypherSolver catalogue `#11890` · [dbourdeau/cyphersolver#3532](https://github.com/dbourdeau/cyphersolver/pull/3532) (`open`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/americas-modern/wells1871/`](../../../cyphersolver_targets/americas-modern/wells1871/)

## Summary & Notes

**Upstream title:** wells1871 (cat. 11890): ciphertext-only break of Daniel H. Wells 9 Nov 1871 telegram cipher (10/11 words, Sister Grover sealing)

### Summary

- **Target:** `targets/wells1871/` (catalogue `#11890`)
- **Document:** Daniel H. Wells (Salt Lake City) to Presidents Brigham Young and George A. Smith, pencil telegram draft dated 9 November 1871 — Church History Library, CR 1234 1, box 43 folder 17 ([digital scans](https://catalog.churchofjesuschrist.org/assets/b4359ca5-f567-4396-b3cc-58f311772850/0/0?lang=eng)).
- **Result:** **Ciphertext-only break of the 11-sign core alphabet**, extended by 4 context/name signs (`15` distinct mixed-character signs: `F=a, g=c, R=d, m=e, W=g, o=h, A=i, S=l, U=m, D=n, E=o, H=r, X=s, 9=t, 3=v`). Under strict counting: **10 of 11 enciphered words (`90.9%`)** and **47 of 54 cipher tokens (`87.0%`)** decode verbatim; one 7-token verb (`W9`, raw `tdestrs`, contextually `[desires]`) has scribal anomalies on this hasty pencil draft and is counted honestly as not verbatim (`read in part`).
- **Decoded passage (pages 2–3):**
  > **Sister Grover** wants to be **sealed** to **me**. **She** says this is in accordance with your wishes and counsel. **Her health** being poor, **she** **[desires]** it done before going South, and that it be kept an **entire secret**. What shall I do about it?
- **Independent historical confirmation:** Five days after this telegram (9 November 1871), **Hannah Tupper Grover** (mother of Joel Grover, named four lines earlier in clear on page 2, and wife of Thomas Grover) was sealed to **Daniel H. Wells** in the Endowment House on **14 November 1871**.

### Method & Offline Controls (`targets/wells1871/scripts/control.py`)

All tests run offline against `lang/lexicons/en.json.gz` (29,657 alphabetic English words) on the 7 distinct core dictionary words (`W1 sister`, `W3 sealed`, `W5/W8 she`, `W6 her`, `W7 health`, `W10 entire`, `W11 secret` — 36 unique-word tokens, 11 distinct signs):

1. **Exhaustive zero-crib exact-CSP:** Exactly **1** modern English bijection exists (`sister | sealed | she | her | health | entire | secret`, plus its long-`s` OCR twin `fifter | fealed | fhe | ... | fecret`).
2. **Shuffled-ciphertext CSP null (`1,000` shuffles):** Random permutations of the 36-token multiset partitioned into the same word lengths `[6, 6, 3, 3, 6, 6, 6]` admit any 7-word English bijection **0 / 1,000** times (`p < 0.001`).
3. **Held-out cross-page test:** Fixing the 8 signs recovered from Page 2 (`W1` `sister` + `W3` `sealed`) covers **18/24 tokens (75.0%)** of Page 3's 5 core words and yields **1 unique** completion: `she | her | health | entire | secret`.
4. **Random-key control (`10,000` random 11-letter bijections):**
   - Lexicon word hits: real **7/7** vs null mean `0.1131`, sd `0.3402`, max `2`, **`z = +20.25`** (`0/10,000 >= real`).
   - Word-padded character-bigram log-probability: real `-5.0137` vs null mean `-8.3326`, sd `0.9571`, max `-5.7288`, **`z = +3.47`** (`0/10,000 >= real`).

### Validation

- `python docs/_check_profile.py wells1871`: valid, 0 unknown fields (`reading_review` intentionally omitted for maintainer review).
- `python docs/_check_reading.py wells1871`: clean reading share verified (see local output).
- `python docs/_check_terms.py wells1871`: `0 hit(s)`.
- `python targets/wells1871/scripts/decrypt.py`: `10/11` words (`90.9%`), `47/54` tokens (`87.0%`) verbatim.

### Disclosure

Prepared by `@KubaFracek` with Gemini assistance (visual transcription from Church History Library scans, exhaustive lexicon CSP, offline controls, historical verification, and write-up).
