# Two Florentine dispatches to Niccolò Machiavelli

**EXP20 · Check of a published reading** · [Open a draft for both catalogue entries](https://github.com/dbourdeau/cyphersolver/issues/new?template=solution.yml&title=Published%20readings%20and%20complete%20cipher%20collation%20for%20Carte%20Machiavelli%20V%2F134%20and%20V%2F125&target=Catalogue%202911%20and%202910&documents=BNCF%2C%20Autografi%20Palatini%2C%20Carte%20Machiavelli%20V%2F134%20f.%20230%20%28BNCF0003856982%29%20and%20V%2F125%20f.%20252%20%28BNCF0003856940%29.%20Images%20linked%20in%20the%20edition.&key=86%20local%20values%20plus%20a%20separately%20documented%20VI%2F82%20comparison.%20https%3A%2F%2Fgithub.com%2FKubaFracek%2Fhistorical-cipher-decipherment-lab%2Fblob%2Fmain%2Fdocs%2Fcyphersolver_submission_machiavelli_1510.md%23key&reading=Line%20by%20line%2C%20before%20and%20after%20finding%20the%20edition%2C%20with%20all%20ambiguities%3A%20https%3A%2F%2Fgithub.com%2FKubaFracek%2Fhistorical-cipher-decipherment-lab%2Fblob%2Fmain%2Fdocs%2Fcyphersolver_submission_machiavelli_1510.md&sentences=Parallel%20IT%2C%20EN%20and%20PL%20in%20the%20linked%20edition.%20V%2F134%20proposed%20for%20review.%20V%2F125%20remains%20partial.%20Please%20check%20prior%20publication%20for%20both%20entries.&method=an%20existing%20decipherment%2C%20transcribed%20and%20checked&prior=Denis%20Fachard%20%28ed.%29%2C%20Legazioni%20VI%20%282011%29%2C%20docs%20270%20and%20276.%20See%20Brice%20Dudout%20in%20targets%2Fmachiavelli1510v134%2FNOTES.md.%20No%20priority%20claim.&credit=Jakub%20Fr%C4%85ckiewicz%20%28%40KubaFracek%29&tools=OpenAI%20Codex%2C%20Python%2C%20Pillow%2C%20two%20Italian%20language%20models.%20Retrospective%20review.%20No%20blind%20claim.) · [Contribution rules](https://github.com/dbourdeau/cyphersolver/blob/main/CONTRIBUTING.md) · [Earlier local results](exp19_edition.md) · [Transcription doubts](NOTES.md)

## Published before?

Yes. Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), prints the passages in [270, §§3–9, p. 493](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4388) and [276, §§3–8, pp. 505–507](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4533). [Brice Dudout, Europe chiffrée, with Claude](https://github.com/dbourdeau/cyphersolver/blob/main/targets/machiavelli1510v134/NOTES.md) identified both publications in the entry dated 19 November 2026 and documented the VI/82 key. His V/125 measurement of 3 December covers the first three lines. We compare all seventeen. The earliest decipherer remains unidentified. An open catalogue label can describe the state of a sheet or the project’s verification.

| Catalogue and image | Dispatch | Editorial status |
|---|---|---|
| [2911](https://cyphersolver.com/solve/2911.html) · [V/134 f. 230, 1r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856982&azione=showImg) | 17 August 1510. Fifteen Venetian galleys, Genoa, and the Duke of Urbino’s return to Bologna. | 148/155 words unmarked (95.48%). Candidate for review. |
| [2910](https://cyphersolver.com/solve/2910.html) · [V/125 f. 252, 5r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856940&azione=showImg) | 22 August 1510. The dispatch of the 18th summarized, then news of Ferrara and doubts about the pope. | 268/284 words unmarked (94.37%). Partial. |

Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro

## Evidence and limits

The [pre-comparison commit](https://github.com/KubaFracek/historical-cipher-decipherment-lab/commit/c4ea61e) preserves the readings before our team located these two printed passages. Earlier work used other published letters. None of these measurements qualifies as a registered blind trial. Both local statuses remain **PARTIALLY_DECRYPTED** pending independent review. An editorial count near 95% is sensitive to one or two judgments.

| Reference | Frozen EXP19 | VI/82 comparison | After visual and textual review | Best of 200 shuffled EXP19 keys |
|---|---:|---:|---:|---:|
| V/134 · 686 characters | 27 edits · 96.06% | 27 · 96.06% | 20 · 97.08% | 576 edits |
| V/125 · 1,223 characters | 199 edits · 83.73% | 124 · 89.86% | 78 · 93.62% | 984 edits |

Each percentage is 1 − unit edit distance / reference length. We use lowercase letters and digits, remove accents, punctuation and spaces, and retain every numeral between the outer cipher markers. On V/134 the print places *che* just outside its second span and shortens Giovanni. Both differences count against us. Historical spellings and editorial normalization also cost edits. Each undecided group costs a literal question mark in the input, with no free match. Whole key values were randomly reassigned to the 86 labels with literal numerals, stops and unknowns fixed. No shuffle matched the frozen result. The control checks the aggregate signal only.

The [crosswalk](../experiments/exp20_machiavelli_1510/crosswalk.txt) applies the same interpretation to every occurrence of each listed EXP19 class. The [review](../experiments/exp20_machiavelli_1510/review.txt) separately records text-informed changes in identification and grouping. Both used the printed witness. All lines below show the output after that review, before any word repair. The original [rows and key](exp19_edition.md) remain available for comparison.

## How the key was obtained

**From plaintext beside the ciphertext** (same file and interlinear cleartext). The 86 entries are proposed alignments. Each expands the same way everywhere, but a shape can still be mistranscribed or incorrectly split. See the [original alignments](../experiments/exp18_machiavelli_1510/anchors.txt), [additional alignments](../experiments/exp19_machiavelli_1510/anchors.txt), [papal code](../experiments/exp19_machiavelli_1510/nomenclature.txt) and [doubts by line and sign](NOTES.md). The analyst inspected enlarged images and used context when coding the signs. This tests that particular collation. An independent transcription is still needed.

- [V/136, 5r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856990&azione=showImg) with [7r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856994&azione=showImg) and [7v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856995&azione=showImg) supplies partial parallels. Count from the salutation. The parallel jumps after *secretario decto* to *significa*. The intervening text was excluded. [5v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856991&azione=showImg) has no continuous parallel here. The recurring group `aa tt y Gamma H` on the verso is a shape comparison only.
- [V/130, 14r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856958&azione=showImg) supplies interlinear readings. Count cipher rows only. Hand attribution is outside this test.
- The labels are local, case sensitive and independent of EXP17. A numeral in a label can denote a stroke or loop. Each `?` prefix flags an unresolved group. Brackets preserve it verbatim in the raw text. Dots, abbreviations and overstrikes can defeat segmentation. No target-only value was added.

## Key

The numbers in a witness reference identify the manuscript and cipher line as described above. Repeated references on a line are listed once. A single witness is weak evidence. Signs beginning with `=` are transcriptional literals. In the targets these are stops and numbers. In the V/136 control the clear abbreviation *sua Sᵃ* is expanded as two literals. The raw decode preserves unresolved groups and supplied punctuation stays out of it.

| Sign | Expansion | Witness |
|---|---|---|
| `20` | co | 136:7, 136:11, 136:21, 136:9 |
| `24` | pe | 136:3, 136:4, 136:20 |
| `3` | h | 136:2, 136:3, 136:5, 136:19, 130:18 |
| `30` | no | 136:5, 136:7, 136:8, 136:9, 136:11, 136:12, 136:18, 136:20, 130:1, 130:5, 130:15 |
| `32` | re | 136:8 |
| `40` | ca | 136:8, 136:11, 130:3, 130:15, 130:13 |
| `43` | papa | 130:7, 130:18 |
| `8` | r | 136:4, 136:5, 136:7, 136:9, 136:11, 136:18, 136:19, 136:20, 136:21, 130:7, 130:15, 130:13 |
| `8h` | vo | 136:8 |
| `A` | ba | 136:19 |
| `Aplus` | ss | 130:3 |
| `B` | bi | 136:12 |
| `C` | to | 136:2, 136:3, 136:4, 136:4-5, 136:5, 136:6, 136:8, 136:20, 130:3 |
| `G` | re | 136:2, 136:3, 136:4, 136:6, 136:7, 136:8, 136:11, 136:19, 136:20, 136:21, 130:3 |
| `Gamma` | g | 136:8, 136:12, 130:13, 130:20 |
| `H` | na | 136:5 |
| `IX` | ci | 136:5, 136:6, 136:9, 136:18, 136:19, 130:1, 130:7, 130:13 |
| `J` | gi | 130:3 |
| `Lplus` | ancora | 130:3 |
| `O` | la | 136:3, 136:5, 136:7, 136:20, 130:1, 130:7, 130:15, 130:3, 130:10, 130:11 |
| `Pi` | ce | 136:7, 136:11, 130:1, 136:9 |
| `Q` | qua | 136:2 |
| `R` | quando | 136:8 |
| `X2` | fa | 136:4, 136:6, 136:8 |
| `X4` | me | 136:7, 130:3 |
| `a0` | de | 136:2, 136:2-3, 130:3, 130:15 |
| `aa` | di | 136:3, 136:4, 136:7, 136:8, 136:9, 136:12, 136:19, 136:20, 136:21, 130:1, 130:5, 130:7, 136:11 |
| `arch` | u | 136:5 |
| `b` | f | 136:3, 130:11 |
| `b0` | te | 136:2, 136:5, 136:6, 136:7, 136:11, 136:21, 130:15 |
| `bar` | po | 136:3, 136:4, 136:5, 136:12 |
| `bb` | ta | 136:3, 136:4, 136:5, 136:21, 130:1, 130:3, 130:7, 130:15, 130:10, 130:19 |
| `box` | e | 136:2, 136:3, 136:5, 136:6, 136:7, 136:11, 136:19, 130:1, 130:15, 130:3, 130:10, 136:8 |
| `c` | s | 136:2, 136:3, 136:4, 136:5, 136:7, 136:11, 136:12, 136:19, 136:20, 130:1, 130:3, 130:15, 130:10, 130:17, 130:19 |
| `c0` | bo | 136:9 |
| `c2` | du | 136:18 |
| `cc` | fi | 130:13 |
| `crossB` | fu | 130:10 |
| `d` | i | 136:2, 136:3, 136:5, 136:6, 136:8, 136:11, 136:12, 136:18, 136:19, 136:20, 136:21, 130:15, 130:17 |
| `dd` | tu | 136:2 |
| `delta` | fe | 136:3, 130:3 |
| `dollar` | li | 136:18, 130:20 |
| `e` | l | 136:2, 136:2-3, 136:6, 136:7, 136:8, 136:21, 130:15 |
| `eq0` | z | 130:10, 130:11 |
| `f` | pa | 136:18, 136:19, 136:20, 130:15 |
| `f0` | ge | 136:2-3, 136:6, 136:11, 130:5 |
| `ff` | nu | 136:4-5 |
| `g` | e | 136:2, 136:5, 136:19, 136:21, 130:3, 130:9, 130:11, 130:20, 130:7 |
| `h` | m | 136:19 |
| `hash` | sa | 136:4, 136:12 |
| `hh` | su | 130:17, 130:19 |
| `hook` | non | 136:4, 136:8, 136:11, 130:7 |
| `i0` | que | 136:6, 136:7, 136:11, 136:20, 130:1, 130:3, 130:15, 130:19 |
| `longB` | bb | 130:3 |
| `longF` | ga | 130:9, 130:10 |
| `loop` | si | 136:2, 136:4, 136:6, 136:20, 130:3, 136:9, 130:20, 130:7 |
| `m0` | lo | 136:3, 136:4, 136:5, 136:6, 136:7, 136:19, 136:20, 136:21 |
| `m4` | ti | 136:2-3, 136:4, 136:6, 136:7, 136:19, 130:1, 136:18, 130:17 |
| `n` | t | 136:5, 136:7 |
| `o` | e | 130:3 |
| `oo` | mi | 136:20, 130:15, 136:9 |
| `p0` | ni | 136:7, 136:8, 130:15, 130:13 |
| `p1` | vi | 136:2, 136:3, 136:9, 136:19, 130:7 |
| `p2` | lu | 136:6, 136:7 |
| `phi` | ne | 136:5, 136:7, 136:9, 136:11, 136:12, 136:18, 136:19, 136:20, 136:21, 130:1, 130:3, 130:17 |
| `plus` | che | 136:4, 136:6, 136:7, 136:9, 136:19, 136:21, 130:20, 136:8, 130:7, 130:18 |
| `q` | o | 136:3, 136:7, 136:9, 136:11, 136:19, 136:20, 130:1, 130:3, 130:17, 130:7 |
| `q0` | do | 136:2, 136:3, 136:8, 136:21, 136:18 |
| `r` | a | 136:3, 136:4, 136:5, 136:6, 136:8, 136:9, 136:18, 136:19, 136:11, 130:3, 130:10, 130:19, 130:18 |
| `r0` | va | 130:5 |
| `rr` | so | 136:2, 136:5, 136:6, 136:7, 136:12, 136:20, 130:15 |
| `s` | n | 136:2, 136:2-3, 136:3, 136:5, 136:6, 136:7, 136:8, 136:11, 136:21, 130:15, 136:9, 130:11, 130:17 |
| `shortPhi` | pi | 130:17, 130:20 |
| `sl` | con | 136:5, 136:18 |
| `ss` | ra | 136:3, 136:5, 136:7, 130:1, 136:9, 130:11, 130:20 |
| `t1` | ve | 136:2, 136:4, 136:4-5, 136:7, 136:19, 130:15, 136:11 |
| `tail` | se | 136:8, 136:18, 130:11 |
| `theta` | ri | 136:2, 136:3, 136:4, 136:5, 136:11 |
| `tt` | ro | 136:19, 130:15 |
| `w` | da | 136:2, 136:9, 136:18, 136:20, 136:21, 130:19 |
| `wave` | cu | 136:8 |
| `wide3` | p | 130:3, 130:7 |
| `x` | le | 136:2-3, 136:5, 136:8, 130:9, 130:10 |
| `y` | ma | 136:2, 136:8, 136:19, 130:3, 130:7, 130:15 |
| `y1` | mo | 136:3, 136:6, 136:7, 136:8, 136:18, 136:11 |
| `z` | c | 136:2, 136:3, 136:4, 136:5, 136:6, 136:7, 136:8, 136:19 |

### Separate comparison with VI/82

The local 86-entry table above is frozen. A second source supplies sign identifications for comparison. See the [writing key, 2r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858592&azione=showImg), [names, 3r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858594&azione=showImg), [reading key, 3v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858595&azione=showImg) and [Dudout’s transcription](https://github.com/dbourdeau/cyphersolver/blob/main/targets/machiavelli1510v134/key/KEY.tsv). Local labels follow our own images. Numeral 32 names the king of France and 43 the pope on 3r. EXP19 expands the former to *re* and the latter to *papa*. We preserve those shorter outputs. The marks before 3 on the Ciamonte row are obscured. Compare the sequence after the king in V/136 and [271 §5](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4402). A 3-shaped letter can also be *h*. These correspondences are conditional on glyph identification.

| Comparison label | Expansion | VI/82 location |
|---|---|---|
| `p` | a | 2r A |
| `yb` | b | 2r B |
| `j0` | bu | 2r B series |
| `kk` | rr | 2r Duplici |
| `qq` | nn | 2r Duplici |
| `two` | tt | 2r Duplici |
| `ab` | qui | 2r QU series |
| `four` | go | 2r G series |
| `alpha` | r | 2r R |
| `Oplain` | perche | 3v O |
| `phiLoop` | come | 2r Dictioni |
| `3name` | ciamonte | 3r Ciamonte, correction by numeral 3 |
| `tri` | {d/cc} | 2r D and Duplici |

Literal labels have an equals prefix. The initial point of V/125 is recorded at the head of the row. The line 14 cancellation remains in raw output as `[?ink]`. A single triangle label always returns the same pair of alternatives. We never change a key value to produce a particular word.

## Reading conventions

Italian follows the generated stream with spaces, accents and punctuation supplied. Conjectural repairs carry `[?word]` with the same number of marked passages in English and Polish. The [line notes](NOTES.md) include all changes of letters. There are no additional missing words assumed in the reading of the surviving text. A crossed-out group cannot be counted as a word. We count whitespace-separated Italian tokens in the tables only. The counts measure editorial confidence after consultation of the witnesses. They cannot establish 100% recovery of the signs.

## V/134 · transcription and raw decipherment

**Clear frame, abbreviated.** Opening `Sp… vir etc. Dopo l’ultima de x. … per mano del Pandolphino comparse`, then 2a, then `et di nuovo non haviamo dopo … dirti, salvo`, then 2b. In English, after the last letter via Pandolphino, Giovanni Girolami arrived, and there is no further news to give except what follows. In Polish, po ostatnim liście przekazanym przez Pandolphina przybył Giovanni Girolami i nie ma nic nowego do przekazania poza tym, co następuje. Closing `Bn̄ vale Ex Palatio florentino die xvij Augusti 1510`, signed by the Dieci. Farewell, from the Florentine palace, 17 August 1510. Bądź zdrów, z pałacu we Florencji, 17 sierpnia 1510 r.

```text
2a  J q r0 s p0 J tt O oo
2a  giovannigirolami
2b  plus d s b0 s aa r y1
2b  cheintendiamo
3  x longF x g p1 p0 m4 r phi d s ff X4 tt =xv loop n tt r0 30 r IX p1 bb t1 z 3 d hh 8 b0 d s bar 8 C box w f0 30 r0
3  legaleevinitianeinnumeroxvsitrovanoacivitavechisurteinportoedagenova
4  IX g plus O 8 y bb b ss s eq0 g tail d s Gamma tt c hash bb r c hash d aa tail Gamma H r s w 8 O r n tt r0 G o bar d
4  ciechelarmatafranzeseingrossataassaidisegnaandarlaatrovareepoi
5  plus a0 z b0 longF x g p1 p0 m4 r phi crossB tt 30 r e O C 8 G r hash s p1 s Pi s m4 hash s eq0 r X2 G r e n tt loop theta m4
5  chedectegaleevinitianefuronoallatorreasanvincentisanzafarealtrosiriti
6  tt tt 30 r shortPhi q h B 30 aa bar d r IX p1 bb phi loop t1 a0 plus 24 8 3 q ss loop g 30 24 8 X2 G r e n ss X2 z m4 q
6  roronoapiombinodipoiacivitanesivedecheperhorasienoperfarealtrafactio
7  phi =. w tt y hook IX rr 30 r p1 loop y1 e m4 aa =. a0 e x 20 tail aa tt y Gamma H d s b0 s aa r y1 plus
7  ne.daromanoncisonoavisimoltidi.dellecosediromagnaintendiamoche
8  r r0 s m4 3 d g theta d e c2 40 aa arch 8 B 30 sl =300 O s Pi box n G oo O IX s i0 Pi s C X2 s m4
8  avantihieriilducadiurbinocon300lanceetremilacinquecentofanti
9  O c IX r C sl t1 p0 g s b0 Gamma r0 8 aa r d s i0 e dollar p2 q Gamma 3 d wide3 G loop tail phi C 8 30 d s c0 m0 Gamma H r e wave p0
9  lasciatoconvenientegvardiainquelliluoghipresisenetornoinbolognaalcuni
10  z G q0 30 24 8 m4 y1 G box y1 e m4 r e n theta 24 8 shortPhi Gamma dollar r G d e c0 s a0 30 box y1 e m4 r e n theta p2 q Gamma 3 d
10  credonopertimoreemoltialtriperpigliareilbondenoemoltialtriluoghi
11  d s hh e bar aa i0 c bb f 8 b0 phi a0 longB g o Aplus g G O X4 a0 loop y 30 m4 m4 r 20 c m4 =. y 8 40 s
11  insulpodiquestapartenedebbeesserelamedesimanotitiacosti.marcan
12  C p0 q loop n tt r0 phi e hash phi tail r ss tail n bb G x f0 s b0 box 24 8 Lplus hook loop t1 a0 r plus f 8 b0 loop r 24 8 8h e
12  toniositrovanelsanesearasettarelegenteeperancoranonsivedeachepartesiapervol
13  f0 8 loop
13  gersi
```

### V/134 · Italian, English and Polish

| Lines | IT | EN | PL |
|---|---|---|---|
| 2a | Giovanni Girolami | Giovanni Girolami | Giovanni Girolami |
| 2b–4 | Che intendiamo le galee vinitiane in numero XV si trovano a Civita [?Vechia], surte in porto. E da Genova ci è che l’armata [?franzese], ingrossata assai, [?disegna] andarla a trovare. | We hear that the fifteen Venetian galleys are at Civita [?Vechia], anchored in the harbour. Word from Genoa is that the [?French] fleet, greatly reinforced, [?intends] to go and seek it out. | Dowiadujemy się, że piętnaście weneckich galer stoi na kotwicy w porcie w Civita [?Vechia]. Z Genui donoszą, że znacznie wzmocniona flota [?francuska] [?zamierza] wyruszyć na poszukiwanie floty weneckiej. |
| 4–6 | [?E] poi che decte galee vinitiane furono alla Torre a San Vincenti, sanza fare altro si ritirorono a Piombino, di poi a Civita. | [?And] after the said Venetian galleys reached the tower at San Vincenti, they withdrew to Piombino and then to Civita without taking further action. | [?A] gdy wspomniane weneckie galery dotarły do wieży w San Vincenti, bez dalszych działań wycofały się do Piombino, a potem do Civita. |
| 6–7 | Né si vede che per hora sieno per fare altra factione. Da Roma non ci sono avisi [?molti] [?dì]. | Nor does it appear that they will take further action for now. We have had no news from Rome for [?many] [?days]. | Na razie nie widać też, by miały podjąć dalsze działania. Od [?wielu] [?dni] nie mamy wiadomości z Rzymu. |
| 7–9 | Delle cose di Romagna intendiamo che avanti hieri il duca di Urbino con 300 lance e tre mila cinquecento fanti, lasciato conveniente gvardia in quelli luoghi presi, se ne tornò in Bologna. | As for affairs in Romagna, we hear that the day before yesterday the Duke of Urbino, with 300 lances and three thousand five hundred infantrymen, left a suitable guard in those captured places and returned to Bologna. | Co do spraw regionu Romagna, dowiadujemy się, że przedwczoraj książę Urbino z 300 kopiami i trzema tysiącami pięciuset piechurami, zostawiwszy odpowiednią straż w tych zdobytych miejscach, wrócił do Bolonii. |
| 9–11 | Alcuni credono per timore, e molti altri per pigliare il Bondeno e molti altri luoghi in sul Po. | Some believe it was out of fear, and many others that it was to take Bondeno and many other places along the Po. | Jedni sądzą, że ze strachu, a wielu innych, że po to, by zająć Bondeno i liczne inne miejsca nad Padem. |
| 11 | Di questa parte ne debbe essere la medesima notitia costì. | You should have the same news there on this matter. | Powinniście tam mieć te same wiadomości w tej sprawie. |
| 11–13 | Marcantonio si trova nel Sanese a rasettare le gente e per ancora non si vede a che parte sia per [?volgersi]. | Marcantonio is in Sienese territory reorganizing the troops, and it is still unclear which way he will [?turn]. | Marcantonio przebywa na ziemiach sieneńskich, porządkując oddziały, i wciąż nie widać, w którą stronę się [?zwróci]. |

## V/125 · transcription and raw decipherment

**Clear frame.** `Summario di l[ette]ra d[e] 18 di`. `Bn̄ vale Ex Palatio florentino die 22 Augusti 1510`. Summary of the letter of the 18th. Farewell, from the Florentine palace, 22 August 1510. Streszczenie listu z 18 dnia miesiąca. Bądź zdrów, z pałacu we Florencji, 22 sierpnia 1510 r. Compare the promise of a summary in [letter 36, p. 76](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85) and its [date, p. 78](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=87). The heading and the colophon concern different dates.

```text
1  =. O rr y p aa Q s C 30 d m4 c z theta t1 y1 p =18 crossB theta s Gamma ss m4 p G 32 a0 O delta a0 plus 3 p t1 r0 d s 30 d box a0 O j0 q H aa c
1  .lasomaadiquantonoitiscrivemoa18furingratiareredelafedechehavevainnoiedelabuonadis
2  loop m4 q phi hh p p m0 p tri q 8 q0 box phiLoop hook q yb c bb s b0 hook IX f G Aplus d g Aplus q G hh cc IX g s m4 p tri 20 s tri arch
2  sitionesuaaloa{d/cc}ordoecomenonobstantenonciparessiessoresuficientia{d/cc}con{d/cc}u
3  kk g arch 30 bb x g delta z C hook aa X4 30 plus hh B C hook g ss q 8 aa H C Q s C p tri p a0 r0 box p aa =14 loop g ss
3  rreunotaleefectonondimenochesubitononeraordinatoquantoa{d/cc}adevaeadi14siera
4  y s w C aa ab q ss C G p tri tt y shortPhi g 8 b ss Pi c 20 C loop s Gamma 3 d box X2 z C p1 delta 8 y G i0 m0 plus p1 g ss box
4  mandatodiquioratorea{d/cc}romapierfracescotosinghiefactovifermarequelochevierae
5  w C m0 tt 20 s oo Aplus d q phi d s i0 m0 y1 q0 plus 32 3 p t1 r0 q 8 aa H C aa plus hook IX g Lplus G c bar c bb aa
5  datoloroconmissioneinquelomodocherehavevaordinatodichenoncieancorarespostadi
6  bar d Oplain 3name IX 3 p t1 r0 y s w C arch 30 p ss e q0 box d e f s q0 e cc 30 c z theta wide3 C Oplain y s w Aplus d y1 x f0 s b0 q0 30 b0
6  poipercheciamontecihavevamandatounoaraldoeilpandolfinoscriptoperchemandassimolegentedonote
7  d s m0 s A 8 aa p m4 loop y s q0 20 shortPhi p a0 O G c bar c bb X2 z bb dollar O Q x d s X2 z C 20 s b0 phi r0 plus hook loop
7  inlonbardiatisimandocopiadelarespostafactalilaqualeinfactocontenevachenonsi
8  y s plus G longB g a0 m0 q yb dollar four box R plus 8h x Aplus d 30 x f0 s b0 loop X4 two g G longB q 30 p tri q 8 aa phi y plus IX q tri q
8  mancherebbedeloobligoequandochevolessinolegentesimetterebbonoa{d/cc}ordinemachecio{d/cc}o
9  G r0 theta 20 8 w G tri arch p 20 tail p2 H plus d e y s w G x f0 s m4 d s hh O wide3 ss m4 40 a0 m0 p tri q 8 q0 X2
9  revaricordare{d/cc}uacoselunacheilmandarelegentiinsulapraticadeloa{d/cc}ordofa
10  Pi r0 20 s n ss theta q g delta z C box plus dollar g ss arch 30 C 8 IX delta a0 box c dd 8 A G q Gamma p0 20 hash O e n ss plus dollar g ss
10  cevacontrarioefectoechelieraunotorcifedeesturbareognicosalaltracheliera
11  phi Pi Aplus p theta q 24 s hash G p O tail wave 8 bb 30 c n ss dollar Q f q y s 40 Aplus d y1 aa f0 s b0 B rr Gamma p0 p r0 20 kk g G
11  necessariopensarealasecurtanostraliquapaomancassimodigentebisogniavacorrere
12  q Gamma p0 3 q ss 24 theta 20 m0 aa r0 theta q 20 tail n tt r0 s q0 IX loop dd p m4 phi e y1 q0 plus 30 d IX n tt p1 p y1 20 s y1 e b0
12  ognihorapericolodivariocosetrovandocisituatinelmodochenoicitroviamoconmolte
13  shortPhi arch f tt x box IX alpha wave s c bb s m4 g x Q dollar wide3 q d 24 s hash G dd X4 a0 loop y1 w r0 y1 m4 Lplus p e wave p0
13  piuparoleecircunstantielequalipoipensaretumedesimodavamotiancoraalcuni
14  p tri p1 loop Q dollar g Aplus g s q0 3 q ss t1 z 3 d loop O c Pi ss qq q ?ink
14  a{d/cc}visiqualiessendohoravechisilasceranno[?ink]
15  rr 30 aa bar d 24 8 d e hh tri g Aplus q aa i0 c bb d s wide3 G hash aa delta kk p ss r0 theta p b0 x 20 tail p Aplus p d box w tt y hook IX g
15  sonodipoiperilsu{d/cc}essodiquestainpresadiferraravariatelecoseassaiedaromanoncie
16  ff O box tail y d crossB B rr Gamma p0 q plus 30 d IX tail 8 A Aplus d y1 f0 s b0 d s 20 8 bar g 3 q ss p1 c C dollar y1 aa aa i0 c
16  nulaesemaifubisogniochenoiciserbassimogenteincorpoehoravistolimodidiques
17  C 43 a0 e Q x loop wide3 q tri arch B bb G aa q Gamma p0 20 hash box p tri q Gamma p0 3 q ss
17  topapadelqualesipo{d/cc}ubitarediognicosaea{d/cc}ognihora
```

### V/125 · Italian, English and Polish

| Lines | IT | EN | PL |
|---|---|---|---|
| 1–2 | La [?somma] di quanto noi ti scrivemo a’ 18 fu ringratiare Re de la fede che haveva in noi e de la buona [?dispositione] sua a lo accordo. | The [?substance] of our letter to you of the 18th was to thank the king for his trust in us and his favourable [?attitude] towards an agreement. | W [?skrócie] pisaliśmy ci 18 dnia miesiąca, by podziękować królowi za zaufanie, jakim nas darzył, i za jego przychylne [?nastawienie] do porozumienia. |
| 2–3 | E come, non obstante non ci paressi [?essere] suficienti ad condurre uno tale efecto, non di meno che subito [?si] era ordinato quanto [?accadeva]. | We added that although we doubted our ability to [?bring] this about, the [?necessary] orders [?had] nevertheless been given at once. | Dodaliśmy, że choć wątpiliśmy, czy zdołamy [?doprowadzić] do takiego wyniku, [?potrzebne] zarządzenia [?wydano] jednak natychmiast. |
| 3–5 | E a dì 14 si era mandato di qui oratore ad [?Roma] Pier [?Francesco] Tosinghi, e factovi fermare quelo che vi era, e dato loro conmissione in quelo modo che Re haveva ordinato. | On the 14th we had sent an envoy from here to [?Rome], Pier [?Francesco] Tosinghi. We had the envoy already there stay on and instructed both as the king had ordered. | Dnia 14 wysłaliśmy stąd do [?Rzymu] posła Piera [?Francesca] Tosinghiego. Poleciliśmy pozostać tam dotychczasowemu posłowi i obu udzieliliśmy instrukcji zgodnie z rozkazem króla. |
| 5–7 | Di che non ci è ancora resposta. Di poi, perché [?Ciamonte] ci haveva mandato uno araldo e il Pandolfino scripto perché mandassimo le gente [?dovute] in Lonbardia, ti si mandò copia de la resposta factali. | We still have no reply on this matter. [?Chaumont] then sent us a herald and Pandolfino wrote asking us to send the troops we [?owed] to Lombardy. A copy of the answer given him was sent to you. | Wciąż nie mamy odpowiedzi w tej sprawie. Potem [?Chaumont] przysłał nam herolda, a Pandolfino zwrócił się pisemnie o wysłanie do Lombardii wojsk, do których wystawienia byliśmy [?zobowiązani]. Przesłano ci odpis udzielonej mu odpowiedzi. |
| 7–8 | La quale in facto conteneva che non si mancherebbe de lo obligo, e quando che volessino le gente si metterebbono [?ad] ordine. | In essence we said that we would honour our obligation and have the troops [?ready] whenever they wanted them. | Odpowiedzieliśmy w istocie, że dotrzymamy zobowiązania i postawimy oddziały w [?gotowości], gdy tylko ich zażądają. |
| 8–10 | Ma che ci [?occorreva] ricordare dua cose. L’una, che il mandare le genti in su la pratica de lo accordo faceva contrario efecto, e che li era uno tòrci fede e sturbare ogni cosa. | We also [?needed] to point out two things. First, sending troops while an agreement was being negotiated would have the opposite effect. It would undermine confidence in us and disrupt everything. | Uznaliśmy też za [?konieczne] przypomnieć o dwóch sprawach. Po pierwsze, wysłanie wojsk w trakcie rokowań przyniosłoby odwrotny skutek. Podważyłoby zaufanie do nas i pokrzyżowało wszystkie plany. |
| 10–13 | L’altra, che li era necessario pensare a la securtà nostra, li [?quali] [?se] mancassimo di gente, bisogniava correre ogni hora pericolo di [?varie] cose, trovandoci situati nel modo che noi ci troviamo, con molte più parole e circunstantie le quali [?puoi] pensare tu medesimo. | Second, we had to look to our own security. Given our position, [?we] would, [?if] short of troops, constantly face [?various] dangers. We said much more and gave details you [?can] imagine for yourself. | Po drugie, trzeba było zadbać o nasze bezpieczeństwo. W naszym położeniu [?my] sami, [?gdyby] zabrakło nam wojska, bylibyśmy stale narażeni na [?rozmaite] niebezpieczeństwa. Pisaliśmy o tym obszerniej, podając wiele szczegółów, których sam [?możesz] się domyślić. |
| 13–14 | Davamoti ancora alcuni advisi, quali essendo hora vechi si lasceranno. | We also sent you some news which we shall leave out now that it is out of date. | Przekazaliśmy ci również kilka wiadomości, które dziś pominiemy, bo zdążyły się zdezaktualizować. |
| 15–16 | Sono di poi, per il successo di questa inpresa di Ferrara, variate le cose assai, e da Roma non ci è nula. | The course of the Ferrara campaign has since changed the situation considerably. We have no news from Rome. | Od tego czasu przebieg wyprawy ferraryjskiej znacznie zmienił sytuację. Z Rzymu nie mamy żadnych wiadomości. |
| 16–17 | E se mai fu bisognio che noi ci serbassimo gente in corpo, è hora, visto li modi di questo Papa, del quale si [?può] dubitare di ogni cosa e ad ogni hora. | If ever we needed to keep troops together at our disposal, it is now, given the conduct of this pope. One [?can] suspect him of anything at any moment. | Jeśli kiedykolwiek trzeba nam było trzymać oddziały razem do własnej dyspozycji, to właśnie teraz, zważywszy na postępowanie tego papieża. W każdej chwili [?można] go podejrzewać o wszystko. |

## The thirteen triangular forms

The two Italian models used in EXP19 score up to four letters on each side and either *d* or *cc*. Longer expansions incur the cost of the extra letter. Windows stop at adjacent forks. Here are all choices in order. The reader’s column shows the editorial choice used in the translations. Removing all thirteen words containing a fork from the unmarked tally, including three already marked, leaves 258/284. We retain both alternatives in the machine output.

| Line | Context | Renaissance | Italian | Reader |
|---|---|---|---|---|
| 2 | `aloa…ordo` | cc | cc | cc |
| 2 | `ntia…con` | d | d | d |
| 2 | `con…urre` | d | d | d |
| 3 | `ntoa…adev` | d | cc | cc |
| 4 | `orea…roma` | d | d | d |
| 8 | `onoa…ordi` | cc | cc | d |
| 8 | `ecio…orev` | cc | cc | cc |
| 9 | `dare…uaco` | d | d | d |
| 9 | `eloa…ordo` | cc | cc | cc |
| 14 | `unia…visi` | d | d | d |
| 15 | `ilsu…esso` | cc | cc | cc |
| 17 | `sipo…ubit` | d | d | d |
| 17 | `saea…ogni` | d | d | d |

Both models agree with the reader eleven times. They split on line 3. Both prefer *cc* on line 8 where the construction requires *ad ordine*. This tests the limits of local context after inspection of the reading.

## Comparative witnesses

- [273 §8](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4468), the dispatch of 18 August, records prompt action, the incumbent remaining in Rome and the new envoy departing on the 14th. This supports a positive statement in V/125 line 3 despite the apparent negative in the raw text.
- [271 §§4–6](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4401) explains the request for troops and the pledge to have them ready. [275 §§3–4](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4501) explains why a summary went with the letter of the 22nd. They corroborate the subject and chronology. They cannot resolve every stroke.
- In the second control block below our *secretario nostro* agrees with [271 §7](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4404). The V/136 parallel used for scoring has *decto*. We leave the original score unchanged.

## Reproduce EXP20

Save the [volume VI HTML](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/) locally as `scratch/e20/volume.html`. Run from the repository root. The [results](../data/processed/exp20_machiavelli_1510.json) include SHA-256 digests of the normalized excerpts, with no redistribution of the volume. The tests replay the local stages offline. Set `MACHIAVELLI_VOLUME` to the saved file to repeat the complete comparison during testing.

```powershell
python -u experiments/exp20_machiavelli_1510/run.py scratch/e20/volume.html
```

## Reproduction and limits of validation

Run the following from the repository root.

```powershell
python -u experiments/exp19_machiavelli_1510/run.py
python -u experiments/exp19_machiavelli_1510/contexts.py
```

[Archive of EXP18](exp18_edition.md) · [Local freeze](../experiments/exp18_machiavelli_1510/FREEZE.sha256) · [First pass](../experiments/exp19_machiavelli_1510/changes.txt) · [Second pass](../experiments/exp19_machiavelli_1510/second.txt) · [Full result and input hashes](../data/processed/exp19_machiavelli_1510.json)

The decoder verifies the old freeze, applies the explicit changes to whole sign groups, rejects conflicting values and runs the same table on both targets. The screens used the original and first-pass V/125 labels. No automatic substitution follows from the model scores. The targets were already visible. There is no [pre-run registry entry](https://github.com/dbourdeau/cyphersolver/issues/1023).

**V/136, 5r against 7r.** The three spans retain the 473 reference characters from EXP18. The key examples fall outside these spans. We saw the text when revising the labels. Ignore spaces and stops for scoring, count each unknown as a single question mark, then sum the Levenshtein distances. The 46 edits give 1 − CER of 90.27%, up from 80.13% in EXP18. This includes the expansion of a visible abbreviation. The 98% target is unmet. The comparison measures reconstruction after inspection. It cannot provide blind accuracy. The reference itself may differ from the original, as in *secretario nostro* versus *secretario decto*. EXP17’s 98.73% on short phrases reused examples from key construction.

```text
9b-11a   9 edits / 137 characters
signs  G rr ?lv r 8h x G x f0 s b0 30 c n G hook loop 3 r longB d r aa ?fe q theta G box wide3 theta y plus x y1 p1 r y1 ?r c 24 z C r y1 e b0 20 tail plus rr 30 d s o Aplus g G IX f G phi Pi c hash theta q loop Gamma p0 cc 40 G r =sua =signoria
key    reso?avolerelegentenostrenonsihabbiadi?orireeprimachelemoviamo?spectoamoltecosechesonoinessereciparenecessariosignificareasuasignoria
ref    resolvaavolerelegentenostrenonsihabbiadifferireeprimachelemoviamorispettoamoltecosechesonoinessereciparenecessariosignificareasuasignoria

12b-14a   9 edits / 142 characters
signs  n ss 8 G 20 y1 aa bb g ?eq r0 x s b0 r e aa hash J q box w h 30 30 c n tt q e n G r e m0 g Aplus o G sl n ss theta q i0 c C g b o z C r Pi 8 bb a0 dollar B ss m4 q phi a0 e 32 =. X2 z bb IX d s b0 s a0 G 24 8 d e tail z G bb theta q 30 c n tt
key    trarrecomoditae?valentealdisagioedamnonostrooltrealloesserecontrarioquestoefectoacertadelibirationedelrefactaciintendereperilsecretarionostro
ref    trarrecomoditaequivalentealdisagioedannonostrooltrealloesserecontrarioquestoefectoacertadeliberationedelrefactaciintendereperilsecretariodecto

16b-18a   28 edits / 194 characters
signs  loop Gamma p0 cc 40 sl loop a0 ss q0 dd z C i0 e m0 cc phi plus wide3 q ?seg Gamma p1 G aa i0 c bb Gamma t1 8 ss n ss 43 box 32 =. sl b0 s bb 8 loop plus 3 d y1 p1 r y1 ss Gamma q H X4 s m4 w 20 8 q0 r i0 e O ?sant 3 y1 c n ss q0 3 r t1 G ?bo H aa c bar loop m4 q phi r e X2 8 m0 box o Aplus g G sl b0 s C plus ?come
key    significaconsideradotuctoquellofinechepo?gvirediquestagverratrapapaerecontentarsichehimoviamoragonamentidacordoaquella?hmostradohavere?nadispositionealfarloeesserecontentoche?
ref    significaconsiderandotuctoquellofinechepuoseguirediquestaguerratrailpapaeilrecontentarsichenonmoviamoragionamentidacordoaquellasantitamostrandohaverebonadispositionealfarloeesserecontentochecome
```

## Credit and tools

Jakub Frąckiewicz (@KubaFracek), Historical Cipher Decipherment Laboratory. OpenAI Codex assisted with image comparison, scripts, collation and translations. Python, Pillow and two pre-existing Italian language models were used. The draft identifies this contribution as a check of an existing decipherment. No issue was filed.
