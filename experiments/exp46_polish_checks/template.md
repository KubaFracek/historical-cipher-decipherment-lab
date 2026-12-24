### Target

[Catalogue 445](https://cyphersolver.com/solve/445.html) · Polish letter in the Sanguszko papers. Substantial reading of all three image files. The writer tried to see the king in Potsdam and reports handing a letter to a minister. The name comes out as **Graffa de Finkenstein**.

### Documents covered

Archiwum Narodowe w Krakowie, ASang teka 406/1, [DECODE R7531](https://de-crypt.org/decrypt-web/RecordsView/7531), I34015. Image order for this reading is P3 left (3.1–18), P3 right (3.101–120), P1 (1.1–22), P2 (2.1–4). P3 is a spread. Numbers after the dot are my lines of writing. P1 joins the preceding “lecz ieszcze” naturally. P2 is a fragment, and I would not join it directly to the unfinished clause at the foot of P1. No image reproduced.

### Key

Two-digit homophonic substitution. Read across line ends, skipping plain words in braces. Each line below gives output then input pairs. A dash means no alphabetic output. Punctuation, spacing, capitals and Polish diacritics in the reading are editorial.

```text
@KEY@
```

The proposed alignment gives **770 pairs, 520 letters and 250 apparent nulls**. These are counts of operations, not a measure of certainty. Some silent groups could be separators. Singletons 26, 36, 74 and 96 are especially tentative. In particular 36 could be a misread digit pair. The two good uses of 92 favour historical x in *explikacyi* and *explikować*. Both 51 and 58 act as u. Compare *rezolucyi*, *audy…*, *Sansusy*, *listu*, *mu* and *nayuzyteczniey*. The three occurrences of 59 after realignment yield the two f's in *graffa* and the F in *Finkenstein*.

### Decipherment (full texts)

Each row gives line, initial transcription, annotated stream, pairs ending here, digit carried forward and output. A pair straddling a line is printed only where it ends. Clear inserts are in braces. Brackets supply or restore a digit, parentheses retain a stray digit as ? in the output. To reproduce the annotated reading, drop parenthesized digits, remove square brackets but keep their contents, and split into pairs ignoring text in braces. The first transcription remains visible for comparison.

<details><summary>All 64 lines, including uncertain digits and the uncorrected Polish output</summary>

```text
@ROWS@
```

</details>

Places to check on the images first

- 3.14–15 ends in 668152 / 01677… . I propose 66 [8]8 15 20 16 77 for *z to wie…*. One 8 is conjectural. The 2 and 0 straddle lines.
- 3.120 has a loose final 1. P1 starts cleanly at 46. P2 starts with an unmatched 4. I have left these separate.
- 1.4 has a dark or overwritten first digit before 2. A conjectural 52 gives *od nikogo*.
- 1.6 has a blot directly after 69. Reading two fives there gives 90 69 55 98 15 88 82 83 / 98 for *darmo tam*. This also accounts for the otherwise orphaned 3. The next *saie* remains odd.
- 1.13 at *audyencyi* appears to have 35 5(1)2 99 24 49 / 46 44. Removing the 1 is an editorial repair. Without it the pairs read 35 51 29 92 44 with a spare 9.
- I also revisited the overt words at 1.8 and 1.19. The readings in the annotated column are tentative.

### Reading and English translation

Lightly modernized Polish, with the original place and personal name forms. Brackets indicate editorial repairs or uncertainties. The raw output above retains *iasnegy*, *sczensliwym*, *wd*, *hciałem* (without diacritics), *saie*, *minista* and *kopio*. I take *wyciąga* in its older sense “requires”.

**P3 left**  
Strzegłem się [jasnej?] eksplikacji. Jeżeli nie będę szczęśliwym mówić z samym królem, będę się starał raczej na piśmie się eksplikować niż przez ministra, acz [to?] większej [wyciąga?] delikatności.

I avoided giving an [explicit?] explanation. If I am not fortunate enough to speak to the king himself, I will try to explain myself in writing in preference to going through a minister, though [this?] [calls for?] greater delicacy.

**P3 right**  
Król pije wody w Sansusy i teraz go widzieć nie będę. Kazał list sobie przesłać i oddałem go ministrowi. Jeszcze [od?] króla rezolucji nie mam. Czynię, ile można, najżywiej i najużyteczniej, lecz jeszcze […]

The king is taking the waters at Sansusy and I will not see him now. He asked for the letter to be sent to him and I handed it to the minister. I have yet to receive a decision [from?] the king. I am acting as vigorously and usefully as possible, but still […]

**P1**  
[…] króla widzieć chciałem w Potsdamie, ale tam od nikogo widziany nie jest i [darmo tam?] [się?] bawiłem. [Tu przybywszy?] i u pierwszego [ministra?] Graffa de Finkenstein czas [audyencji?] upewniwszy, [kopią?] listu do króla oddałem mu. Żąda, abym i sam list na ręce jego oddał [do przesłania?], leczem odpowiedział, że chcę sobie zachować szczęście, że […]

[…] I wanted to see the king in Potsdam, but no one sees him there, and [I stayed?] [there to no purpose?]. [Having arrived here?] and having secured a time for an [audience?] with the first [minister?], Count de Finkenstein, I gave him [a copy?] of the letter to the king. He asks that I also hand him the letter itself [for forwarding?], but I replied that I wanted to reserve for myself the good fortune of […]

**P2**  
[…] Nie wiem, co się zyska.

[…] I do not know what will be gained.

The combination of Potsdam, “Sansusy” (likely Sanssouci) and the minister points to Prussia. [Deutsche Biographie](https://www.deutsche-biographie.de/sfz16084.html) places Karl Wilhelm Graf Finck von Finckenstein's cabinet appointment in 1749. The name is a contextual check after decipherment. I would leave the sender, the place of writing and the precise date open. The king is unnamed.

### How the key was obtained

from the ciphertext alone

The numerical search used only the digit stream and an external Polish language model. The short clear Polish inserts were visible when transcribing and helped interpret the sentences. No aligned plaintext, supplied key or historical name was fed to the search. I then refined the assignments by reading across occurrences. Please classify according to your convention for mixed letters.

I used the initial alignment before the repairs above. Its 773 slots include broken pairs and unresolved digits. The 43 complete types occurring at least three times were variables. Other slots broke the scoring context. A move either swapped two outputs or changed one to a letter or null. Score the surviving letters by a smoothed conditional four-gram log probability plus a reward per scored letter, penalizing excess nulls beyond 30% and divergence from Polish letter frequencies. Ten annealing starts at 80,000 steps for each of two rewards. At 3.15, seeds 467 and 468 returned the same best key. At 3.8, seeds 460 and 461 agreed, differing from the first best key on 22 only. Repeated starts are not independent readings.

At 3.15 the six manual changes to the frequent key were 49 a→y, 99 i→null, 58 o→u, 54 w→null, 59 n→f and 92 r→x. In particular 49 recurs in *samym*, *raczey*, *wienkszey*, *widziany* and *rezolucyi*. The four singleton values were added in context. The search alphabet did not include x. A synthetic control recovered 773/773 output actions. A shuffle of the actual slots scored −72.53 versus 321.90 for the actual order at reward 3.15. A retrospective run fitting P3 alone recovered 29 of the 37 fitted types as in this proposed key. Its application to the other pages is noisy. This is a sensitivity check, not a blind verification.

### Published before?

No earlier decipherment located in the catalogue, GitHub issue search or a limited web search for the shelfmark, correspondents and phrases. An edition under another attribution remains possible.

### How to credit you

Jakub Frąckiewicz (@KubaFracek), AI-assisted.

### Tools

OpenAI Codex (GPT-6), with earlier experimental transcription passes by GPT-6.2-Sol medium, followed by image review. Python, Pillow for local inspection, NumPy and Numba. Training corpus from Wolne Lektury, Sienkiewicz’s *Ogniem i mieczem* I and *Potop* I and Pasek’s *Pamiętniki*. One AI-assisted submission, no independent human check claimed.
