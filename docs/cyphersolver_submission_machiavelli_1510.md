# Florentine dispatches to Niccolò Machiavelli · August 1510

**EXP19 · Contribution for review** · [Open a draft for both entries](https://github.com/dbourdeau/cyphersolver/issues/new?template=solution.yml&title=Partial%20decipherment%20of%20Carte%20Machiavelli%20V%2F134%20and%20V%2F125%20%28August%201510%29&target=Catalogue%202911%20and%202910&documents=BNCF%2C%20Autografi%20Palatini%2C%20Carte%20Machiavelli%20V%2F134%20f.%20230%20%28BNCF0003856982%29%20and%20V%2F125%20f.%20252%20%28BNCF0003856940%29.%20Images%20linked%20in%20the%20edition.&key=86%20provisional%20values%20and%20aligned%20sources%3A%20https%3A%2F%2Fgithub.com%2FKubaFracek%2Fhistorical-cipher-decipherment-lab%2Fblob%2Fmain%2Fdocs%2Fcyphersolver_submission_machiavelli_1510.md%23key&reading=Full%20transcriptions%2C%20line-by-line%20raw%20output%20and%20controls%3A%20https%3A%2F%2Fgithub.com%2FKubaFracek%2Fhistorical-cipher-decipherment-lab%2Fblob%2Fmain%2Fdocs%2Fcyphersolver_submission_machiavelli_1510.md&sentences=V%2F134%20candidate%20reading%2C%20147%20of%20154%20Italian%20tokens%20unmarked%2C%207%20uncertain.%20V%2F125%20decoded%2C%20not%20read.%20IT%2C%20EN%20and%20PL%20with%20matching%20gaps.%20No%20independent%20review.&method=from%20plaintext%20beside%20the%20ciphertext%20%28interlinear%2C%20margin%2C%20clear%20passages%2C%20same%20file%29&prior=Priority%20unknown.%20Related%20letters%20in%20Le%20opere%20VI%2C%20pp.%2072-78.%20Earlier%20partial%20V%2F134%20results%20in%20EXP17.&credit=Jakub%20Fr%C4%85ckiewicz%20%28%40KubaFracek%29&tools=OpenAI%20Codex%2C%20Python%2C%20Pillow%2C%20NumPy%20and%20two%20Italian%20language%20models.%20Retrospective%20control%20only.) · [Blank form](https://github.com/dbourdeau/cyphersolver/issues/new?template=solution.yml) · [Contribution rules](https://github.com/dbourdeau/cyphersolver/blob/main/CONTRIBUTING.md)

The draft links to the texts below. Before sending, check the selected method against the [form](https://github.com/dbourdeau/cyphersolver/blob/main/.github/ISSUE_TEMPLATE/solution.yml). It should identify plaintext beside the ciphertext.

## Target and documents covered

Firenze, Biblioteca Nazionale Centrale di Firenze, Autografi Palatini, Carte Machiavelli. The Dieci report to Machiavelli during his French legation. The catalogue numbers below identify two entries in the same archive. The scope is the cipher on the two rectos, including the three final signs before the farewell on V/134. The clear passages are recorded separately.

| Catalogue | Manuscript | Status proposed | Summary |
|---|---|---|---|
| #2911 | [V/134, carta 1r, f. 230](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856982&azione=showImg), 17 August | Candidate reading for review | A fleet, news from Genoa and Rome, movements in Romagna, and the Duke of Urbino’s return to Bologna. |
| #2910 | [V/125, carta 5r, f. 252](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856940&azione=showImg), 22 August | Decoded, not read | Summary of a letter of the 18th. An envoy, a reply and sending troops occur in the fragments. The position taken remains uncertain. |

Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro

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

## Reading and translations

Punctuation, accents, word division, case and apostrophes are editorial. Every conjecture is in brackets. For a known gap use `[...]` for one missing word or `[... N]` for a lower estimate of N. Gaps of unknown extent are identified below. Clear frames sit outside the counts. The [contribution rules](https://github.com/dbourdeau/cyphersolver/blob/main/CONTRIBUTING.md) concern coherent words. A high proportion of assigned groups alone cannot establish that.

## V/134 · transcription and raw decipherment

**Clear frame, abbreviated.** Opening `Sp… vir etc. Dopo l’ultima de x. … per mano del Pandolphino comparse`, then 2a, then `et di nuovo non haviamo dopo … dirti, salvo`, then 2b. In English, after the last letter via Pandolphino, Giovanni Girolami arrived, and there is no further news to give except what follows. In Polish, po ostatnim liście przekazanym przez Pandolphina przybył Giovanni Girolami i nie ma nic nowego do przekazania poza tym, co następuje. Closing `Bn̄ vale Ex Palatio florentino die xvij Augusti 1510`, signed by the Dieci. Farewell, from the Florentine palace, 17 August 1510. Bądź zdrów, z pałacu we Florencji, 17 sierpnia 1510 r.

The 421 groups comprise 414 key expansions, two quantities, three stops and two unresolved groups. Splitting the overstrike and the blot in line 4 and joining the digits in line 8 changes the denominator from 420.

```text
2a  J q r0 s p0 J tt O oo
2a  giovannigirolami
2b  plus d s b0 s aa r y1
2b  cheintendiamo
3  x longF x g p1 p0 m4 r phi d s ff X4 tt =xv loop n tt r0 30 r IX p1 bb t1 z 3 d hh 8 b0 d s bar 8 C box w f0 30 r0
3  legaleevinitianeinnumeroxvsitrovanoacivitavechisurteinportoedagenova
4  IX g plus O 8 y bb b ss s eq0 g tail d s Gamma tt c hash bb r c hash d aa tail Gamma H r s w 8 O r n tt r0 G O bar d
4  ciechelarmatafranzeseingrossataassaidisegnaandarlaatrovarelapoi
5  plus a0 z b0 longF x g p1 p0 m4 r phi crossB tt 30 r e O C 8 G r hash s p1 s Pi s m4 hash s eq0 r X2 G r e n tt loop theta m4
5  chedectegaleevinitianefuronoallatorreasanvincentisanzafarealtrosiriti
6  tt tt 30 r shortPhi q h B 30 aa bar d r IX p1 bb phi loop t1 a0 plus 24 8 3 q ss loop g 30 24 8 X2 G r e n ss X2 z m4 q
6  roronoapiombinodipoiacivitanesivedecheperhorasienoperfarealtrafactio
7  phi =. w tt y hook IX rr 30 r p1 loop y1 e n ?ink =. a0 e x 20 tail aa tt y Gamma H d s b0 s aa r y1 plus
7  ne.daromanoncisonoavisimolt[?ink].dellecosediromagnaintendiamoche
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
13  ?f1 8 loop
13  [?f1]rsi
```

### V/134 · Italian, English and Polish

| Lines | IT | EN | PL |
|---|---|---|---|
| 2a | Giovanni Girolami | Giovanni Girolami | Giovanni Girolami |
| 2b–4 | Che intendiamo le galee vinitiane in numero XV si trovano a Civita [?Vechia], surte in porto. E da Genova ci è che l’armata [?franzese], ingrossata assai, [?disegna] andarla a trovare [?là]. | We hear that the fifteen Venetian galleys are at Civita [?Vechia], anchored in the harbour. Word from Genoa is that the [?French] fleet, greatly reinforced, [?intends] to go and seek it out [?there]. | Dowiadujemy się, że piętnaście weneckich galer stoi na kotwicy w porcie w Civita [?Vechia]. Z Genui donoszą, że znacznie wzmocniona flota [?francuska] [?zamierza] wyruszyć [?tam] na poszukiwanie floty weneckiej. |
| 4–6 | Poi che decte galee vinitiane furono alla Torre a San Vincenti, sanza fare altro si ritirorono a Piombino, di poi a Civita. | After the said Venetian galleys reached the tower at San Vincenti, they withdrew to Piombino and then to Civita without taking further action. | Gdy wspomniane weneckie galery dotarły do wieży w San Vincenti, bez dalszych działań wycofały się do Piombino, a potem do Civita. |
| 6–7 | Né si vede che per hora sieno per fare altra factione. Da Roma non ci sono avisi [?molti]. | Nor does it appear that they will take further action for now. There is [?little] news from Rome. | Na razie nie widać też, by miały podjąć dalsze działania. Z Rzymu jest [?niewiele] wiadomości. |
| 7–9 | Delle cose di Romagna intendiamo che avanti hieri il duca di Urbino con 300 lance e tre mila cinquecento fanti, lasciato conveniente gvardia in [?quelli] luoghi presi, se ne tornò in Bologna. | As for affairs in Romagna, we hear that the day before yesterday the Duke of Urbino, with 300 lances and three thousand five hundred infantrymen, left a suitable guard in [?those] captured places and returned to Bologna. | Co do spraw Romanii, dowiadujemy się, że przedwczoraj książę Urbino z 300 kopiami i trzema tysiącami pięciuset piechurami, zostawiwszy odpowiednią straż w [?tych] zdobytych miejscach, wrócił do Bolonii. |
| 9–11 | Alcuni credono per timore, e molti altri per pigliare il Bondeno e molti altri luoghi in sul Po. | Some believe it was out of fear, and many others that it was to take Bondeno and many other places along the Po. | Jedni sądzą, że ze strachu, a wielu innych, że po to, by zająć Bondeno i liczne inne miejsca nad Padem. |
| 11 | Di questa parte ne debbe essere la medesima notitia costì. | You should have the same news there on this matter. | Powinniście tam mieć te same wiadomości w tej sprawie. |
| 11–13 | Marcantonio si trova nel Sanese a rasettare le gente e per ancora non si vede a che parte sia per [?volgersi]. | Marcantonio is in Sienese territory reorganizing the troops, and it is still unclear which way he will [?turn]. | Marcantonio przebywa na ziemiach sieneńskich, porządkując oddziały, i wciąż nie widać, w którą stronę się [?zwróci]. |

**Word audit.** 147 of 154 Italian positions (95.45%) are unmarked under this segmentation. Count whitespace-delimited tokens, including XV and 300, and count both names in 2a. Seven words remain uncertain, including the two containing bracketed groups in the raw text. Removing the two quantities and both names gives 143/150 (95.33%). One additional doubtful word would bring the main count to 146/154 (94.81%). This is a candidate for review under the 95% rule. We retain the partial research status pending verification. No 100% reading is claimed.

| Lines | Raw span | Editorial uncertainty |
|---|---|---|
| 3 | vechi | The proposed place name supplies a final a. The two open arches following the i give *su* in *surte*, also found in *in sul Po*. |
| 4 | franzese | The middle group is overwritten. Compare V/130 line 11. |
| 4 | disegna | The blackened group leaves the end of a crossed descender visible. |
| 4 | la | A deictic *là* would point back to the harbour. The attachment to *trovare* remains uncertain. |
| 7 | molt[?ink] | The ending is indistinct. The number of reports from Rome is uncertain. |
| 9 | quelli | The small loop meets the next sign. |
| 12–13 | vol[?f1]rsi | The descender from the preceding line reaches the superscript. A reading as f0 would give *ge*. |

**Cross-checks.** The nine groups in 2a give `gi o va n ni gi ro la mi`. Compare [V/135](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856986&azione=showImg) and [V/124](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856932&azione=showImg) with the parallel correspondence printed in *Le opere*, VI, [p. 72](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=81) and [p. 76](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85). The sequence names a person. The date appears below the cipher. [Page 77](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=86) independently places Marcantonio in the Sienese territory and mentions San Vincenzio and the fleet. This supports the context but supplies no new key entries. Line 7 distinguishes `da roma` from `delle cose di romagna`. No ownership of the galleys is established.

The critical parallels are visible in [V/130](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856958&azione=showImg). Compare the published letter on [p. 94](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=103) and [p. 95](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=104). For the quantities compare [V/124, 1v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856933&azione=showImg) and [p. 78](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=87). A separate letter on [p. 74](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=83) uses a similar phrase for the news already known to the recipient. The subject of that report differs.

## V/125 · transcription and raw decipherment

**Clear frame.** `Summario di l[ette]ra d[e] 18 di`. `Bn̄ vale Ex Palatio florentino die 22 Augusti 1510`. Summary of the letter of the 18th. Farewell, from the Florentine palace, 22 August 1510. Streszczenie listu z 18 dnia miesiąca. Bądź zdrów, z pałacu we Florencji, 22 sierpnia 1510 r. Compare the promise of a summary in [letter 36, p. 76](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85) and its [date, p. 78](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=87). The heading and the colophon concern different dates.

628 key expansions, two literals and 77 unknown groups in 707 positions. EXP18 counted 709 before the joins in lines 15 and 17. The opening sign is tentatively a stop.

```text
1  =. O rr y ?p aa tail s C 30 d m4 c z theta t1 y1 ?p =18 ?bar theta s Gamma ss m4 ?p G 32 a0 O delta a0 plus 3 ?p t1 r0 d s 30 d box a0 O ?y0 q H aa c
1  .lasoma[?p]disentonoitiscrivemo[?p]18[?bar]ringrati[?p]reredelafedecheh[?p]vevainnoiedela[?y0]onadis
2  loop m4 q phi bb ?p ?p m0 ?p ?tri q 8 q0 box ?w1 hook q ?y c bb s b0 hook IX f G ?A4 d ?u Aplus q G hh cc IX g s m4 ?p ?tri 20 s ?tri ?n
2  sitioneta[?p][?p]lo[?p][?tri]ordoe[?w1]nono[?y]stantenoncipare[?A4]i[?u]ssoresuficienti[?p][?tri]con[?tri][?n]
3  ?kk g arch 30 bb x g delta z C hook aa X4 30 plus hh B C hook g ss q 8 aa H C q s C ?p ?tri ?p a0 r0 box ?p aa ?i4 loop g ss
3  [?kk]eunotaleefectonondimenochesubitononeraordinatoonto[?p][?tri][?p]devae[?p]di[?i4]siera
4  y s w C aa ?db q ss C G ?p ?tri ?ppStar y shortPhi g 8 b ss Pi c 20 C loop s Gamma 3 d box X2 z C p1 delta 8 y G i0 m0 plus p1 g ss box
4  mandatodi[?db]oratore[?p][?tri][?ppStar]mapierfracescotosinghiefactovifermarequelochevierae
5  w C m0 tt 20 s oo Aplus d q phi d s i0 m0 y1 q0 plus 32 3 ?p t1 r0 q 8 aa H C aa plus hook IX g Lplus G c bar c bb aa
5  datoloroconmissioneinquelomodochereh[?p]vevaordinatodichenoncieancorarespostadi
6  bar d ?O 3 IX 3 ?p t1 r0 y s w C arch 30 ?p ss ?c1 q0 box d ?c1 f s q0 ?c1 cc 30 c z theta wide3 C ?O y s w Aplus d y1 x f0 s b0 q0 30 b0
6  poi[?O]hcih[?p]vevamandatouno[?p]ra[?c1]doei[?c1]pando[?c1]finoscripto[?O]mandassimolegentedonote
7  d s m0 s A 8 aa ?p m4 ?u y s q0 20 shortPhi ?p a0 O G c bar c bb X2 z bb dollar O Q x d s X2 z C 20 s b0 phi r0 plus hook loop
7  inlonbardi[?p]ti[?u]mandocopi[?p]delarespostafactalilaqualeinfactocontenevachenonsi
8  y s plus G longB g a0 m0 q r dollar y box R plus 8h x Aplus d 30 x f0 s b0 loop X2 ?tri g G longB q 30 ?p ?tri q 8 aa phi y plus IX q ?tri q
8  mancherebbedelooalimaequandochevolessinolegentesifa[?tri]erebbono[?p][?tri]ordinemachecio[?tri]o
9  G r0 theta 20 8 w G ?tri arch ?p 20 tail p2 H plus d ?c1 y s w G x f0 s m4 d s bb O wide3 ss m4 40 a0 m0 ?p ?tri q 8 q0 X2
9  revaricordare[?tri]u[?p]coselunachei[?c1]mandarelegentiintalapraticadelo[?p][?tri]ordofa
10  Pi r0 20 s n ss theta q g delta z C box plus dollar g ss arch 30 C 8 IX delta a0 box c dd 8 A G q Gamma p0 20 hash O ?c1 n ss plus dollar g ss
10  cevacontrarioefectoechelieraunotorcifedeesturbareognicosala[?c1]tracheliera
11  phi Pi Aplus ?p theta q 24 s hash G ?p O ?4 wave 8 bb 30 c n ss dollar Q f q y s 40 Aplus d y1 aa f0 s b0 B rr Gamma p0 ?p r0 20 ?kk g G
11  necess[?p]riopensare[?p]la[?4]curtanostraliquapaomancassimodigentebisogni[?p]vaco[?kk]ere
12  q Gamma p0 3 q ss 24 theta 20 m0 aa r0 theta q 20 tail n tt r0 s q0 IX loop dd ?p m4 phi ?c1 y1 q0 plus 30 d IX n tt p1 ?p y1 20 s ?x b0
12  ognihorapericolodivariocosetrovandocisitu[?p]tine[?c1]modochenoicitrovi[?p]mocon[?x]te
13  ?p arch f tt x box IX ?B wave s c bb s m4 g x Q dollar ?7 q d 24 s hash G dd X4 a0 loop y1 w r0 y1 m4 Lplus ?p ?c1 wave p0
13  [?p]uparoleeci[?B]cunstantielequali[?7]oipensaretumedesimodavamotiancora[?p][?c1]cuni
14  ?p ?tri p1 loop Q dollar g Aplus g s q0 3 q ss t1 z 3 d loop O c Pi ss q q q ?ink
14  [?p][?tri]visiqualiessendohoravechisilasceraooo[?ink]
15  rr 30 aa bar d 24 8 d ?c1 hh ?tri g Aplus q aa i0 c bb d s wide3 G hash aa delta ?kk ?p ss r0 theta ?p b0 x 20 tail ?p Aplus ?p d box w tt y hook IX g
15  sonodipoiperi[?c1]su[?tri]essodiquestainpresadife[?kk][?p]ravari[?p]telecose[?p]ss[?p]iedaromanoncie
16  ff O box Q y d crossB B rr Gamma p0 q plus 30 d IX Q 8 hash Aplus d y1 f0 s b0 d s 20 8 bar g 3 q ss p1 c C dollar y1 aa aa i0 c
16  nulaequamaifubisogniochenoiciquarsassimogenteincorpoehoravistolimodidiques
17  C 43 a0 ?c1 Q x loop 3 q ?tri arch B bb G aa q Gamma p0 20 hash box ?p ?tri q Gamma p0 3 q ss
17  topapade[?c1]qualesiho[?tri]ubitarediognicosae[?p][?tri]ognihora
```

### V/125 · Italian, English and Polish

| Lines | IT | EN | PL |
|---|---|---|---|
| 1 | La soma [...] noi ti scrivemo [?a] 18 [...] [?ringratiare] re de la fede che [?haveva] in noi e de la [...] | The substance [...] we wrote to you [?on] the 18th [...] to [?thank] the king for the trust he [?had] in us and for the [...] | Treść [...] pisaliśmy do ciebie [?dnia] 18 [...] [?podziękować] królowi za zaufanie, które w nas [?pokładał], i za [...] |
| 2 | [...] lo [?acordo] [...] non ci pare [...] | [...] the [?agreement] [...] it does not seem to us [...] | [...] [?porozumienie] [...] nie wydaje nam się [...] |
| 3 | [...] uno tale efecto, non di meno che subito non era ordinato [...] [?acadeva] e [?a] dì [...] si era | [...] such an effect, nevertheless that it had not been ordered immediately [...] [?happened] and [?on] the day [...] had been | [...] taki skutek, jednak że nie zarządzono tego natychmiast [...] [?zdarzyło się] i [?w] dniu [...] został |
| 4 | mandato di [...] oratore [?ad] [?Roma] Pier [?Francesco] Tosinghi e facto vi fermare quelo che vi era e | sent from [...] as envoy [?to] [?Rome], Pier [?Francesco] Tosinghi, and caused the one who was there to stay and | wysłany z [...] jako poseł [?do] [?Rzymu] Pier [?Francesco] Tosinghi, a temu, który tam był, kazano pozostać i |
| 5 | dato loro conmissione in quelo modo che re [?haveva] ordinato, di che non ci è ancora resposta. Di | given them instructions as the king [?had] ordered, for which we still have no reply. | dano im instrukcje, jak [?nakazał] król. Wciąż nie mamy na to odpowiedzi. |
| 6–7 | poi [...] ci [?haveva] mandato uno [?araldo] e [?il] [?Pandolfino] scripto [...] mandassimo le gente [...] in [?Lonbardia]. Ti [...] mando [?copia] de la resposta facta li, la quale in facto conteneva che non si | Then [...] [?had] sent us a [?herald] and [?the] [?Pandolfino] wrote [...] we should send the troops [...] to [?Lombardy]. I [...] send you a [?copy] of the reply made to him, which in effect said that one would not | Potem [...] [?wysłał] nam [?herolda] i [?ów] [?Pandolfino] napisał [...] mielibyśmy wysłać wojsko [...] do [?Lombardii]. Tobie [...] posyłam [?kopię] udzielonej mu odpowiedzi, z której w istocie wynikało, że nie |
| 8 | mancherebbe [...] e quando che volessino le gente si [?facerebbono] [...] ordine, ma che [...] | fail [...] and when they wanted the troops, they [?would act] [...] order, but that [...] | zawiedzie [...] a gdyby chcieli wojska, [?postąpiliby] [...] rozkaz, ale że [...] |
| 9–10 | [...] ricordare [?dua] cose, l’una che [?il] mandare le genti in [?tala] pratica de lo [?acordo] faceva contrario efecto e che li era uno [...] fede e sturbare ogni cosa, [?l’altra] che li era | [...] recall [?two] things, one being that [?the] sending of troops in [?such] negotiations over the [?agreement] had the opposite effect and that it was a [...] faith and disrupt everything, [?the other] that it was | [...] przypomnieć [?dwie] rzeczy, po pierwsze, że [?to] wysłanie wojsk w [?takich] rokowaniach o [?porozumieniu] miało odwrotny skutek i że było to [...] wiary i zakłócić wszystko, [?po drugie], że było |
| 11 | [?necessario] pensare [?a] la [?sicurtà] nostra [...] mancassimo di gente [?bisogniava] [?correre] | [?necessary] to think [?of] our [?safety] [...] we lacked troops, one [?needed] to [?run] | [?konieczne] myśleć [?o] naszym [?bezpieczeństwie] [...] brakowało nam wojska, [?należało] [?biec] |
| 12 | ogni hora pericolo di [?vario] cose, trovandoci [?situati] [?nel] modo che noi ci [?troviamo] [...] | at all times the risk of [?various] things, being [?situated] [?in] the position in which we [?find ourselves] [...] | w każdej chwili ryzyko [?różnych] zdarzeń, będąc [?położeni] [?w] sytuacji, w której się [?znajdujemy] [...] |
| 13 | [...] parole e [?circunstantie] le quali [?poi] pensare tu medesimo. Davamoti ancora [?alcuni] | [...] words and [?circumstances] which you [?can] consider yourself. We also gave you [?some] | [...] słowa i [?okoliczności], które [?możesz] rozważyć sam. Przekazywaliśmy ci także [?pewne] |
| 14 | [?advisi] quali essendo hora vechi si [?lasceranno] [...] | [?reports] which, being old by now, [?will be left] [...] | [?wiadomości], które, jako już stare, [?zostaną pominięte] [...] |
| 15 | Sono di poi per [?il] [?sucesso] di questa inpresa di [?Ferrara] [?variate] le cose [?assai], e da Roma non ci è | Since then, through [?the] [?outcome] of this undertaking at [?Ferrara], things [?changed] [?greatly], and from Rome there is | Od tego czasu przez [?ten] [?wynik] wyprawy pod [?Ferrarę] sprawy [?zmieniły się] [?znacznie], a z Rzymu nie ma |
| 16–17 | nula e qua mai fu bisognio che noi ci [...] gente in corpo e hora visto li modi di questo papa [?del] quale si [?ha] [?dubitare] di ogni cosa e [?ad] ogni hora. | nothing and here there was ever a need for us [...] troops in a body and now having seen the ways of this pope, [?of] whom one [?has] to be [?wary] in everything and [?at] all times. | nic i tutaj była zawsze potrzeba, abyśmy [...] wojsko razem, a teraz, widząc postępowanie tego papieża, [?wobec] którego [?trzeba] [?zachować ostrożność] we wszystkim i [?o] każdej porze. |

**Fragment inventory.** 203 unmarked Italian tokens and 45 provisional readings. The 24 bare gaps in the table all have extent unknown. They mark breaks in the argument and may span parts of words. No reliable denominator or continuous translation is available. The [letter of 18 August, pp. 72–74](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=81) provides context for the embassy and the request for troops. The raw form *Fracesco* lacks an n. A [later letter to Pier Francesco Tosinghi](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=149) supports the name only. The final code 43 also appears twice in V/130. The antecedents and the timing of the request for troops remain uncertain.

**Exploratory diagnostics.** See the [scores](../data/processed/exp19_context.json) and [method](../experiments/exp19_machiavelli_1510/contexts.py). In both screens use up to four known characters on each side, stopping at other holes. Two Italian models score each substitution. Compare the largest summed score with the maximum over candidates for equal-size random sets of unknown positions, sampling without replacement within a draw. Seed 20261215. Repeated contexts weaken exchangeability.

- EXP18 labels, 19,999 draws. Rank the local log score after subtracting the scores of the left flank, expansion and right flank in isolation. Standardize the ranks by candidate across positions and average the models. The alphabet and existing expansions compete. The signs `?E` and `?S` favour *s* and *fe* (Bonferroni p = 0.01045 and 0.00275 across 11 labels). The first pass associates them with existing signs.
- First-pass labels, 99,999 draws. Restrict candidates to letters, normalize their relative model weights per position, centre on the pool and average the models. For `?c1` and `?p` both favour *l* and *a* (adjusted p = 0.00035 and 0.00465 across five labels). With a wider sensitivity factor of 85 covering the 44 earlier tests, 16 reported here and 25 exploratory comparisons, the results become 0.00595 and 0.07905. This sensitivity check cannot correct for all decisions made during collation. Both labels remain unresolved. The triangle fails both screens.

## Published before?

Unknown for the complete cipher texts. Related correspondence is in print. EXP17 already described parts of V/134 in this repository. No claim of priority or independent reviewer grade is made.

## How to credit and tools

Jakub Frąckiewicz (@KubaFracek), Historical Cipher Decipherment Laboratory, EXP19. OpenAI Codex assisted with image inspection, transcription, alignment, code, readings and translations. Python, Pillow, NumPy and the lab’s Italian models were used. This is a working contribution for human review. No upstream submission has been made.
