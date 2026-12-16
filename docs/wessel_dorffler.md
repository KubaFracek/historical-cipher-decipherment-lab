# EXP21 · Korczyn in Wessel’s letter and a Warsaw dispatch by Dörffler

[Polski odczyt sześciu punktów listu Wessla](wessel_1771.md) · [Depesza Dörfflera i sprawdzenie liczb](dorffler_1689.md) · [Historical Cryptanalysis](../README.md#historical-cryptanalysis)

16 December 2026 · AI-assisted transcription and analysis for the Historical Cipher Decipherment Lab. Both keys were already available. These are proposed readings, pending human review.

**Wynik po polsku.** W liście z 24 marca 1771 r. proponujemy odczyt **„zjazdami korczyńskimi”** we współczesnej pisowni. Wcześniejszy odczyt pozostawiał otwarte znaczenie tego przymiotnika. Dwie ukośnie ułożone kropki wskazują na literę *r*. Dokument z 11 marca wymienia „generał korczyński”, czyli zgromadzenie związane z województwami małopolskimi. Nie wiemy, o które dokładnie zjazdy chodziło.

**Drugi fragment.** W depeszy z Warszawy z 14 stycznia 1689 r. mowa o podejrzanych działaniach ministra brandenburskiego w sprawie palatynackiej. Autor zestawia obecność francuskiego ministra Gravela na dworze elektora z pozostawieniem brandenburskiego posła Spanheima we Francji. To interpretacja z pomocą dopisków między wierszami. Przy oprawie brakuje części zapisu.

## What was open

The [CypherSolver catalogue](https://cyphersolver.com/catalogue.html) at [revision 1375830](https://github.com/dbourdeau/cyphersolver/tree/13758305bcfa3a4f049748a4cbf8096b5ac0c324) gives 7,380 entries. Filtering successively for `vetting.verdict == "open"`, `access == "online"` and difficulty 1 or 2 gives 6,325, 437 and 65. Both selections score 2 for difficulty and 5 for solvability. “Open” includes partial readings. The project notes and scans were checked separately. Neither case establishes priority.

## 1. Wessel, 24 March 1771 · [#4981](https://cyphersolver.com/solve/4981.html)

Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, Teki Wessla, 39/592/0/1.4/142. See [scan 29](https://photos.szukajwarchiwach.gov.pl/acf38bb9b20a502996d836fa8e5630f4992bd3cf25cb62c1bbef39d094c9b33c_max), left column, article 6, rows g11–g13. The right column is a different text, the glossed April reply.

Brice Dudout (L’Europe chiffrée) contributed an AI-assisted [key](https://github.com/dbourdeau/cyphersolver/blob/main/targets/wessel1771/key.tsv), [transcription and raw output](https://github.com/dbourdeau/cyphersolver/blob/main/targets/wessel1771/decryption.txt) and [reading](https://github.com/dbourdeau/cyphersolver/blob/main/targets/wessel1771/reading.md). His reading counts 173 certain, 68 probable, 10 restored and one unresolved word out of 252. The unresolved form was *kończyńskiemi*. He already proposed the penultimate *m*. Our substantive change is the third letter, *r*. We inspected the scan with that earlier work available.

### One row, two decisions

The table applies the **same key** to each possible pair. Positions start at 1 in s29-g12. Asterisks count dots.

| Position 3 | Position 12 | Literal result | Basis |
|---|---|---|---|
| `n*` | `D` | konczynskiezi | Earlier raw output |
| `n*` | `J` | konczynskiemi | Earlier editorial repair |
| `n**` | `D` | korczynskiezi | Third letter alone changed |
| `n**` | `J` | **korczynskiemi** | Proposed reading |

Compare the third sign with the seventh and nineteenth on the same row. All three are open at the bottom. The third has two dark centres, the smaller one above and to the right of the larger one. A similar diagonal pair is visible in *dobrze* and *ktore*, two places where the earlier raw output has *n* and its editor already supplied *r*.

The following measurements use the original 2406 × 3088 JPEG, grayscale 0–255. Each cell gives the areas in pixels of separate dark components inside a hand-selected window. The [script](../experiments/exp21_wessel_dorffler/replay.py) gives all coordinates. It uses 8-neighbour connectivity, a strict less-than threshold and an 8-pixel minimum area.

| Scan 29, row.sign | <70 | <75 | <80 | <90 | <100 | <110 |
|---|---|---|---|---|---|---|
| g03.08, *dobrze* | 20 | 28 | 32+9 | 41+13 | 51+23 | 61+29 |
| **g12.03**, candidate *r* | **39+15** | **48+24** | 80 | 96 | 109 | 120 |
| g12.07, *n* | 42 | 47 | 52 | 66 | 73 | 83 |
| g12.19, *n* | 18 | 20 | 28 | 42 | 53 | 63 |
| g13.07, *ktore* | 17+14 | 21+18+8 | 33+19 | 40+25 | 47+30 | 55+35 |
| g18.04, *r* in *przyzwoicie* | 24+22 | 27+27 | 37+31 | 46+36 | 52+44 | 61+53 |

The two centres at g12.03 merge at 80. The extra component at g13.07 at 75 illustrates the sensitivity to ink texture. At g12.12 a short trace survives near the top, with 22 pixels below 100 in a 23 × 13 window. The corresponding windows give 128 for the clear top bar of `D` at g12.05 and zero for `J` at g12.17. A weak or broken stroke remains possible. The windows and thresholds were chosen during inspection. These counts describe the image and do not estimate the probability of a letter.

### What the key yields

```text
g03.05–10  D* L* U n** D L                            dobrze
g11.11–18  D O** O* D D* O* J O**                     ziazdami
g12        O L* n** 7* D V n* U* O O** L J O**        korczynskiemi
           V n J* J O* n* O*                           ytumana
g13.01–08  J O* / O n L* n** L                         ma | ktore
```

In modern Polish the central phrase reads *zjazdami korczyńskimi*, “the Korczyn assemblies” in the instrumental case. The key returns *i* for the consonant now written *j*. The next word across the break literally ends in *-ma*. Reading *y tumanami, które…* requires changing that ending to *-mi*, as in Dudout’s edition. We have left it visible in the raw text.

A contemporary parallel makes the proposed place name particularly plausible. Władysław Konopczyński’s edition [*Konfederacja barska. Wybór tekstów*](https://rcin.org.pl/Content/181902/PDF/WA248_197251_F-1494_konfederacja-barska_o.pdf#page=156), pp. 106–109, prints the *Punkta partykularnej ustawy województw generału korczyńskiego*, dated **11 March 1771**, thirteen days before the letter. Point 2 uses the same adjective in the body. The introduction (p. XXIII) relates it to the provinces of Lesser Poland that once met at Nowy Korczyn. The date and political context support the adjective. The specific meetings and their location remain uncertain. The earlier whole-letter confidence count has not been recalculated.

## 2. Simon Dörffler, Warsaw, 14 January 1689 · [#1773](https://cyphersolver.com/solve/1773.html)

Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/102. The passage runs from the foot of [418 right](https://sok.riksarkivet.se/bildvisning/R0003596_00418) to the top of [419 left](https://sok.riksarkivet.se/bildvisning/R0003596_00419). The date appears on 419 right. This passage falls outside the seven passages tabulated in [the project notes](https://github.com/dbourdeau/cyphersolver/blob/main/targets/dorffler1682/NOTES.md) at the revision above. A contemporary interlinear reading is visible and was consulted. This is a working transcription using the period key.

### Numeric text in page order

`/` marks a clear bridge (*in sonderheit*, then *noch an*). A tilde marks a clipped or uncertain group. R1 starts with a doubtful division, R2 with a crowded numeral read as 113. Plaintext is excluded from the key output.

```text
R1  18 2 3 93 18 128 87 28 16 95 32 15 121 54 157 70 32 21 59 42 92 28 108
R2  113 33 60 123 77 106 32 16 92 59 23 28 156 30 81 25 60 39 21 121 19 188
R3  18 28 126 42 92 219 209 76 16 22 133 21 212 215 224 / 159 33
R4  166 23 48 27 196 87 81 25 102 28 154 156 269 157 303 23 33 42 92
L1  54 108 113 59 132 58 21 121 35 18 26 18 / 33 131 18 27 94 82 10~
L2  38 47 60 215 93 28 87 87 28 33 231 18 54 250 18 28 157 59 116 28 ~
L3  49 27 196 157 301 122 35 29 73 58 34
```

### Raw output

```text
R1  e··hiesigenchurbrandenburgschenmi
R2  nistridemarchesinderpfaltzgraflich
R3  ensachewasverdachtigvorundwill | dies
R4  esihmnichtgefallendassderchurfürstdenfrantzösische
L1  nministergrauelle | staemhofe[?]
L2  ygtundhingegenseinenabgesandtendenspan[?]
L3  imnichtdenfranckreichreuocirt
```

Dots represent nulls 2 and 3. Combining them as 23 would yield *i*. In L1 the written 131 gives *ta*, whereas 231 would give *ein*, as it does on L2. We retain 131. The opening, the verb at the fold, and *den* before *Franckreich* resist literal normalization. The gloss suggests *seinem Hofe leydet* and *aus Franckreich*. The reading *Span[he]im* supplies the missing syllable. No code number is assigned to it.

**Interpretive German reading, with repairs in brackets**

> […] hiesigen Churbrandenburgschen Ministri Démarches in der Pfaltzgraflichen Sache was verdächtig vor und will in sonderheit dieses ihm nicht gefallen, dass der Churfürst den frantzösischen Minister Grauelle noch an [seinem] Hofe [leydet] und hingegen seinen Abgesandten den Span[he]im nicht [aus] Franckreich revocirt.

**English sense**

> […] the local Brandenburg minister’s moves in the Palatinate affair appear somewhat suspicious. He is particularly displeased that the Elector still [tolerates] the French minister Gravel at [his] court and has meanwhile failed to recall his envoy Span[he]im [from] France.

The [University of Nottingham catalogue, Pw A 443](https://mss-cat.nottingham.ac.uk/CalmView/Record.aspx?id=PwA%2F443&src=CalmView.Catalog) independently pairs Jules de Gravel, French envoy at the Brandenburg court, with Ezekiel Spanheim, Brandenburg envoy in Paris. This supports the identifications. It cannot supply lost digits or identify the antecedent of *ihm*.

## Reproduction and credits

Install the repository requirements, then run from the repository root in a UTF-8 terminal.

```sh
python -X utf8 experiments/exp21_wessel_dorffler/replay.py --fetch
python -m unittest discover -s tests -p test_exp21.py -v
```

The first command checks SHA-256 for the catalogue, three key tables and three scans. Files stay in ignored `scratch/e24/`. Omit `--fetch` for offline replay after the first run. The script replays manually selected readings. It does not recognize signs automatically.

CypherSolver is maintained by Daniel Bourdeau. Credit for the Wessel key and prior readings belongs to Brice Dudout (L’Europe chiffrée). The Dörffler key is the *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by [Mike German, Steps Ventures](https://github.com/steps-re/dorffler-cipher/tree/5916c9a). [CypherSolver’s corrections](https://github.com/dbourdeau/cyphersolver/blob/main/targets/dorffler1682/key_corrections.tsv) to 223 and 225 affect no group here. Both key transcriptions are credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The proposed glyph changes, numeric transcription and interpretation above are our own. No archival images are redistributed.
