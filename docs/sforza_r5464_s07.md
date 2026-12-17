# R5464 · Can we distinguish m and t without choosing words first?

> **Update, 17 December 2026.** The key sheet has been found and the whole letter is read in [EXP35](sforza_r5464.md). This page records the earlier work.

**ASMi, Carteggio Sforzesco, cart. 1597, no. 164 · DECODE R5464 · 16 December 2026 · Provisional**

**Update, 16 December 2026.** The [image review](sforza_r5464_review.md) confirms all 24 pairs and adds one *t* at L41.06. The text below was written before the scans were available.

In the [CypherSolver reading](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/r5464_reading.md), the cluster `s07` has the default value *m*. The editors supply *t* in several places. **Priority correction.** CypherSolver's [7 November script](https://github.com/dbourdeau/cyphersolver/blob/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597/token_rules.py) already implements the rule. We initially overlooked it. Our [replay of the November edits](sforza_r5464_cross_read.md) accounts for all 24 sites and the earlier correction of *scri.ere* on L04. Here we test the rule on the later v3 transcription. **Read `s07` as t if the next token in the same detected row is `s15`. Keep m elsewhere.** Leave `s15` silent and retain every other v3 value. This changes 24 of 101 sites across 21 rows. It leaves the 51 other occurrences of `s15` alone, including the unresolved *scri.ere* on L04.

The test uses the transcription and the public bounding boxes. We have not inspected the restricted images. The first question for someone with access is whether the two boxes together cover one sign. An adjacent mark or a transcription artefact could also explain the association. Please compare both the paired and the single forms before changing the key. We retain the project's partial status and make no new word count.

## What changes in the text

The strongest example within one word is **L17**. Positions 04 and 07 both carry `s07`. Only the second is followed by `s15`. The unedited v3 *molm.e* becomes *molte*, as in *et molte ragione* (“and many reasons”). L10 independently has *molte* with a different spelling in cipher.

The most promising gap is **L44–46**. These are literal outputs with no word division. A dot marks a null, including the split-off `s37x`. The second block only changes the four predicted letters and drops the dots.

```text
44 entiaperdefeoionedistam.ietlaltraparm.ela
45 osm.aresecretafinm.ant.ovipareradefarap
46 alesedaltr.osvparoleoatntoalapartede

44 entiaperdefeoionedistatietlaltrapartela
45 ostaresecretafintantovipareradefarap
46 alesedaltrosvparoleoatntoalapartede
```

- **Tentative Italian** … di stati et laltra parte la […] stare secreta fin tanto vi parera de fara palese […].
- **English** … of states, and the other party […] to remain secret until it seems right to you to make [it] public […].
- **Polish** … państw, a druga strona […] pozostać w tajemnicy do czasu, gdy uznacie za stosowne [to] ujawnić […].

The strongest continuous run is *secreta fin tanto*. The construction before *stare* is unclear. The first character of L45 is `s29`, decoded *o*, and has no secure attachment. The literal *fara* remains awkward. The ellipses above delimit fragments and are not counts of missing words. The previous English version already expressed “until”. What improves here is support from the recorded signs for the Italian wording.

