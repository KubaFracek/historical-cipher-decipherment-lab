# A second transcription for three Bologna letters (R5528, R5579, R5488) · EXP40

**What this is.** Our readings of R5528, R5579 and R5488 (EXP23–EXP25; CypherSolver `nicolobologna1472`) rest on one reader's sign lists. CypherSolver keeps them at *read in part* for that reason: one reader, no second transcription, signs not compared with the images. A second transcription of the same three pages already exists: prabal-rje transcribed the DECODE images earlier, with his own labels, for his public decodes (his PR 825 on CypherSolver). His transcription was made before ours and does not depend on it. Ours was made while his decodes were public, so the comparison tests our sign lists against an independent reader, but it is not a blind test of ours.

**Method.** [`run.py`](../experiments/exp40_sforza_second_check/run.py) aligns his labels with ours row by row. Where a pair of labels (his, ours) recurs, it is the same sign under two names. Each remaining place falls into one of four kinds:

- **same letter under another label**: he gave a sign a second label with the same value;
- **class**: he used one label for a shape that we split into two signs with different values;
- **other**: one sign stands against another;
- **one-sided**: a sign that only one of us wrote.

His files are not stored here. To run the comparison, pass `--theirs` the folder that holds them.

| Page | Our signs | His signs | Same sign | Same letter, other label | Class (he merged, we split) | Other | One-sided places |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R5528 p. 1 | 784 | 786 | 730 | 0 | 28 | 15 | 8 |
| R5579 p. 1 | 1,280 | 1,287 | 1,191 | 8 | 53 | 12 | 15 |
| R5579 p. 2 | 530 | 540 | 484 | 0 | 18 | 12 | 10 |
| R5488 p. 1 | 1,341 | 1,337 | 1,182 | 19 | 93 | 28 | 21 |

Most of the "other" places are his labels without a value (for example R5528's AR, AW, AJ and AX): the shape is the same and only the name differs. The real differences fall into a few classes:

- **The closed loop with a middle stem**: the second sign of the A column on the key sheet R5347 (A2 = *a*). He folds it into the q-shaped r. Seen on the images, the two signs are different: r is a q with the stem at the right of an open bowl.
- **The m with a long stroke to the right**, and the **g with a joined cross**: both are on the sheet's line of nulls (*Nichil importantes*). He reads them as *e* and as *i t*. That gives *lettetere* and *metittere* where we read *lettere* and *mettere*.
- **The circle with its bar to the left** (*e*) against the bar to the right (*d*). He uses one label for both in R5579.
- In R5488, the **curved x** (*che*) against the plain x (*s*), and the **I⊢ with a bar in front** (*v*) against the plain I⊢ (*f*). Both pairs differ on the image (R5488 rows 1 and 2: *fu qui*, *la risposta che*).

## R5528: the differences looked at on the image

Each isolated place where the two transcriptions differ in R5528 was looked at on the DECODE image (rows cut out and enlarged, no overlay). So were the null classes in every row where they stand, and the closed loop against r in rows 2, 12 and 17 (it occurs 19 times). The verdicts are in [`adjudication_r5528.tsv`](../experiments/exp40_sforza_second_check/adjudication_r5528.tsv). In every place looked at, the image supports our sign. Three things are new:

- Row 11 has a sign the writer struck through, between *ro* and *mpa*. He wrote it as `?`; it is not part of the text, and our list rightly leaves it out.
- Row 10 begins at the edge of a stain. The first sign is a plain m (*et ha replicato*). He left it unread.
- Row 1 has a plain **3** after *d* in *de 18 d? questo*. It is open in both transcriptions. On the key sheet, z is a 3 with a looped tail, and a bare 3 is the name sign for *El S. darimino*, which makes no sense here. We read the word as *de* by sense, and the sign stays open.

So in R5528, 730 of our 784 signs are the same sign in an independent reader's list. The places where the lists differ were checked on the image, the closed-loop class on a sample, and the image supports our sign each time. One sign is open, and the word it sits in, *de*, is read by sense. Every word of the letter reads as Italian sense.

## R5579: every difference looked at on the image

On both pages of R5579, every place where his sign stands against ours, every place he left open, and samples of each class were looked at on the image ([`adjudication_r5579.tsv`](../experiments/exp40_sforza_second_check/adjudication_r5579.tsv)). All support our reading. Two places rest on sense: in page 1 row 33, *compositione*, the h and the cross are written in one movement; in row 20 the o of *condictione* is under an ink blot. The check also found two letters that the writer added above the line, the *u* of *augumento* (p. 1, row 20) and the *e* of *mezo* (p. 2, row 3). His list leaves both out. It also found a sign that the writer struck through inside *denar* (p. 1, row 30).

## R5488: every difference looked at on the image

Every place where his sign stands against ours, every place only one of us has a sign, and samples of each class were looked at on the image ([`adjudication_r5488.tsv`](../experiments/exp40_sforza_second_check/adjudication_r5488.tsv)). Seven of the places are labels he used once and left without a value; they pair one to one with ours. All the others support our reading. Eight rest on sense rather than on the shape alone: in *refredato* (row 13) the d is cramped and crossed by a fold line; in *mini* (row 20) the i is blotted; in *fare* (row 18) the m sits under the descenders of the row above; in *-to da* (row 22) a small pen stroke after the cross is taken as no sign; the barred n of *havesse* (row 22) is a null, which read as e would give *havesese* (the 12 places of the barred m, a null of the same line, are the same case); in *have* (row 2), *possa chome io* (row 24) and *abandonera* (row 29) the shapes are clear but his labels mix several of our signs, so the word decides. Two consistent differences come from the key: he reads ⊢ as t in *bona* and *bonifatio* (rows 8 and 20), where the key sheet R5347 gives b, and he reads the closed loop with a middle stem as r in 39 places.

## Credits

prabal-rje: the independent transcription and the first decodes of the three pages. DECODE (records R5347, R5488, R5528, R5579) and the Archivio di Stato di Milano, Carteggio Sforzesco, cart. 1598: the images. No image is stored here.

---

## Po polsku (skrót)

Nasze odczyty R5528, R5579 i R5488 opierały się na transkrypcji jednego czytelnika. Dlatego CypherSolver trzyma je w stanie *read in part*. Porównaliśmy je znak po znaku z wcześniejszą, niezależną transkrypcją prabal-rje. Ten sam znak w 88–93% miejsc. Prawie wszystkie różnice to kilka klas znaków, które on łączy, a my rozdzielamy: zamknięta pętla z nóżką w środku (a) i q (r), m z długą kreską (null) i zwykłe m (e), g ze złączonym krzyżykiem (null). W R5528 obejrzeliśmy na skanie każdą pojedynczą różnicę i próbki klas; wszędzie skan potwierdza nasz znak. Otwarty zostaje jeden znak, „3” w *d[e] questo*. W R5579 obejrzeliśmy wszystkie różnice i wszystkie miejsca, których on nie odczytał: skan potwierdza nasz odczyt, dwa miejsca czytamy z sensu. W R5488 też obejrzeliśmy wszystkie różnice i miejsca jednostronne: skan potwierdza nasz odczyt, osiem miejsc opiera się na sensie (zatarte lub ciasne znaki i nulle).
