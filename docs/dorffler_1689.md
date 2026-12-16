# Simon Dörffler · Warszawa, 14 stycznia 1689

![W trakcie badań](../assets/nav-ongoing.svg) [Historical Cryptanalysis](../README.md#historical-cryptanalysis) · [Liczby i surowy odczyt](wessel_dorffler.md#numeric-text-in-page-order) · [CypherSolver 1773](https://cyphersolver.com/solve/1773.html)

Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/102. Siedem wierszy szyfru biegnie od dołu [prawej strony na skanie 418](https://sok.riksarkivet.se/bildvisning/R0003596_00418) do góry [lewej strony na skanie 419](https://sok.riksarkivet.se/bildvisning/R0003596_00419). Na drugiej stronie tego samego rozwarcia widnieją data i podpis.

## Treść fragmentu po polsku

> […] Działania tutejszego ministra brandenburskiego w sprawie Palatynatu wydają mu się nieco podejrzane. Szczególnie nie podoba mu się to, że elektor nadal [toleruje] francuskiego ministra Gravela na [swoim] dworze, a przy tym nie odwołał [z] Francji swojego posła Span[he]ima.

To przekład sensu z uwzględnieniem niemieckich dopisków między wierszami. Nie rozstrzygamy, do kogo odnosi się zaimek „mu”. Początek pierwszego wiersza pozostaje niejasny. Nazwiska i funkcje dyplomatów występują razem w [katalogu Uniwersytetu w Nottingham, Pw A 443](https://mss-cat.nottingham.ac.uk/CalmView/Record.aspx?id=PwA%2F443&src=CalmView.Catalog).

## Trzy miejsca, gdzie wystarczy zmienić jedną cyfrę

Wzięliśmy słowa z dopisków i sprawdziliśmy, czy można je zapisać istniejącym kluczem, zachowując liczbę grup i długość każdej grupy. Dopuściliśmy jedną zmianę widocznej cyfry w każdym wierszu tabeli. Znak zapytania oznacza brakującą cyfrę przy oprawie. Nie naliczamy za nią zmiany.

| Miejsce | Zapis na skanie | Wynik bez poprawki | Jedyny wariant spełniający warunki | Odczyt |
|---|---|---|---|---|
| 419 L1 | `33 131 18 27` | `staem` | `33 231 18 27` | *seinem* |
| 419 L1–L2 | `10? 38 47 60` | `[?]ygt` | `102 38 77 60` | *leydet* |
| 419 L3 | `157` | `den` | `151` | *auss* |

Pierwszą poprawkę wspiera porównanie z następnym wierszem. Pisarz zapisał tam `33 231 18 54`, czyli *seinen*. Obydwie formy zaczynają się od *sein*. W drugiej poprawce grupa `102` daje *le*, a `77` daje *de*. W ostatniej widać różnicę między *aus* z dopisku i zapisem *auss* w kluczu. Zmiana pojedynczej grupy zastępuje tu cały wyraz, dlatego ta rekonstrukcja wymaga ostrożności.

Każdy wynik jest jedyny **dla zadanego słowa i przyjętych ograniczeń**. To sprawdzenie propozycji po przeczytaniu dopisków. Nie daje podstaw do przepisywania cyfr w oryginale ani do zmiany klucza.

## Co mogło zniknąć przy oprawie

Zachowane grupy `59 116 28` dają *span*, a początek kolejnego wiersza `49 27` daje *im*. Hipoteza *Spanheim* wymaga *he*.

| Założona liczba niewidocznych grup | Wszystkie zapisy *he* bez znaków pustych |
|---|---|
| Jedna | `92` |
| Dwie | `22 18`, `22 44`, `48 18`, `48 44` |

Wcześniej na skanie 418 trzykrotnie (R1, R3 i R4) występuje końcówka `42 92` dająca *che*. To potwierdza użycie grupy `92` w tej depeszy. Brzeg karty nie pozwala ustalić liczby brakujących grup. Zachowujemy zapis *Span[he]im*.

## Źródła i odtworzenie

Klucz *Clavis Positiva et Resolutiva mit Resident Dörfler* przepisał [Mike German, Steps Ventures](https://github.com/steps-re/dorffler-cipher/tree/5916c9a) na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Korzystamy z [wersji CypherSolver](https://github.com/dbourdeau/cyphersolver/tree/13758305bcfa3a4f049748a4cbf8096b5ac0c324/targets/dorffler1682). Odczyt opracowano z pomocą AI. Pełne siedem wierszy i wariant niemiecki znajdują się w [raporcie EXP21](wessel_dorffler.md#raw-output).

```sh
python -X utf8 experiments/exp21_wessel_dorffler/replay.py --fetch
python -X utf8 experiments/exp21_wessel_dorffler/review.py --fetch
```

Pierwszy skrypt zwraca wynik bez poprawek. [Drugi skrypt](../experiments/exp21_wessel_dorffler/review.py) wyszukuje wszystkie zapisy dopuszczalne w powyższych testach.
