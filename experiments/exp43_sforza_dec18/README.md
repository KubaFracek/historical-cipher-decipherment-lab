# EXP43 · Four preliminary readings and a correction to Brandolini

18 December 2026 · Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 and 1598. Local research by an AI assistant (OpenAI Codex) for Jakub Frąckiewicz. No human or blind second reader has verified the signs. Submitted for review on 18 December 2026 in [#2687](https://github.com/dbourdeau/cyphersolver/issues/2687), [#2688](https://github.com/dbourdeau/cyphersolver/issues/2688) and [#2689](https://github.com/dbourdeau/cyphersolver/issues/2689).

## Po polsku

Najwięcej udało się odczytać z dwóch listów o rokowaniach. W R5420 Lorenzo obawia się, że opuszczeni sojusznicy z Romanii przejdą na stronę Wenecji. W R5466 Pietro Cara prosi o rozmowę na osobności w sprawie ochrony państwa. Każdy z tych listów ma własny klucz. Krótsze fragmenty R5551 i R5561 można czytać wspólnym kluczem. W R5505 proponuję zmianę jednego znaku w opublikowanej transkrypcji. R5441 pozostaje otwarty.

| Rekord | Wynik | Materiał do oceny |
| --- | --- | --- |
| [R5420](https://de-crypt.org/decrypt-web/RecordsView/5420) | 14 wierszy, częściowy odczyt, prawdopodobne nazwiska posłów | [Tekst i przekład](R5420.md) |
| [R5466](https://de-crypt.org/decrypt-web/RecordsView/5466) | 10 wierszy, częściowy odczyt z lukami głównie w środkowej części | [Tekst i przekład](R5466.md) |
| [R5551](https://de-crypt.org/decrypt-web/RecordsView/5551) i [R5561](https://de-crypt.org/decrypt-web/RecordsView/5561) | Wspólne wartości znaków, czytelne fragmenty. R5551 ma ubytki przy prawej krawędzi | [Porównanie](H.md) |
| [R5505](https://de-crypt.org/decrypt-web/RecordsView/5505) | Strona 2, wiersz 1, znak 32. Propozycja odczytu „Iacomo da Cesena” | [Weryfikacja](R5505.md) |
| [R5441](https://de-crypt.org/decrypt-web/RecordsView/5441) | 10 roboczych wierszy z wcześniejszej sesji, bez spójnego odczytu | [Dane robocze](R5441.txt) |

## How to check

Run `python -X utf8 experiments/exp43_sforza_dec18/run.py` from the lab root. [The recorded run](replay.txt) contains the unedited output, line references, scores and source hashes. The local PDFs are optional for replay. Images are excluded. Compare each reading with the original DECODE record before relying on it.

Each numeric file holds the proposed sign rows. Labels describe shapes or working classes, not Unicode equivalents. A slash surrounded by spaces is a tentative word break. A double slash is a sign. A question mark is unresolved, an ellipsis a lost or uncertain passage, braces a visible insertion outside the substitution. Normalized readings below group clauses, expand spellings and mark conjectures. They are separate from the mechanical output. No read percentage is claimed. Word counts would be misleading where long gaps have unknown extent.

### Evidence and limits

- [Catalogue 2400](https://cyphersolver.com/solve/2400.html). The category groups similar hands. We got different mappings for R5420 and R5466. R5441 resisted both. For R5420 I transcribed the page, then used the lab's local four-letter simulated annealer, keeping tentative spaces as a fixed symbol (12 starts of 65,000 moves each with Latin and Italian corpora). Italian and Latin searches gave overlapping Italian fragments. I disambiguated many shapes by syntax and context. Compare [first pass](R5420_first_pass.txt) with [revised labels](R5420.txt). The [key](key_5420.json) is a working interpretation, not a fully determined graphic alphabet. For R5466 I reused the prior lab transcription and trial key in scratch/e42, checked the scan and resolved compounds by sense. The original source of that earlier key has not been independently established.
- [Catalogue 2635](https://cyphersolver.com/solve/2635.html). I transcribed both hands and tried R5551 alone, then the joint stream. Combining 3 + o, m + l and k + z and using the Italian four-letter model on the combined text produced intelligible passages. The same [mapping](key_H.json) applies to both revised sets of labels. [Earlier separation](H_first_pass.txt) is retained, rows 11–15 correspond to R5561 rows 2–6. Segmentation and several values were set from sense with both letters visible. This is not a prediction on unseen material.
- R5441. The earlier ASCII transcription from scratch/e42 was compared with the image as a working aid. It is not a complete diplomatic transcription. Vertical bars separate runs. Treating every glyph as one letter, reversing the sequence, omitting the frequent o/u/i/h/t group, and allowing individual nulls did not produce sustained Italian or Latin. For example fo occurs 13 times and pu 11 times. Check whether such recurring groups serve as single signs. The word “secretamente” is already visible in clear. Do not reuse the R5420 or R5466 key here.
- R5505. The comparison uses the published transcription and key, not an independent solution. No claim is made for the rest of the two-page letter. See the [one-sign change](R5505.tsv).

### What the control measures

For each of four readings the program counts adjacent single-letter outputs within a line and computes mean log conditional letter-pair probability in eight earlier local Sforza editions, with add-one smoothing. It compares with 500 permutations of the same single-letter values, keeping the sequence of labels fixed. A larger score means more plausible pairs. This only tests the fitted labels against random assignments. Some labels were chosen from context, the editions are related to the solver material and no scan was held out. Neither an identity, a date, an editorial correction nor a solution category follows from this control. The local search corpora and scratch utilities are not bundled. The script replays and evaluates the readings, not the original search.
