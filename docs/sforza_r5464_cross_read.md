# R5464 · Comparing two generations of transcription

> **Update, 17 December 2026.** The key sheet has been found and the whole letter is read in [EXP35](sforza_r5464.md). This page records the earlier work.

**ASMi, Carteggio Sforzesco, cart. 1597, no. 164 · EXP15 follow-up · 16 December 2026 · Partial reading**

The December key and the November corrections answer different questions. Combining them recovers *scrivere* and *pvblico* directly in the older transcription. A separate test with three alternate segmentations supports *per li bisogni* and *per satisfare* without supplying letters from the edited Italian. There is also a possible new division of words before *a Milano* on the second page.

The later [image review](sforza_r5464_review.md) supports *n* at L75.24 by eye and shows that L50 is the archival stamp. No image was inspected here. All locations refer to detected rows and tokens, numbered from one, in the [December input](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/ctts/r5464_best/tokens_s37split.txt). Row numbers survive deletions. The [December edition](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/r5464_reading.md) remains the basis for comparison. No change to its 72% figure is proposed.

## A possible reading before Milan, L75–76

The December edition leaves two words open after *ma* and prints *dovenvto*. Its own mechanical output permits another division. The dot below is the null at L75.24. No further sign is needed at the line break.

```text
75 …maese.dovenvtoami
76 lanoe…
```

- **Tentative Italian** … ma ese[n]do venvto a Milano e […].
- **English** … but having come to Milan and […].
- **Polish** … ale przybywszy do Mediolanu i […].

This attaches *do* to the preceding word. It leaves the subject and continuation open. The proposal requires a single conjectural *n* in place of a silent sign. An alternative is that the system missed a neighbouring letter. We do not give all large marks the value *n*.

The three largest of the 62 occurrences of `s15` outside L50 have areas of 4,422, 2,891 and 2,750 square pixels. The next is only 840. These are bounding boxes on a processed image, not ink areas. The three exceptional boxes have different contexts.

| Site | Box | Literal context | Assessment |
|---|---|---|---|
| 04.13 | P1, 50 × 55 | scri.ere | The November correction explicitly labels it `s04`, yielding *scrivere*, “to write”. Both language models rank v first. |
| 39.09 | P1, 66 × 67 | leg.a | The default null already gives *lega*, “league”. An extra letter is unnecessary. |
| 75.24 | P2, 49 × 59, x 1779 y 2026 | ese.do | Check for n or a lost letter. This site lies beyond the November visual review. |

