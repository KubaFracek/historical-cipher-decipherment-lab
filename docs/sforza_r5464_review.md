# R5464 · The pair s07 + s15 on the DECODE images

> **Update, 17 December 2026.** The key sheet has been found and the whole letter is read in [EXP35](sforza_r5464.md). This page records the earlier work.

**ASMi, Carteggio Visconteo-Sforzesco, cart. 1597, no. 164 · DECODE R5464, image I30508, two pages · EXP15 follow-up · 16 December 2026 · In progress**

In all 24 places where `s07` is followed by `s15`, the two public boxes cover one sign: two small circles joined by a line, the usual sign for *t*. This confirms on the manuscript a rule that [CypherSolver](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/token_rules.py) already used in November. It closes the question left open in our [test without images](sforza_r5464_s07.md).

Two sites from the earlier test are settled in the same way. The language models preferred *m* at L27.19 and L41.09. Both signs are visibly *t*.

## The first image test was not enough

Joining the two boxes and looking for the nine most similar signs in other rows gives *t* in 24 of 24 places. The same procedure also gives *t* in 70 of 75 places where an unpaired `s07` is joined to whatever sign comes next. Any wide shape with a circle on the left looks like *t* to it. That score therefore carries no weight on its own.

The next test asks a narrower question. Does the second box look like the right end of a known *t*, or like some whole sign?

| Test | 24 pairs | 75 other s07 with a right neighbour |
|---|---:|---:|
| Joined boxes look like *t* | 24 | 70 |
| Second box looks like the right end of a *t* | 24 | 1 |
| Ink between the boxes, median contrast with the paper | 29.8 | 9.0 |

The own box of an unpaired `s07` looks like *m* in 73 of 77 places. The second and third tests were designed after the first one failed, on the same signs, so their figures describe this document and are not an independent error rate.

## One more t, L41.06

The single exception in the second row is L41.06, where the following box is `s29`. The image shows one complete *t*. The rule did not predict it, because the second half carries another label. The proposed change is `s07` + `s29` to *t* at this place only.

## L75.24

Our earlier proposal of *n* for the silent sign in *ma ese[n]do venvto a Milano* agrees with the image, which shows a circle on a stem with a base line. The automatic comparison does not support it: one of the nine nearest signs is *n*. With the box moved by up to six pixels, *n* receives 19 of 81 votes, behind *s* with 24. The public box cuts the sign badly. The reading rests on inspection by eye.

## What remains

The other unresolved classes have not been settled here, and no new percentage is proposed for the letter. Thirty boxes on L50 cover the archival stamp and typed shelfmark, not cipher. They should be left out of any count.

## Reproduction and credit

```powershell
python experiments/exp15_sforza_overclustered_deep_siege/pair_check.py --fetch
python experiments/exp15_sforza_overclustered_deep_siege/image_check.py --pdf-dir "folder with the two DECODE PDFs"
```

[The script](../experiments/exp15_sforza_overclustered_deep_siege/image_check.py) aligns the scans with the public boxes, excludes the tested row from the comparison and writes no images. The scans are restricted to research use and must be requested from DECODE.

Source: DECODE database, DECRYPT project, [record 5464](https://de-crypt.org/decrypt-web/RecordsView/5464). Original in the Archivio di Stato di Milano. Images provided for research by Prof. Beáta Megyesi, Stockholm University. Transcription, boxes and key from Daniel Bourdeau's CypherSolver project, with contributions by prabal-rje and by William L. L. Williams V with Google Gemini. Review by Jakub Frąckiewicz (@KubaFracek), Historical Cipher Decipherment Laboratory, assisted by OpenAI Codex and Anthropic Claude.
