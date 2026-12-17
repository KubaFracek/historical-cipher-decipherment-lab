# Antonio de Leyva to Count Ludovico Belgioioso, 23 January 1529 (R5485) · EXP41, work in progress

**What this is.** A first transcription of the coded runs on page 1 of DECODE R5485 (Archivio di Stato di Milano, Carteggio Sforzesco, cart. 1598 no. 11; CypherSolver catalogue 2644, "family Q"), and what the signs show about the system. **Nothing is deciphered yet.** The letter is a copy ("Copia" on the verso), signed *Ant.o de Leyva*, dated Milan 23 January 1529, addressed to Count Ludovico Belgioioso, lieutenant of the imperial army and captain of men-at-arms. Clear Italian stands between the coded runs: *per la quale ho visto quanto in essa se contene* [code] *et facia quello che piu conviene al servitio del Imperatore*; *Fatio saper a V.S. come* [code] *in servitio de sua M.ta* [code] *Pero mi quest'hora solo ho expedito a quella Impresa*; *la quale prego che piu presto sia possibile* [code] *et avisarme continuamente*.

**Transcription.** [`r5485_p1_tokens.txt`](../experiments/exp41_leyva_1529/r5485_p1_tokens.txt): 16 coded runs, 278 signs, 91 different, read from enlarged rows of the image. A sign is a base shape (mostly Latin letters, plus a few others: a triangle, a box with a tail, an alpha-like sign, a struck y, a tall cross) with at most one of: a superscript number, a cross above, a stroke after it, two ticks below, an underline, or a stroke through it. Several readings are uncertain (marked with ? or noted in the file); this is one reader's first pass.

**What the signs show** ([`run.py`](../experiments/exp41_leyva_1529/run.py)):

- About a third of the signs (85) carry a superscript number, and each base shape always carries the same number in this letter: t5 (11 times), L17 (8), g23, d27, p15 (7 each), e24, o14 (6), m18, f22 (5). R5482, the other record of the family, is written almost wholly in letter-plus-number groups and uses many numbers per letter (H1 to H30, e1 to e39). So the numbered signs are most likely entries of a code list (words or names), and R5485 repeats a few of them.
- The other signs are the same few base shapes with different marks: y occurs plain, with a cross above and with a stroke after; m, n and c with four or five different marks. This looks like a syllabic letter cipher, where the mark gives the vowel that follows the consonant, as in other imperial ciphers of the 1520s-40s. It is a hypothesis, not tested yet.
- Repeated runs: *n'' k- =: c+ & Y/* twice (rows 11 and 13), a phrase written twice.

**Prior work.** No reading of R5482 or R5485 is known (CypherSolver catalogue 2644: open; no edition found). Imperial ciphers of the period are discussed in the issue on secret writing of *Estudios Románicos* 34 (2025), e.g. S. Cascella Alcaraz, "Una cifra imperial en Roma (1543)", doi:10.6018/ER.613381; that key is not this one.

**Next.** Transcribe R5482 in the same notation and compare its code groups with R5485; test the syllabic hypothesis on the letter signs; use the clear context (the army, the *Impresa*, the enemy) for cribs.

Images: DECODE R5485 and R5482, research access granted by Prof. Beáta Megyesi; not reproduced here.

---

## Po polsku

List Antonia de Leyvy z 23 stycznia 1529 (kopia) ma jawny włoski tekst z zaszyfrowanymi wstawkami. Przepisałem wszystkie wstawki ze strony 1: 278 znaków, 91 różnych. Odczytu jeszcze nie ma. Około jednej trzeciej znaków to litery z liczbą u góry, zawsze ta sama liczba przy tej samej literze (t5, L17, d27...): to najpewniej hasła z listy kodowej. Reszta to te same litery z różnymi znaczkami (krzyżyk u góry, kreska z boku, dwie kreseczki pod spodem), co wygląda na szyfr sylabiczny: znaczek mówi, jaka samogłoska idzie po spółgłosce. To hipoteza do sprawdzenia. Następny krok: przepisać R5482 tą samą notacją.