A second question concerns **L67–68**. With the row boundary retained the machine gives *ad indv- / tiare a vederla* where the editors conjecture *indv[s]iare*. A possible sense is “to delay seeing her” (Polish “zwlekać z jej zobaczeniem”). Compare the etymology and usage of [*indugiare* in Treccani](https://www.treccani.it/vocabolario/indugiare/). That is a lexical clue only. Neither the spelling nor this interpretation is settled. We retain the conflict with the published translation.

## Every occurrence of the proposed pair

Numbers are one-based detected row and token, counting nulls. Uppercase **T** identifies the proposed replacement for *m.* in the local output. All other letters have the same values as in v3. Dots are suppressed. The glosses refer only to recognizable fragments. The [full site table](../data/processed/r5464_s07.tsv) includes all 77 other sites, page, box, spacing, neighbours and both model differences.

| Site | Output in context | Reading or problem |
|---|---|---|
| 12.12 | adicTetta | Unresolved |
| 13.10 | olenTiain | *benivolentia*, goodwill |
| 14.16 | tlaoTroet | Possible *altro*, other, requires another change |
| 14.27 | lalaTosvm | Unresolved |
| 17.07 | tmolTerag | *molte ragione*, many reasons |
| 25.14 | tlpoTenoi | Unresolved |
| 27.19 | opoiTaper | Both models prefer m here |
| 31.26 | tlvnTavos | Unresolved |
| 33.19 | vrenTiaal | *concvrentia*, cooperation |
| 40.24 | ddvcTamia | *[con]dvcta mia*, my conduct or engagement. The prefix still needs repair |
| 41.09 | vmooTarnc | Both models prefer m here |
| 42.32 | vdenTiape | *magior prvdentia*, greater prudence |
| 44.21 | istaTietl | *di stati*, of states |
| 44.34 | aparTela | *laltra parte*, the other party |
| 45.03 | osTares | *stare*, to remain. Preceding *o* uncertain |
| 45.18 | afinTanto | *fin tanto*, until |
| 48.21 | sereTrova | *trova al presente*, finds at present. Previous word unclear |
| 61.24 | ioinTeres | *lo proprio interese*, one's own interest |
| 67.17 | qvesTomio | *qvesto mio animo*, this intention of mine |
| 68.01 | Tiare | Disputed *indvtiare*, see above. General model prefers m |
| 70.01 | Tadeo | Unresolved |
| 72.14 | epetTeseq | Unresolved |
| 76.14 | nmdaToana | Possible *dato a Napole*, given at/to Naples. Syntax unclear |
| 79.07 | fvseTropo | *tropo demvstratione*, too much of a display |

## Checks and limitations

1. **Replay.** The script checks SHA-256 on five pinned files, reproduces all 84 rows of v3 with dots and matches the original numeric labels of all 3,279 positions in order. The earlier W80 study in this lab has 3,360 tokens. Its numbers measure key stability and its labels cannot be transferred directly.
2. **Published examples.** The rule agrees with [all five cited sites](https://github.com/dbourdeau/cyphersolver/pull/2231#issuecomment-7685310659). L09.33 and L10.27 have *m*. L13.10, L17.07 and L42.32 have *t*. We knew these examples when looking for a rule.
3. **Geometry.** Median horizontal edge gap is 4 px in the 24 pairs and 14 px in the other 75 sites with a right neighbour. Median absolute vertical centre difference is 1.26 versus 6.30 px. Two row-final sites have no following box. These measurements depend on the segmentation itself.
4. **Language.** For each site take up to four letters on either side from the unchanged, dot-stripped v3 row. Score the same window with *t* and *m*, holding every other letter fixed. Positive differences favour *t*. No gap filling, normalization of v to u or context from adjacent rows enters the scores. Using the fixed baseline means even a plausible *m* can score poorly when another letter nearby is wrong, as at L17.04.
5. **Control by row.** Count all ways to place the observed number of pair labels among the `s07` sites within each row. Count the assignments with at least as many positive sites in the paired group as observed. The last column gives this exact fraction. It is an exploratory comparison. The rule was selected after examining this text, contexts overlap and the two models share language features. The fractions do not measure the probability of correct decipherment.

| Model | Rows | Pair sites favouring t | Other sites favouring t | Within-row tail |
|---|---|---:|---:|---:|
| Renaissance Italian | All | 22/24 | 18/77 | 40/311040 |
| General Italian | All | 21/24 | 30/77 | 3408/311040 |
| Renaissance Italian | Omit 9, 10, 13, 17, 42 | 19/21 | 16/69 | 20/25920 |
| General Italian | Same omission | 18/21 | 28/69 | 912/25920 |

As a further check we tried every single letter a–z as a common assignment for each group. Both models rank *t* first for the paired sites and *m* first for all other sites in aggregate, also after the five rows are excluded. This does not resolve each individual word. In particular L27.19 and L41.09 are useful tests against the hypothesis.

## Reproduction and credit

Run from the lab root with dependencies installed. The first run downloads only the five public text files to ignored scratch storage. The next run checks them offline. The script compares the generated TSV with the saved result and also reports unstratified one-sided Fisher tests.

```powershell
python -u experiments/exp15_sforza_overclustered_deep_siege/pair_check.py --fetch
python -u experiments/exp15_sforza_overclustered_deep_siege/pair_check.py
```

[Script and source hashes](../experiments/exp15_sforza_overclustered_deep_siege/pair_check.py) · [Pinned upstream files](https://github.com/dbourdeau/cyphersolver/tree/08ef4d3ac094b30ce81751003821fc63246aa657/targets/sforza1597) · [Earlier work](https://github.com/dbourdeau/cyphersolver/pull/494) · [Reading and review](https://github.com/dbourdeau/cyphersolver/pull/2231)

The transcription and original key come from Daniel Bourdeau's CypherSolver project. Earlier contributors include Prabal Gupta. The v3 work credits William L. L. Williams V with Google Gemini and the project's work with Claude. The tests of the existing pair rule here are a follow-up by Jakub Frąckiewicz (@KubaFracek), Historical Cipher Decipherment Laboratory, assisted by OpenAI Codex (GPT-6) with Python and SciPy.
