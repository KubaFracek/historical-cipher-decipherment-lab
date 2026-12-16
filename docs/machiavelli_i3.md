# A disputed sign in a dispatch to Machiavelli

**BNCF, Autografi Palatini, Carte Machiavelli I/3 · Former CypherSolver 1549 · Partial check**

The earlier catalogue date of 14 July is unreliable. The manuscript supplies the day and year. The edition places the letter on **[14 August] 1510**. [The project notes](https://github.com/dbourdeau/cyphersolver/blob/main/targets/luppi1510/NOTES.md) explain the withdrawal of this entry and the proposed attribution to Giovanni da Poppi. Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), doc. 269, pp. 490–492, already gives the letter. The [apparatus on p. 492](https://portalemachiavelli.it/wp-content/uploads/2024/10/Legazioni-Scritti-di-governo_Tomo-6.pdf#page=501) explicitly leaves two alternatives open in §19. The question here is whether the ink distinguishes them.

**Result.** The signature gives *Luppius tuus* with our earlier values for all eight signs. The reading *poterlo* in §19 makes better sense in context. The faint mark alone does not reliably distinguish *lo* from *più*. Our transcription was made with knowledge of the edition. We make no claim of discovery or blind recovery.

## Witnesses

- [I/3 1r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003854400&azione=showImg) and [1v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003854401&azione=showImg). The digitized [2r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003854402&azione=showImg) and [2v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003854403&azione=showImg) give no second copy of this clause. The second verso carries the address. We could not compare the separate copy mentioned by Fachard at p. 490.
- [VI/82 2r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858592&azione=showImg) and [3v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858595&azione=showImg). Both the writing and the reading tables distinguish an m with a raised circle (*lo*) from one with a raised s (*più*). Compare the m row of the reading table and the L and Dictioni series of the writing table.
- [EXP19 local values and witnesses](exp19_edition.md#key) and the [VI/82 comparison](cyphersolver_submission_machiavelli_1510.md#separate-comparison-with-vi82). The experiment leaves the earlier key unchanged. Separate labels `ccFo` (two open c strokes, *fo*), `zz` (zigzag, *pu*), `mS` (*più*) and `four` (*go*) follow VI/82. The connected form in *fi* retains the local label `cc`. The unresolved `m?` always returns both candidates.

Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro

## Transcription and direct output

The first three lines below are continuous across the turn of the leaf. The signature is a separate sample below the date. Each pair gives sign labels followed by output. The 131 groups cover an excerpt and a signature. The rest of the dispatch is outside the test.

**recto penultimate · 43 groups**

```text
p1 g phi i0 e c2 40 r theta y phi G d s 24 theta 20 m0 p2 d sl IX r m4 Gamma dollar q p0 loop n tt r0 r e O A c m4 r a0 e ccFo c
vienequelducaarimanereinpericololuiconciatiglionisitrovaallabastiadelfos
```

**recto last · 38 groups**

```text
hash C J r Gamma 30 m0 m0 20 zz G ccFo 8 b0 box w bar b0 8 m? Lplus ccFo 8 m4 cc 40 G mS box ss J q phi 8h e X4 s b0
satogiagnololocopureforteedapoter{lo/piu}ancorafortificarepiueragionevolmente
```

**verso first part · 42 groups**

```text
p1 q0 t1 8 G longB q 30 bar b0 G r c 24 z bb G d e cc phi a0 e m0 r arch dd s 30 O ccFo 8 b0 eq0 r aa p2 four loop 24 8 tail
vidoverrebbonopotereaspectareilfinedelloautunnolafortezadilugosiperse
```

**verso signature · 8 groups**

```text
p2 wide3 shortPhi arch c dd arch c
luppiustuus
```

### Reading

Spelling follows the direct output. Word division, punctuation and accents are supplied. The opening is mid-sentence. The marked passage gives one possible interpretation.

**IT** … viene quel Duca a rimanere in pericolo. Lui con Ciatiglioni si trova alla Bastia del Fossato Giagnolo, loco pure forte e da [?poterlo] ancora fortificare più, e ragionevolmente vi doverrebbono potere aspectare il fine dello autunno. La forteza di Lugo si perse. […] Luppius tuus.

**EN** … the duke thus finds himself in danger. He and Ciatiglioni are at the Bastia del Fossato Giagnolo, a strong position which [?can] be fortified still further. They should reasonably be able to wait there until the end of autumn. The fortress of Lugo was lost. […] Yours, Luppius.

**PL** … książę znajduje się więc w niebezpieczeństwie. Wraz z Ciatiglionim przebywa w Bastia del Fossato Giagnolo, miejscu obronnym, które [?można] jeszcze bardziej umocnić. Zapewne zdołają tam doczekać końca jesieni. Twierdza Lugo została utracona. […] Twój Luppius.

The typographic ellipsis before the signature separates samples. The second alternative, *poter più*, repeats the comparative already encoded after *fortificare*. Repetition is possible. The raw ending *-bbono* differs from the edition’s *-bbeno*. The word *Fossato* is split between the last two rows of the recto. The transcription of the compressed strokes there, in *trova* and at the right margin remains provisional.

## What the ink supports

On the last cipher line of 1r, the signs immediately before the damaged group give *po + te + r*. To the right, L+ gives *ancora*. The disputed raised stroke occupies x = 546–557 and y = 1143–1157 in the 937 × 1232 viewer image, from the top left. The two nearby *lo* examples belong to the end of *Giagnolo* and the beginning of *loco*. The same line supplies an intact *più* after *fortificare*.

We manually selected six circle forms and three s forms on the sheet. For each raised mark, the script subtracts grayscale brightness from its local 90th percentile, clips negative values to zero, centres by contrast and measures mean cosine similarity to each class. When scoring controls it excludes the query itself. Scores are similarities, not probabilities. Choosing examples and boxes by eye can favour clear forms.

| Comparison | Mean similarity to lo | Mean similarity to più | Controls classified |
|---|---:|---:|---:|
| Native size, original box | 0.6788 | 0.7665 | 9/9 |
| Box normalized to 10 × 12, original box | 0.8077 | 0.7619 | 9/9 |
| Native size, inset 1 px | 0.6421 | 0.754 | 9/9 |
| Box normalized to 10 × 12, inset 1 px | 0.7988 | 0.7637 | 9/9 |
| Native size, outset 1 px | 0.6457 | 0.7541 | 9/9 |
| Box normalized to 10 × 12, outset 1 px | 0.7539 | 0.7456 | 9/9 |

All six comparisons separate the selected clear examples. The winner on the disputed mark reverses when box dimensions are normalized. Contrast in the original window is 80 gray levels compared with 144–195 in the controls. Neighbouring strokes and the choice of window can affect this measurement. A higher-resolution witness or the attached copy would be particularly useful here.

The two pre-existing character models favour *lo* between the four-letter flanks *oter* and *anco*. The score of the whole window minus the isolated candidate score is −14.619 versus −19.127 in the Italian model and −12.773 versus −17.355 in the Renaissance model. Both use the same local context, and neither can determine which raised mark the scribe drew.

## What the signature establishes

In the second-last line of 1r, the sign shaped like a long p with a raised s precedes the i of *lui*. On the first line of 1v the same form precedes *go* in *Lugo*. Compare the vertically isolated first sign of the signature at x ≈ 560 on 1v. The alternative *pu* has a zigzag shape, present on the last line of 1r in *pure*. The reading key on 3v places the two shapes in separate series. This supports *Lu* as written. Whether the writer meant *Pu* or used a pseudonym cannot be determined from those strokes.

## Replay

[Source](../experiments/exp20_machiavelli_1510/i3.py) · [Groups](../experiments/exp20_machiavelli_1510/i3.txt) · [Results and image hashes](../experiments/exp20_machiavelli_1510/i3.json)

```powershell
python -u experiments/exp20_machiavelli_1510/i3.py
python -u experiments/exp20_machiavelli_1510/i3.py --images scratch/e21/4400.jpg scratch/e21/4401.jpg
```

The first command checks the transcription, model scores and saved verdict. The second repeats the image comparison with original public viewer JPEGs saved locally in the indicated order. Both scans stay outside Git. The script checks the hashes before applying the pixel coordinates.

Jakub Frąckiewicz (@KubaFracek). OpenAI Codex assisted with transcription and analysis. Tools include Python, NumPy, Pillow and SciPy.