**Lexical test.** With the proposed boundaries fixed, allow zero or one letter between *ese* and *do*. Collapse identical doubled consonants in the two lab dictionaries. Both return only *essendo*. The counts in the general and Renaissance dictionaries are 11 and 266 respectively. They also contain *venuto* with 31 and 92 occurrences. A later example of the single-s spelling, *Esendo venuto*, occurs in [Lancellotti's Modena chronicle for 1532](https://www.fondazionedimodena.it/wp-content/uploads/2021/05/Vol.-5-Cronaca_Lancellotti_1532.pdf#page=50). This attests a spelling elsewhere. It cannot verify the Milanese manuscript.

**Countercheck.** Score all 26 one-letter insertions with the same four letters on each side, *aese* and *dove*. The statistic is the window score minus the isolated letter score and the unchanged window score. Renaissance Italian puts n first (+0.08). General Italian puts l first (−0.02) and n second (−0.49). The preference over silence is weak or absent. The dictionaries and language models draw on related material. The word division is an editorial hypothesis.

## What s29 represents in three other segmentations

Of 48 occurrences, one belongs to the reported archive stamp. The following eight are the only predictions that meet the rule below. The other 39 remain unassigned by this method. A vote is a prediction about letters in a box. It does not certify a whole word.

| Site | W80 labels | Letters | Result and comparison |
|---|---|---|---|
| 01.27 | 51 + 28 | sa | *avisato*, informed. November split and December supplementation agree. |
| 02.13 | 44 | p | *detto Pierofelice*, the said Pierofelice. Supports December [P]. |
| 04.02 | 25 + 52 | on | *non dovese*, should not. November has *non*, December prints *no*. |
| 17.41 | 44 | p | Row ends *dispo*. The next row begins *dsitioce*. This does not recover the whole conjectured word *dispositione*. |
| 18.42 | 40 | n | *…dasdaanma*. No secure reading. |
| 28.09 | 19 + 03 | so | *per li bisogni*, for the needs. December supplies [s] before the default o. |
| 67.06 | 19 + 21 | sa | *per satisfare*, to satisfy. December supplies [sa]. |
| 71.34 | 44 | p | *Pier*, the first name before L72. The spelling of the following name remains uncertain. |

For instance, on L28 the single box in *biogni* corresponds to two W80 labels. Outside that row the first maps to *s* in 54 of 54 one-to-one matches. The second maps to *o* in 81 of 81. On L67 the corresponding evidence is 54 of 54 for each of *s* and *a*. These two cases illustrate why a single replacement letter for every `s29` would fail.

### Test design

1. Use CypherSolver's W70, W80 and W100 token files, each with 3,360 positions over 84 rows. Compare each to the 3,279 positions in the December transcription. These views share material and are correlated.
2. Fit each comparison afresh without the tested row or the reported stamp. Omit every `s29` from the counts. Initialize with equal-length rows. Then alternate row alignment and recounting one-to-one labels four times. Each December box consumes one to three ordered symbols. The dynamic program scores single matches by smoothed log association. At `s29` it gives no preference to any letter. The total penalty for additional symbols is fixed by the row lengths. Missing boxes and shifts remain possible.
3. For each constituent label require at least ten one-to-one matches elsewhere, all giving the same v3 value. Require identical output from all three views. The text of the December edition does not enter the calculation. The examples, segmentation options and thresholds were explored with the edition available. This is a retrospective test.
4. Increasing the minimum to 20 changes none of the calls. At a displacement of one box in either direction none of the eight outputs recur at the corresponding site. Training the mapping solely on L01–49 gives exactly the same two positive calls on the second page, L67.06 and L71.34. This holds out the rows when fitting the mapping only. The original clusters and key used both pages.

The ten boxes associated with W80 label 49 are an instructive failure. They include L39.27, L60.20, L68.21 and L70.34, where *t* would support *inteligentia*, *stato*, *aspectare* and *tenpo* across the L70–71 break. The W80 label also maps to *v* and *per*. At L02.38 and L03.34 the November reviewer even split those boxes into multiple signs. The algorithm abstains on this whole group. Another abstention is L44.11, where the November split gives *defensione*.

## Reproducing the earlier work

[CypherSolver's November notes](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/NOTES.md) describe visual checks on P1 and P2 rows 1–3. We reimplemented the [recorded edits](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/ctts/hand_edits.json) and [pair rules](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/token_rules.py) from 7 November. The result matches all 3,169 tokens of [hfin_rules.txt](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/ctts/hfin_rules.txt). We apply the December key to this reconstructed stream separately.

- Five `s07 s15` pairs were merged manually at L12.12, L13.10, L14.16, L14.27 and L17.07. The older automatic rule handles the remaining 19. Our [earlier analysis](sforza_r5464_s07.md) measures the association and applies it to v3. Credit for the rule belongs to CypherSolver.
- The November edits also give *scrivere* (L04), *pvblico* (L37) and *defensione* (L44). The other automatic rules perform seven `s37 s46` and four `s15 s15` merges. No `s57 s15` pair remains after the edits. Some changes hurt the text, including *medesima* becoming *tedesima* on L17. We do not replace the entire December transcription.
- November removes all 30 boxes on L50 as an archival stamp. December counts an eight-word gap there. This is an unresolved editorial discrepancy. A scan is needed to check the scope of the stamp before recounting.

[All 48 locations, support counts and controls](../data/processed/r5464_s29.tsv) · [Code and hashes](../experiments/exp15_sforza_overclustered_deep_siege/cross_read.py) · [December contribution](https://github.com/dbourdeau/cyphersolver/pull/2231)

Run from the lab root. The first invocation fetches pinned text inputs into ignored scratch storage. The second uses them offline. The script compares the table against the committed result.

```powershell
python -u experiments/exp15_sforza_overclustered_deep_siege/cross_read.py --fetch
python -u experiments/exp15_sforza_overclustered_deep_siege/cross_read.py
```

The work uses Daniel Bourdeau's CypherSolver materials and the earlier contributions of Prabal Gupta and William L. L. Williams V with Gemini and the project's work with Claude. Follow-up analysis by Jakub Frąckiewicz (@KubaFracek), Historical Cipher Decipherment Laboratory, assisted by OpenAI Codex (GPT-6).
