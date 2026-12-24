# EXP44 · Dwa odczyty Sol i kontrola cyfr

18 grudnia 2026 · Analiza lokalna. Żaden z listów nie ma jeszcze potwierdzonego rozwiązania. Skany i surowe odczyty pozostają w katalogu scratch.

## Przebieg zakończonego pilotażu

W pilotażu gpt-6.2-sol na poziomie medium wykonał dwa odczyty R7531 i jeden R7512. Model główny porównał warianty ze skanami i przeprowadził analizę. Nie mierzono kosztów ani czasu względem pełnego odczytu przez model główny. Pilotaż zakończono. Dalsza praca odbywa się bez subagentów.

### Instrukcja dla pojedynczego odczytu

> Przepisz ze wskazanych skanów wszystkie wiersze z szyfrem w ustalonej numeracji. Pracuj wyłącznie na skanie. Pomiń cudze transkrypcje, klucze i próby rozwiązania. Zapisz we własnym pliku rows.tsv kodowanym UTF-8 kolumny page, line, tokens, notes rozdzielone tabulatorem. Zapisuj jedną linię na wiersz rękopisu. Zachowaj zera i kolejność. W zwartym szyfrze zapisz cyfry bez podziału, jawne wstawki w nawiasach klamrowych, niepewną cyfrę jako ?. Opisz warianty, skreślenia i nieznaną długość luki w notes. W zapisie z separatorami zachowaj granice grup. Wskaż strony bez szyfru w osobnej notatce. Nie dopasowuj odczytu do spodziewanego języka.

## Odtworzenie i użycie

Z katalogu HistoricalCiphers, Python 3, biblioteka standardowa. Skrypt nie uruchamia modeli i nie korzysta z sieci. Pierwsze polecenie odtwarza pilotaż z plików rows.tsv w trzech lokalnych katalogach sol7531, check7531, sol7512. Drugie uruchamia testy bez skanów.

```powershell
python experiments/exp44_polish_delegation/run.py
python -m unittest discover -s tests -p test_exp44_polish.py
```

Dla nowego ciągu cyfr użyj osobnego katalogu wyjściowego. Opcja --second wymaga pełnego odczytu B z tymi samymi identyfikatorami. Bez niej powstanie tylko lista do kontroli i raport. W tym trybie dopuszczalne są cyfry, spacje, ? i wstawki w klamrach. Skrypt zakłada ciągłość między kolejnymi wierszami strony. Ten tryb nie obsługuje jawnie rozdzielonych liczb o różnej długości.

```powershell
python experiments/exp44_polish_delegation/run.py --first scratch/nowy/A/rows.tsv --second scratch/nowy/B/rows.tsv --root scratch/nowy/qa
```

## [R7531](https://de-crypt.org/decrypt-web/RecordsView/7531) · [cel 445](https://cyphersolver.com/solve/445.html)

Dwa odrębne zadania tego samego modelu. Pliki [A](../../scratch/exp44/sol7531/rows.tsv) i [B](../../scratch/exp44/check7531/rows.tsv) zawierają 1543 i 1557 pozycji cyfr wraz ze znakami zapytania. Po usunięciu wstawek jawnych 42 z 64 wierszy są identyczne. W pozostałych 22 suma odległości Levenshteina wynosi 30. To miara różnic. Nie znamy rzeczywistej liczby błędów. Dodatkowy odczyt modelu głównego z P2 pokrywa się z oboma odczytami we wszystkich 79 cyfrach. To krótka próbka bez niezależnej kontroli człowieka.

- [Porównanie](../../scratch/exp44/review.tsv) obejmuje wszystkie różnice i dodatkowe wskazania filtra. Na podstawie samego A filtr wskazał 18/64 wierszy. Wykrył 11/22 rozbieżności, więc pominięcie drugiego odczytu reszty byłoby ryzykowne. [Raport](../../scratch/exp44/report.json) podaje też pominięte wiersze.
- [Decyzje robocze](reviewed.tsv) zachowują warianty niepewne w uwagach. [Wersja scalona](../../scratch/exp44/working7531.tsv) ma 1541 pozycji, w tym jeden znak ?. Nie weryfikowano wszystkich wyrazów jawnych. P3 lewa ma numery 1–18, P3 prawa 101–120, dalej P1 i P2.
- [Pary](../../scratch/exp44/pairs7531.tsv) zachowują skrajne cyfry w head i tail. Kolumna join_from_previous pokazuje próbę połączenia, check wskazuje 13 wierszy do ponownego zbadania. W pierwszej kolejności sprawdzić P3 14–15 oraz P1 6–7 i 13–14. Nie dopisywać cyfr tylko po to, aby wyrównać pary.

**Próba struktury.** Słownik par występujących co najmniej dwa razy wyznaczono na P3. Dla każdego wiersza P1 i P2 wybrano przesunięcie 0 lub 1 z największą liczbą trafień. Pominięto niepełne pary na końcach. Wynik wynosi 293/307 (95,4%) w wersji scalonej, 290/308 w A i 281/312 w B. Po 500 tasowaniach pozycji wewnątrz każdego wiersza wersji scalonej z tym samym wyborem przesunięcia średnia wyniosła 53,5%, maksimum 59,3%. To wynik rozpoznawczy na wcześniej oglądanym materiale. Wspiera hipotezę par, ale nie identyfikuje klucza ani znaczenia grup. Tabela par wykorzystuje wszystkie strony, osobno od tego testu.

**Próba odczytu.** Lokalny [test porównawczy](../../scratch/exp44/control44.py) wymaga scratch/e41/hs.py, korpusów scratch/corpora_raw, NumPy i Numba. Po utworzeniu tabel można go powtórzyć przez `python scratch/exp44/control44.py`. Przy syntetycznym podstawieniu homofonicznym odtworzono 773/773 znaki polskiego tekstu. To jedna próba na fragmencie tej samej książki wyłączonym z treningu. Właściwy list nie dał spójnego odczytu przy modelach czterogramowych polskim, francuskim ani łacińskim. Kolejne hipotezy do sprawdzenia obejmują grupy wieloliterowe i znaki puste. Nie ma podstaw do zgłaszania rozwiązania.

## [R7512](https://de-crypt.org/decrypt-web/RecordsView/7512) · [cel 440](https://cyphersolver.com/solve/440.html)

[Odczyt Sol](../../scratch/exp44/sol7512/rows.tsv) i [wersja po kontroli](../../scratch/exp44/working7512.tsv). Wszystkie 94 grupy w 19 wierszach leżą na P3. W wierszach 8 i 13 pierwsza cyfra ma kształt 4 jak w 42, stąd zmiana 96 na 46. W wierszu 7 zachowano 96. W wierszu 13 pozostaje 1?0. Aż 44 grupy przekraczają 100 nawet po przyjęciu dolnego ograniczenia 100 dla 1?0. [Tabela R7501](https://de-crypt.org/decrypt-web/RecordsView/7501) kończy się na 100. Nie potwierdzono jej zastosowania nawet dla mniejszych liczb. Warto szukać tabeli z kodami do co najmniej 395 i sprawdzić powtórzenie 199 270 236 16 w wierszach 9 i 14.
