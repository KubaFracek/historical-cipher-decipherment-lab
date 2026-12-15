# Florentine dispatches to Niccolò Machiavelli · August 1510

> **Archived EXP18 text.** Use the [revised edition and submission draft](cyphersolver_submission_machiavelli_1510.md) for review. The earlier analysis and draft below are retained for reproducibility.

**Partial contribution for review** · [Open a draft for both entries](https://github.com/dbourdeau/cyphersolver/issues/new?template=solution.yml&title=Partial%20decipherment%20of%20Carte%20Machiavelli%20V%2F134%20and%20V%2F125%20%28August%201510%29&target=Catalogue%202911%20and%202910&documents=BNCF%2C%20Autografi%20Palatini%2C%20Carte%20Machiavelli%20V%2F134%20f.%20230%20%28BNCF0003856982%29%20and%20V%2F125%20f.%20252%20%28BNCF0003856940%29.%20Images%20linked%20in%20the%20edition.&key=72%20provisional%20values%20and%20aligned%20sources%3A%20https%3A%2F%2Fgithub.com%2FKubaFracek%2Fhistorical-cipher-decipherment-lab%2Fblob%2Fmain%2Fdocs%2Fcyphersolver_submission_machiavelli_1510.md%23key&reading=Full%20transcriptions%2C%20line-by-line%20raw%20output%20and%20controls%3A%20https%3A%2F%2Fgithub.com%2FKubaFracek%2Fhistorical-cipher-decipherment-lab%2Fblob%2Fmain%2Fdocs%2Fcyphersolver_submission_machiavelli_1510.md&sentences=V%2F134%20read%20in%20part%20%28Romagna%20and%20the%20Duke%20of%20Urbino%29.%20V%2F125%20decoded%2C%20not%20read%20%28sending%20troops%29.%20Italian%2C%20English%20and%20Polish%20fragments%20with%20corresponding%20gaps%20in%20the%20linked%20edition.%20Neither%20meets%20the%2095%25%20threshold.&method=from%20plaintext%20beside%20the%20ciphertext%20%28interlinear%2C%20margin%2C%20clear%20passages%2C%20same%20file%29&prior=Priority%20unknown.%20Related%20letters%20in%20Le%20opere%20VI%2C%20pp.%2072-78.%20Earlier%20partial%20V%2F134%20results%20in%20EXP17.&credit=Jakub%20Fr%C4%85ckiewicz%20%28%40KubaFracek%29&tools=OpenAI%20Codex%2C%20Python%2C%20Pillow%2C%20NumPy%20and%20two%20Italian%20language%20models.%20Retrospective%20control%20only.) · [Blank form](https://github.com/dbourdeau/cyphersolver/issues/new?template=solution.yml) · [Contribution rules](https://github.com/dbourdeau/cyphersolver/blob/main/CONTRIBUTING.md)

The draft links to the texts below. Before sending, check the selected method against the [form](https://github.com/dbourdeau/cyphersolver/blob/main/.github/ISSUE_TEMPLATE/solution.yml). It should identify plaintext beside the ciphertext.

## Target and documents covered

Firenze, Biblioteca Nazionale Centrale di Firenze, Autografi Palatini, Carte Machiavelli. The Dieci report to Machiavelli during his French legation. The catalogue numbers below identify two entries in the same archive. The scope is the cipher on the two rectos, including the three final signs before the farewell on V/134. The clear passages are recorded separately.

| Catalogue | Manuscript | Status proposed | Summary |
|---|---|---|---|
| #2911 | [V/134, carta 1r, f. 230](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856982&azione=showImg), 17 August | Read in part | A fleet, news from Genoa and Rome, movements in Romagna, and the Duke of Urbino’s return to Bologna. |
| #2910 | [V/125, carta 5r, f. 252](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856940&azione=showImg), 22 August | Decoded, not read | Summary of a letter of the 18th. An envoy, a reply and sending troops occur in the fragments. The position taken remains uncertain. |

Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro

## How the key was obtained

**From plaintext beside the ciphertext** (same file and interlinear cleartext). The 72 entries are proposed alignments. Each expands the same way everywhere, but a shape can still be mistranscribed or incorrectly split. See the [complete sign-by-sign derivations](../experiments/exp18_machiavelli_1510/anchors.txt) and [doubts by line and sign](NOTES.md). The analyst inspected enlarged images and used context when coding the signs. This tests that particular collation. An independent transcription is still needed.

- [V/136, 5r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856990&azione=showImg) with [7r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856994&azione=showImg) and [7v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856995&azione=showImg) supplies partial parallels. Count from the salutation. The parallel jumps after *secretario decto* to *significa*. The intervening text was excluded. [5v](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856991&azione=showImg) has no continuous parallel here. The recurring group `aa tt y Gamma H` on the verso is a shape comparison only.
- [V/130, 14r](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856958&azione=showImg) supplies interlinear readings. Count cipher rows only. Hand attribution is outside this test.
- The labels are local, case sensitive and independent of EXP17. A numeral in a label can denote a stroke or loop. Each `?` prefix flags an unresolved group. Brackets preserve it verbatim in the raw text. Dots, abbreviations and overstrikes can defeat segmentation. No target-only value was added.

## Key

An address such as `136:2-3` refers to V/136, 5r, lines 2–3. Multiple alignments on one line are listed once here. A single witness is weak evidence.

| Sign | Expansion | Aligned lines |
|---|---|---|
| `20` | co | 136:7, 136:11, 136:21, 136:9 |
| `24` | pe | 136:3, 136:4, 136:20 |
| `3` | h | 136:2, 136:3, 136:5, 136:19 |
| `30` | no | 136:5, 136:7, 136:8, 136:9, 136:11, 136:12, 136:18, 136:20, 130:1, 130:5, 130:15 |
| `40` | ca | 136:8, 136:11, 130:3, 130:15 |
| `8` | r | 136:4, 136:5, 136:7, 136:9, 136:11, 136:18, 136:19, 136:20, 136:21, 130:7, 130:15 |
| `8h` | vo | 136:8 |
| `A` | ba | 136:19 |
| `B` | bi | 136:12 |
| `C` | to | 136:2, 136:3, 136:4, 136:4-5, 136:5, 136:6, 136:8, 136:20 |
| `G` | re | 136:2, 136:3, 136:4, 136:6, 136:7, 136:8, 136:11, 136:19, 136:20, 136:21 |
| `Gamma` | g | 136:8, 136:12 |
| `H` | na | 136:5 |
| `IX` | ci | 136:5, 136:6, 136:9, 136:18, 136:19, 130:1, 130:7 |
| `J` | gi | 130:3 |
| `O` | la | 136:3, 136:5, 136:7, 136:20, 130:1, 130:7, 130:15 |
| `Pi` | ce | 136:7, 136:11, 130:1, 136:9 |
| `Q` | qua | 136:2 |
| `X2` | fa | 136:4, 136:6, 136:8 |
| `X4` | me | 136:7, 130:3 |
| `a0` | de | 136:2, 136:2-3, 130:3, 130:15 |
| `aa` | di | 136:3, 136:4, 136:7, 136:8, 136:9, 136:12, 136:19, 136:20, 136:21, 130:1, 130:5, 130:7, 136:11 |
| `arch` | u | 136:5 |
| `b` | f | 136:3 |
| `b0` | te | 136:2, 136:5, 136:6, 136:7, 136:11, 136:21, 130:15 |
| `bar` | po | 136:3, 136:4, 136:5, 136:12 |
| `bb` | ta | 136:3, 136:4, 136:5, 136:21, 130:1, 130:3, 130:7, 130:15 |
| `box` | e | 136:2, 136:3, 136:5, 136:6, 136:7, 136:11, 136:19, 130:1, 130:15 |
| `c` | s | 136:2, 136:3, 136:4, 136:5, 136:7, 136:11, 136:12, 136:19, 136:20, 130:1, 130:3, 130:15 |
| `c0` | bo | 136:9 |
| `c2` | du | 136:18 |
| `d` | i | 136:2, 136:3, 136:5, 136:6, 136:8, 136:11, 136:12, 136:18, 136:19, 136:20, 136:21, 130:15 |
| `dd` | tu | 136:2 |
| `delta` | fe | 136:3 |
| `dollar` | li | 136:18 |
| `e` | l | 136:2, 136:2-3, 136:6, 136:7, 136:8, 136:21, 130:15 |
| `f` | pa | 136:18, 136:19, 136:20, 130:15 |
| `f0` | ge | 136:2-3, 136:6, 136:11, 130:5 |
| `ff` | nu | 136:4-5 |
| `g` | e | 136:2, 136:5, 136:19, 136:21 |
| `h` | m | 136:19 |
| `hash` | sa | 136:4, 136:12 |
| `hook` | non | 136:4, 136:8, 136:11 |
| `i0` | que | 136:6, 136:7, 136:11, 136:20, 130:1, 130:3, 130:15 |
| `loop` | si | 136:2, 136:4, 136:6, 136:20, 130:3, 136:9 |
| `m0` | lo | 136:3, 136:4, 136:5, 136:6, 136:7, 136:19, 136:20, 136:21 |
| `m4` | ti | 136:2-3, 136:4, 136:6, 136:7, 136:19, 130:1, 136:18 |
| `n` | t | 136:5, 136:7 |
| `oo` | mi | 136:20, 130:15, 136:9 |
| `p0` | ni | 136:7, 136:8, 130:15 |
| `p1` | vi | 136:2, 136:3, 136:9, 136:19, 130:7 |
| `p2` | lu | 136:6, 136:7 |
| `phi` | ne | 136:5, 136:7, 136:9, 136:11, 136:12, 136:18, 136:19, 136:20, 136:21, 130:1, 130:3 |
| `plus` | che | 136:4, 136:6, 136:7, 136:9, 136:19, 136:21 |
| `q` | o | 136:3, 136:7, 136:9, 136:11, 136:19, 136:20, 130:1, 130:3 |
| `q0` | do | 136:2, 136:3, 136:8, 136:21, 136:18 |
| `r` | a | 136:3, 136:4, 136:5, 136:6, 136:8, 136:9, 136:18, 136:19, 136:11 |
| `r0` | va | 130:5 |
| `rr` | so | 136:2, 136:5, 136:6, 136:7, 136:12, 136:20, 130:15 |
| `s` | n | 136:2, 136:2-3, 136:3, 136:5, 136:6, 136:7, 136:8, 136:11, 136:21, 130:15, 136:9 |
| `sl` | con | 136:5, 136:18 |
| `ss` | ra | 136:3, 136:5, 136:7, 130:1, 136:9 |
| `t1` | ve | 136:2, 136:4, 136:4-5, 136:7, 136:19, 130:15, 136:11 |
| `tail` | se | 136:8, 136:18 |
| `theta` | ri | 136:2, 136:3, 136:4, 136:5, 136:11 |
| `tt` | ro | 136:19, 130:15 |
| `w` | da | 136:2, 136:9, 136:18, 136:20, 136:21 |
| `wave` | cu | 136:8 |
| `x` | le | 136:2-3, 136:5, 136:8 |
| `y` | ma | 136:2, 136:8, 136:19, 130:3, 130:7, 130:15 |
| `y1` | mo | 136:3, 136:6, 136:7, 136:8, 136:18, 136:11 |
| `z` | c | 136:2, 136:3, 136:4, 136:5, 136:6, 136:7, 136:8, 136:19 |

## Reproduction and limits of validation

From the repository root, using the checked-in language models for the second command only, run

~~~powershell
python -u experiments/exp18_machiavelli_1510/run.py
python -u experiments/exp18_machiavelli_1510/variants.py
~~~

[Freeze file](../experiments/exp18_machiavelli_1510/FREEZE.sha256) SHA-256 `9c31a317b275b75eb9708d63ccad2cb4058060300e116dc1ad5a78dfb5c75c3a`. This local freeze covers the decoder, anchors, controls and V/134. V/125 was transcribed separately and processed with that same key. Both images were available. [Replay data](../data/processed/exp18_machiavelli_1510.json) · [Control signs and reference](../experiments/exp18_machiavelli_1510/control.txt) · [V/125 signs](../experiments/exp18_machiavelli_1510/v125.txt).

The three V/136 spans exclude the phrases fitted as anchors. Both sides were available during alignment. The earlier EXP17 score of 98.73% on 158 letters reused key examples including *a nocte* and *di hora in hora*. It cannot establish generalization. No [registry timestamp](https://github.com/dbourdeau/cyphersolver/issues/1023) preceded EXP18 either. **Retrospective control only.** Prospective validation requires different material reserved before inspection and a public pre-run commitment.

The reference is the analyst’s normalized reading of the parallel. Drop spaces, leave spelling differences intact and score each unresolved group as one `?`. Sum blockwise Levenshtein distances. The **94 edits in 473 reference characters** give CER 19.87% and 1 − CER 80.13%. These errors combine transcription, segmentation, alignment and key errors. A group can stand for several letters.

~~~text
5r 9b-11a   32/137 edits   11 uncertain groups
key  reso?avolerelegentenostrenonsihabiiadi?oriree?rimachele?viamo?spectoamoltecoseche?noin???reciparenecessariosigni?carea?
ref  resolvaavolerelegentenostrenonsihabbiadifferireeprimachelemoviamorispettoamoltecosechesonoinessereciparenecessariosignificareasuasignoria

5r 12b-14a   16/142 edits   8 uncertain groups
key  trarrecomoditae?valentealdisagioedamnonostrooltrealloe??recontrarioquestoe??ctoacertadelibirationedel??factaciintendereperilsecretario?tro
ref  trarrecomoditaequivalentealdisagioedannonostrooltrealloesserecontrarioquestoefectoacertadeliberationedelrefactaciintendereperilsecretariodecto

5r 16b-18a   46/194 edits   13 uncertain groups
key  signi?caconsideradotuctoquello?neche??gvirediquestagverratra?e??contentarsichehimoviamo?gonamentidacordoaquella?hmostradohavere?nadispositionealfarloe??recontentoche?
ref  significaconsiderandotuctoquellofinechepuoseguirediquestaguerratrailpapaeilrecontentarsichenonmoviamoragionamentidacordoaquellasantitamostrandohaverebonadispositionealfarloeesserecontentochecome
~~~

## Reading and English translation

Italian spacing, case, punctuation, accents and apostrophes are editorial. Each `[?word]` is a conjecture excluded from the count of unmarked words. `[...]` counts one missing word where its extent is known. `[... N]` estimates a minimum of N. A bare gap of unknown extent is identified below. Translations preserve the order and number of marks. Clear formulas, including the Latin subscriptions, do not enter the cipher counts. The [95% rule](https://github.com/dbourdeau/cyphersolver/blob/main/CONTRIBUTING.md) requires words that make sense in sentences. Neither document meets that standard.

## V/134 · transcription and raw decipherment

420 groups, including 22 flagged occurrences across 17 unresolved labels. Odd rows of each pair give the signs. Even rows are the exact mechanical output. Read each pair horizontally. Spaces separate sign groups, not words.

~~~text
2a  J q r0 s p0 J tt O oo
2a  giovannigirolami

2b  plus d s b0 s aa r y1
2b  cheintendiamo

3  x ?longF x g p1 p0 m4 r phi d s ff X4 tt ?numeral loop n tt r0 30 r IX p1 bb t1 z 3 d ?hh 8 b0 d s bar 8 C box w f0 30 r0
3  le[?longF]leevinitianeinnumero[?numeral]sitrovanoacivitavechi[?hh]rteinportoedagenova

4  IX g plus O 8 y bb b ss s ?overstrike ?crossTail d s Gamma tt c hash bb r c hash d ?ink Gamma H r s w 8 O r n tt r0 G O bar d
4  ciechelarmatafran[?overstrike][?crossTail]ingrossataassai[?ink]gnaandarlaatrovarelapoi

5  plus a0 z b0 ?longF x g p1 p0 m4 r phi ?crossB tt 30 r e O C 8 G r hash s p1 s Pi s m4 hash s ?eq0 r X2 G r e n tt loop theta m4
5  chedecte[?longF]leevinitiane[?crossB]ronoallatorreasanvincentisan[?eq0]afarealtrosiriti

6  tt tt 30 r phi q h B 30 aa bar d r IX p1 bb phi loop t1 a0 plus 24 8 3 q ss loop g 30 24 8 X2 G r e n ss X2 z m4 q
6  roronoaneombinodipoiacivitanesivedecheperhorasienoperfarealtrafactio

7  phi ?D w tt y hook IX rr 30 r p1 loop y1 e n ?ink ?D a0 e x 20 tail aa tt y Gamma H d s b0 s aa r y1 plus
7  ne[?D]daromanoncisonoavisimolt[?ink][?D]dellecosediromagnaintendiamoche

8  r r0 s m4 3 d g theta d e c2 40 aa arch 8 B 30 sl ?curly3 oo O s Pi box n G oo O IX s i0 Pi s C X2 s m4
8  avantihieriilducadiurbinocon[?curly3]milanceetremilacinquecentofanti

9  O c IX r C sl t1 p0 g s b0 Gamma r0 8 aa r d s i0 ?e dollar p2 q Gamma 3 d 3 G loop tail phi C 8 30 d s c0 m0 Gamma H r e wave p0
9  lasciatoconvenientegvardiainque[?e]liluoghihresisenetornoinbolognaalcuni

10  z G q0 30 24 8 m4 y1 G box y1 e m4 r e n theta 24 8 phi Gamma dollar r G d e c0 s a0 30 box y1 e m4 r e n theta p2 q Gamma 3 d
10  credonopertimoreemoltialtripernegliareilbondenoemoltialtriluoghi

11  d s bb e bar aa i0 c bb f 8 b0 phi a0 ?sharp q ?o ?fork g G O X4 a0 loop y 30 m4 m4 r 20 c m4 ?D ?7 8 40 s
11  intalpodiquestapartenede[?sharp]o[?o][?fork]erelamedesimanotitiacosti[?D][?7]rcan

12  C p0 q loop n tt r0 phi e hash phi ?crossTail r ss tail n bb G x f0 s b0 box 24 8 ?L hook loop t1 a0 r plus f 8 b0 loop r 24 8 8h e
12  toniositrovanelsane[?crossTail]arasettarelegenteeper[?L]nonsivedeachepartesiapervol

13  ?f1 8 loop
13  [?f1]rsi
~~~

**Clear frame, abbreviated.** Opening `Sp… vir etc. Dopo l’ultima de x. … per mano del Pandolphino comparse`, then 2a, then `et di nuovo non haviamo dopo … dirti, salvo`, then 2b. In English, after the last letter via Pandolphino, Giovanni Girolami arrived, and there is no further news to give except what follows. In Polish, po ostatnim liście przekazanym przez Pandolphina przybył Giovanni Girolami i nie ma nic nowego do przekazania poza tym, co następuje. Closing `Bn̄ vale Ex Palatio florentino die xvij Augusti 1510`, signed by the Dieci. Farewell, from the Florentine palace, 17 August 1510. Bądź zdrów, z pałacu we Florencji, 17 sierpnia 1510 r.

### V/134 · Italian, English and Polish

| Lines | IT | EN | PL |
|---|---|---|---|
| 2a | Giovanni Girolami | Giovanni Girolami | Giovanni Girolami |
| 2b–4 | Che intendiamo le [?galee] vinitiane in numero [...] si trovano a Civita [?Vechia], [?parte] in porto. E da Genova ci è che l’armata [?franzese], ingrossata assai, [?disegna] andarla a trovare. | That we hear the Venetian [?galleys], numbering [...], are at Civita [?Vechia], [?some] in harbour. And word from Genoa is that the [?French] fleet, greatly reinforced, [?intends] to go in search of it. | Że dochodzą nas wieści, iż weneckie [?galery] w liczbie [...] są w Civita [?Vechia], [?część] w porcie. Z Genui zaś mamy wiadomość, że flota [?francuska], znacznie wzmocniona, [?zamierza] wyruszyć na jej poszukiwanie. |
| 4–6 | [?La] poi che decte [?galee] vinitiane [?furono] alla Torre a San Vincenti, [?sanza] fare altro si ritirorono a [?Piombino], di poi a Civita. | [?La] — after the said Venetian [?galleys] [?were] at the tower at San Vincenti, [?without] doing anything else they withdrew to [?Piombino], then to Civita. | [?La] — gdy wspomniane weneckie [?galery] [?były] przy wieży w San Vincenti, [?bez] dalszych działań wycofały się do [?Piombino], a potem do Civita. |
| 6–7 | Né si vede che per hora sieno per fare altra factione. Da Roma non ci sono avisi [?molti]. | Nor does it appear that they will take further action for now. There is [?little] news from Rome. | Na razie nie widać też, by miały podjąć dalsze działania. Z Rzymu jest [?niewiele] wiadomości. |
| 7–9 | Delle cose di Romagna intendiamo che avanti hieri il duca di Urbino con [...] lance e tre mila cinquecento fanti, lasciato conveniente gvardia in [?quelli] luoghi [?presi], se ne tornò in Bologna. | As for affairs in Romagna, we hear that the day before yesterday the Duke of Urbino, with [...] lances and three thousand five hundred infantrymen, left a suitable guard in [?those] [?captured] places and returned to Bologna. | Co do spraw Romanii, dowiadujemy się, że przedwczoraj książę Urbino z [...] kopiami i trzema tysiącami pięciuset piechurami, zostawiwszy odpowiednią straż w [?tych] [?zdobytych] miejscach, wrócił do Bolonii. |
| 9–11 | Alcuni credono per timore, e molti altri per [?pigliare] il Bondeno e molti altri luoghi in [... 2]. | Some believe it was out of fear, and many others that it was to [?take] Bondeno and many other places in [... 2]. | Jedni sądzą, że ze strachu, wielu innych, że po to, by [?zająć] Bondeno i wiele innych miejsc w [... 2]. |
| 11 | Di questa parte ne [... 2] la medesima notitia costì. | On this matter [... 2] the same news there. | W tej sprawie [... 2] tam tę samą wiadomość. |
| 11–13 | [?Marcantonio] si trova nel [?Sanese] a rasettare le gente e per [...] non si vede a che parte sia per [?volgersi]. | [?Marcantonio] is in the [?Sienese] territory reorganizing the troops, and for [...] it is unclear which way he will [?turn]. | [?Marcantonio] przebywa na ziemiach [?sieneńskich], porządkując oddziały, i przez [...] nie widać, w którą stronę się [?zwróci]. |

**Word audit.** 130 unmarked Italian tokens, 17 conjectures and five gaps. The two quantities in lines 3 and 8 each count as at least one word. Line 11 has `tal po` and `de…o…ere`, provisionally two words each. The gap after `per` in line 12 has extent unknown. Even crediting every unmarked token and using one slot for that final gap gives only 130/154 (84.4%) under this segmentation. This is an editorial count, not a measured recovery rate. The function of `la` at the end of line 4 remains uncertain. The translations leave it in Italian. The three `?D` groups are tentatively treated as punctuation.

**Cross-checks.** The nine groups in 2a give `gi o va n ni gi ro la mi`. Compare [V/135](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856986&azione=showImg) and [V/124](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856932&azione=showImg) with the parallel correspondence printed in *Le opere*, VI, [p. 72](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=81) and [p. 76](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85). The sequence names a person. The date appears below the cipher. [Page 77](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=86) independently places Marcantonio in the Sienese territory and mentions San Vincenzio and the fleet. This supports the context but supplies no new key entries. Line 7 distinguishes `da roma` from `delle cose di romagna`. No ownership of the galleys is established.

## V/125 · transcription and raw decipherment

709 groups, including 171 flagged occurrences across 44 unresolved labels. Odd rows of each pair give the signs. Even rows are the exact mechanical output. Read each pair horizontally. Spaces separate sign groups, not words.

~~~text
1  ?D O rr y ?p aa tail s C 30 d m4 ?E z theta t1 y1 ?p ?18 ?bar ?b s Gamma ss m4 ?p G ?32 a0 O ?S a0 plus 3 ?p t1 r0 d s 30 d box ?n0 O ?y0 q H aa ?E
1  [?D]lasoma[?p]disentonoiti[?E]crivemo[?p][?18][?bar][?b]ngrati[?p]re[?32]dela[?S]decheh[?p]vevainnoie[?n0]la[?y0]onadi[?E]

2  ?cross m4 q phi bb ?p ?p m0 ?p ?tri q 8 q0 box ?w1 hook q ?y ?E bb s b0 hook ?K f G ?A4 d ?u A q G bb ?cc1 ?K g s m4 ?p ?tri 20 s ?tri ?n
2  [?cross]tioneta[?p][?p]lo[?p][?tri]ordoe[?w1]nono[?y][?E]tantenon[?K]pare[?A4]i[?u]baoreta[?cc1][?K]enti[?p][?tri]con[?tri][?n]

3  ?kk g ?n 30 bb x g ?S z C hook aa ?X 30 plus bb ?b C hook g ss q 8 aa H C q s C ?p ?tri ?p a0 r0 box ?p aa ?i4 loop g ss
3  [?kk]e[?n]notalee[?S]ctonondi[?X]nocheta[?b]tononeraordinatoonto[?p][?tri][?p]devae[?p]di[?i4]siera

4  y s w C aa ?db q ss C G ?p ?tri ?ppStar y ?4 g 8 b ss ?n ?E 20 C ?cross s Gamma 3 d box X4 z C p1 ?S 8 y G i0 m0 plus p1 g ss box
4  mandatodi[?db]oratore[?p][?tri][?ppStar]ma[?4]erfra[?n][?E]coto[?cross]nghiemectovi[?S]rmarequelochevierae

5  w C m0 ?H 20 s oo A d q phi d s i0 m0 y1 q0 ?D ?32 3 ?p t1 r0 q 8 aa H C aa plus hook ?K g ?L G ?E bar ?E bb aa
5  datolo[?H]conmibaioneinquelomodo[?D][?32]h[?p]vevaordinatodichenon[?K]e[?L]re[?E]po[?E]tadi

6  bar d ?O 3 ?K 3 ?p t1 r0 y s w C ?n 30 ?p ss ?c1 q0 box d ?c1 f s q0 ?c1 ?cc1 30 ?E z theta ?bar C ?O y s w A d y1 x f0 s b0 q0 30 b0
6  poi[?O]h[?K]h[?p]vevamandato[?n]no[?p]ra[?c1]doei[?c1]pando[?c1][?cc1]no[?E]cri[?bar]to[?O]mandabaimolegentedonote

7  d s m0 s A 8 aa ?p m4 ?u y s q0 20 ?p ?p a0 O G ?E bar ?E bb X2 z bb dollar O ?9 x d s X2 z C 20 s b0 phi r0 plus hook loop
7  inlonbardi[?p]ti[?u]mandoco[?p][?p]delare[?E]po[?E]tafactalila[?9]leinfactocontenevachenonsi

8  y s plus G b g a0 m0 q r dollar y box ?R plus 8h x A d 30 x f0 s b0 loop X2 ?2 g G b q 30 ?p ?tri q 8 aa phi y plus ?K q ?tri q
8  mancherefedelooalimae[?R]chevolebainolegentesifa[?2]erefono[?p][?tri]ordinemache[?K]o[?tri]o

9  G r0 theta 20 8 w G ?tri ?n ?p 20 ?qbar p2 H plus d ?c1 y s w G x f0 s m4 d s bb O 3 ss m4 ?4 a0 m0 ?p ?tri q 8 q0 ?X
9  revaricordare[?tri][?n][?p]co[?qbar]lunachei[?c1]mandarelegentiintalahrati[?4]delo[?p][?tri]ordo[?X]

10  Pi r0 20 s ?n ss theta q g ?S z C box plus dollar g ss ?n 30 C 8 ?K ?S a0 box ?E dd 8 A G q Gamma p0 20 sl ?C1 ?c1 ?n ss plus dollar g ss
10  cevacon[?n]rarioe[?S]ctoecheliera[?n]notor[?K][?S]dee[?E]turbareognicocon[?C1][?c1][?n]racheliera

11  phi Pi A ?p theta q ?cross s sl G ?p O ?4 ?wave 8 bb 30 ?E ?n ss dollar ?9 f q y s 40 A d y1 aa f0 s b0 B rr Gamma p0 ?p r0 20 ?kk g G
11  neceba[?p]rio[?cross]nconre[?p]la[?4][?wave]rtano[?E][?n]rali[?9]paomancabaimodigentebisogni[?p]vaco[?kk]ere

12  q Gamma p0 3 q ss ?24 theta 20 m0 aa r0 theta q 20 ?qbar ?n ?H r0 s q0 ?K loop dd ?p m4 phi ?c1 y1 q0 plus 30 d ?K ?n ?H1 p1 ?p y1 20 s ?x b0
12  ognihora[?24]ricolodivarioco[?qbar][?n][?H]vando[?K]situ[?p]tine[?c1]modochenoi[?K][?n][?H1]vi[?p]mocon[?x]te

13  ?p ?n f ?H x box ?K ?B wave s ?E bb s m4 g x ?9 dollar ?7 q d 24 s sl G dd X4 ?n0 loop y1 ?w r0 y1 m4 ?L ?p ?c1 wave ?p0
13  [?p][?n]pa[?H]lee[?K][?B]cun[?E]tantiele[?9]li[?7]oipenconretume[?n0]simo[?w]vamoti[?L][?p][?c1]cu[?p0]

14  ?p ?tri p1 ?4 ?9 dollar g A g s q0 3 q ss t1 z 3 d loop O ?E Pi ss q q q ?ink
14  [?p][?tri]vi[?4][?9]liebaendohoravechisila[?E]ceraooo[?ink]

15  r r 30 aa bar d 24 8 d ?c1 bb ?tri g A q aa i0 ?E bb d s ?bar G sl aa ?S ?kk ?p ss r0 theta ?p b0 x 20 ?qbar ?p A ?p d box w ?H y hook ?K g
15  aanodipoiperi[?c1]ta[?tri]ebaodique[?E]tain[?bar]recondi[?S][?kk][?p]ravari[?p]teleco[?qbar][?p]ba[?p]ieda[?H]manon[?K]e

16  ff O box ?9 y d ?b B rr Gamma p0 q plus 30 d ?K ?9 8 sl A d y1 f0 s b0 d s 20 8 bar g 3 q ss p1 ?E C dollar y1 aa aa ?i1 ?E
16  nulae[?9]mai[?b]bisogniochenoi[?K][?9]rconbaimogenteincorpoehoravi[?E]tolimodidi[?i1][?E]

17  C ?4 3 a0 ?c1 ?9 x loop 3 q ?tri ?n ?b bb G aa q Gamma p0 20 sl box ?p ?tri q Gamma p0 3 q ss
17  to[?4]hde[?c1][?9]lesiho[?tri][?n][?b]tarediognicocone[?p][?tri]ognihora
~~~

**Clear frame.** `Summario di l[ette]ra d[e] 18 di`. `Bn̄ vale Ex Palatio florentino die 22 Augusti 1510`. Summary of the letter of the 18th. Farewell, from the Florentine palace, 22 August 1510. Streszczenie listu z 18 dnia miesiąca. Bądź zdrów, z pałacu we Florencji, 22 sierpnia 1510 r. Compare the promise of a summary in [letter 36, p. 76](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=85) and its [date, p. 78](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=87). The heading and the colophon concern different dates.

### V/125 · Italian, English and Polish

| Lines | IT | EN | PL |
|---|---|---|---|
| 1 | [...] noi ti [?scrivemo] [...] de la [?fede] che [?haveva] in noi e [...] | [...] we [?wrote] to you [...] of the [?trust] he [?had] in us and [...] | [...] [?pisaliśmy] do ciebie [...] o [?zaufaniu], które w nas [?pokładał], i [...] |
| 2 | [...] [?acordo] [...] non [?ci] pare [...] | [...] [?agreement] [...] it does not seem to [?us] [...] | [...] [?porozumienie] [...] nie wydaje [?nam] się [...] |
| 3 | [...] tale [?efecto] [...] non era ordinato [...] si era | [...] such an [?effect] [...] had not been ordered [...] had been | [...] taki [?skutek] [...] nie zarządzono [...] został |
| 4 | mandato [...] oratore [...] [?fermare] quelo che vi era e | sent [...] envoy [...] [?retain] what was there and | wysłany [...] poseł [...] [?zatrzymać] to, co tam było, i |
| 5 | [...] in quelo modo [...] [?haveva] ordinato [...] [?resposta]. Di | [...] in that way [...] [?had] ordered [...] [?reply]. | [...] w ten sposób [...] [?zarządził] [...] [?odpowiedź]. |
| 6 | poi [...] [?haveva] mandato [...] e [?Pandolfino] [...] le gente [...] | then [...] [?had] sent [...] and [?Pandolfino] [...] the troops [...] | potem [...] [?wysłał] [...] i [?Pandolfino] [...] oddziały [...] |
| 7 | in [?Lonbardia] [...] de la [?resposta] facta [...] in facto conteneva che non si | in [?Lombardy] [...] of the [?reply] given [...] in fact stated that one would not | w [?Lombardii] [...] z udzielonej [?odpowiedzi] [...] w istocie wynikało, że nie |
| 8 | [...] le gente [...] ordine [...] | [...] the troops [...] order [...] | [...] oddziały [...] rozkaz [...] |
| 9 | [...] ricordare [...] che [?il] mandare le genti in tal [...] de lo [?acordo] [...] | [...] recall [...] that [?the] sending of troops in such [...] of the [?agreement] [...] | [...] przypomnieć [...] że [?to] wysłanie wojsk w takim [...] [?porozumienia] [...] |
| 10 | [?contrario] [?efecto] e che li era [...] e [?sturbare] ogni [...] che li era | [?opposite] [?effect] and that there was [...] and [?disrupt] every [...] that there was | [?przeciwny] [?skutek] i że tam było [...] i [?zakłócić] każde [...] które tam było |
| 11 | [...] di gente [?bisogniava] [?correre] | [...] of troops one [?needed] to [?run] | [...] wojska [?trzeba] [?biec] |
| 12 | ogni hora [?pericolo] [...] [?situati] [?nel] modo che noi [...] | at all times [?danger] [...] [?situated] [?in] the way that we [...] | w każdej chwili [?niebezpieczeństwo] [...] [?położeni] [?w] taki sposób, że my [...] |
| 13 | [...] le [?quali] [...] | [...] the ones [?which] [...] | [...] te, [?które] [...] |
| 14 | [...] hora [...] | [...] now [...] | [...] teraz [...] |
| 15 | [...] di poi per [?il] [...] di [?questa] [...] di [?Ferrara] [...] | [...] then for [?the] [...] of [?this] [...] of [?Ferrara] [...] | [...] potem dla [?tego] [...] z [?tej] [...] z [?Ferrary] [...] |
| 16 | [...] bisognio che noi [...] gente in corpo e hora [?visto] li modi di [...] | [...] need for us [...] troops in a body and now [?seen] the ways of [...] | [...] potrzeba, byśmy [...] wojsko razem i teraz [?widziane] sposoby [...] |
| 17 | [...] di ogni [...] ogni hora | [...] of every [...] at all times | [...] każdego [...] w każdej chwili |

**Fragment inventory only.** 93 unmarked Italian tokens, 28 conjectures and 45 bare gaps, all of extent unknown. Lines can split a word. The table preserves incomplete syntax and isolates possible expansions. No reliable denominator or continuous translation is available. The [letter of 18 August, pp. 72–74](https://resources.warburg.sas.ac.uk/pdf/hnh3000b2480588v6.pdf#page=81) gives context for sending troops to Lombardy. It is not a verbatim transcript of this summary.

**Variant test.** On V/125 two Italian five-gram models tested 11 unresolved labels occurring at least four times. Score only windows with no other unknown group, average per position and examine both the highest total centered score and the highest number of first-place votes over 26 letters. Compare with 9,999 random sets of equally many informative positions drawn without replacement per set (seed 20261215). Votes were added after seeing the first analysis. No result passes Bonferroni correction across 44 tests at 0.05. For example, `?E` favours *s* in 6 of 15 informative Renaissance Italian contexts by votes (raw p = 0.0193, adjusted p = 0.8492). The null assumes exchangeable positions and tests only single letters. Shared contexts and syllables limit interpretation. [All scores](../data/processed/exp18_variant_checks.json).

## Published before?

Unknown for the complete cipher texts. Related correspondence is in print. EXP17 already described parts of V/134 in this repository. No claim of priority or independent reviewer grade is made.

## How to credit and tools

Jakub Frąckiewicz (@KubaFracek), Historical Cipher Decipherment Laboratory, EXP18. OpenAI Codex assisted with image inspection, transcription, alignment, code, readings and translations. Python, Pillow, NumPy and the lab’s Italian models were used. This is a working contribution for human review. No upstream submission has been made.
