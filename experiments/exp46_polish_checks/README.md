# EXP46 · Polski list o audiencji w Poczdamie

18 grudnia 2026 · [Katalog 445](https://cyphersolver.com/solve/445.html) · [DECODE R7531](https://de-crypt.org/decrypt-web/RecordsView/7531), I34015 · ANK, ASang teka 406/1. [Pełna propozycja zgłoszenia](../../scratch/cyphersolver/445/issue.md) obejmuje wszystkie wiersze z trzech dostępnych plików. [Tabela odczytu](replay.tsv) zachowuje wersję wyjściową, poprawki, pary, przeniesienia i wynik. Skany pozostają lokalne.

## O czym pisze nadawca

Odczyt ze współczesną pisownią. W nawiasach kwadratowych są miejsca wymagające poprawki albo niepewne. Wielokropek oznacza urwany tekst. Nazwy własne zostawiam w formie z listu.

**P3, lewa strona**  
Strzegłem się [jasnej?] eksplikacji. Jeżeli nie będę szczęśliwym mówić z samym królem, będę się starał raczej na piśmie się eksplikować niż przez ministra, acz [to?] większej [wyciąga?] delikatności.

**P3, prawa strona**  
Król pije wody w Sansusy i teraz go widzieć nie będę. Kazał list sobie przesłać i oddałem go ministrowi. Jeszcze [od?] króla rezolucji nie mam. Czynię, ile można, najżywiej i najużyteczniej, lecz jeszcze […]

**P1**  
[…] króla widzieć chciałem w Potsdamie, ale tam od nikogo widziany nie jest i [darmo tam?] [się?] bawiłem. [Tu przybywszy?] i u pierwszego [ministra?] Graffa de Finkenstein czas [audyencji?] upewniwszy, [kopią?] listu do króla oddałem mu. Żąda, abym i sam list na ręce jego oddał [do przesłania?], leczem odpowiedział, że chcę sobie zachować szczęście, że […]

**P2**  
[…] Nie wiem, co się zyska.

„Bawiłem” oznacza tu „przebywałem”. Wyrażenie „pije wody” sugeruje kurację. Zestawienie nazw Potsdam, Sansusy i Graffa de Finkenstein wskazuje na dwór pruski. [Deutsche Biographie](https://www.deutsche-biographie.de/sfz16084.html) potwierdza nominację Karla Wilhelma Fincka von Finckenstein na ministra gabinetu w 1749 r. To poszlaka chronologiczna. Nie ustalam roku, miejsca napisania, nazwiska autora ani personaliów króla na podstawie samego listu.

## Granice odczytu

* 64 wiersze, 47 wartości liczbowych w proponowanym podziale. Z 770 par 520 daje literę, 250 działa jak znaki puste. To liczby po korektach. Nie mierzą procentu poprawnych słów.
* P3.14 proponuję uzupełnić o 8, P1.4 i P1.6 wymagają interpretacji poprawek pióra. P3.120 i P2.1 mają po jednej luźnej cyfrze. P1.13 pomija 1 w odczycie „audyencji”. Każdą ingerencję pokazuje [tabela](replay.tsv). Znaki 26, 36, 74 i 96 są jednostkowe.
* Klamry otaczają słowa jawne. Pierwotne odczyty z EXP44 wykorzystywały gpt-6.2-sol medium. Dalsza analiza, kontrola miejsc na skanach i opracowanie tekstu w EXP46 odbyły się bez subagentów. Brak niezależnej kontroli człowieka.
* W czytaniu zachowano sens domyślny tam, gdzie klucz daje formy „iasnegy”, „wd”, „saie”, „minista”, „kopio”. Wersja mechaniczna pozostaje bez tych poprawek.

## Powtórzenie

W katalogu HistoricalCiphers uruchom `python experiments/exp46_polish_checks/replay.py`. Wystarczy biblioteka standardowa. Zmiany cyfr są jawne w PATCH. Skrypt tworzy replay.tsv z initial.tsv. Wersję do zgłoszenia składa `python experiments/exp46_polish_checks/report.py`. Żaden skrypt nie wysyła danych.

Do powtórzenia wyszukiwania służą probe_nulls.py oraz partition.py. Wymagają NumPy, Numba i pliku scratch/corpora_raw/polish.txt o SHA-256 `64e46b1e28de39b7659310c36dfdfc53e994f93635e7998ea5cda62e13c2770d`. Źródła z Wolnych Lektur to [Ogniem i mieczem](https://wolnelektury.pl/media/book/txt/ogniem-i-mieczem-tom-pierwszy.txt), [Potop](https://wolnelektury.pl/media/book/txt/potop-tom-pierwszy.txt) i [Pamiętniki Paska](https://wolnelektury.pl/media/book/txt/pamietniki.txt). Szczegóły metody są w [opisie](template.md), wyniki i klucze w [runs.json](runs.json). Pierwotne 773 pozycje zawierały też przerwy synchronizacji. Dopiero po wyszukiwaniu powstało 770 par.

Dwa najlepsze przebiegi dla każdej z dwóch wartości premii uzyskały identyczny klucz w obrębie wariantu. Między wariantami zmienia się 22. Dla premii 3,15 późniejsza interpretacja zmieniła sześć wartości i dodała cztery jednostkowe. W próbie syntetycznej trafiono 773/773 działań. W teście retrospektywnym na samej P3 pokryło się 29 z 37 wartości proponowanego klucza. Test powstał po poznaniu całości. Nie jest ślepą próbą.

## Pozostałe źródła

**[440](https://cyphersolver.com/solve/440.html) · R7512.** [Próba](check440.py) sprawdza [klucz Wąsowicza z R7501](https://github.com/dbourdeau/cyphersolver/blob/main/targets/wasowicz1662/key.tsv). Wśród 94 grup z 19 wierszy jest 62 różnych zapisów, 44 pewne powyżej 100 i jeden niejasny. Klucz pokrywa 10/94, najwyżej trzy litery kolejno. Branie końcowych dwóch cyfr daje 24/94. Podział na dwójki od początku każdego odcinka daje 28/121 z uwzględnieniem końcówek. Żaden wariant nie tworzy ciągłej polszczyzny. W wierszach 9 i 14 powtarza się 199 270 236 16 z zakończeniami 7 i 8. Warto szukać równoległej korespondencji Radziwiłła z tego samego okresu z grupami 390 353 i 206 395. Samo pokrewieństwo archiwalne nie świadczy o wspólnym kluczu.

**[2638](https://cyphersolver.com/solve/2638.html) · R5512.** W [40 miejscach](loop_locations.tsv) z wcześniejszym oznaczeniem O rozróżniłem 25 pętli z kreską w prawo (h) i 15 bez niej (b). [38 odczytów](loop_words.tsv) obejmuje „brabant”, „bruxela”, „che”, „hauere”. Punkty 6, 15, 29 i 33 są słabsze. Wiersz 9 daje mechaniczne „becho” o niejasnym znaczeniu. Wiersz 19 daje „gebruarii”. Nie poprawiam pierwszej litery na f bez dowodu. Odróżnienie pętli nie rozstrzyga grupy 90 ani roku. [Skrypt](loops.py) odwzorowuje ręczną klasyfikację punktów ze skanu 1876 × 1275 na znaki EXP45. Odczyt zależy od wcześniejszej wersji. Brak podstaw, by uznać go za niezależną weryfikację.
