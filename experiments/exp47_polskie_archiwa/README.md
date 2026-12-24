# EXP47 · Dziesięć polskich szyfrów do dalszej pracy

18 grudnia 2026 · Sprawdzone w [katalogu CypherSolver](https://cyphersolver.com/catalogue.html) i w wyszukiwarce wątków GitHuba. Wszystkie dziesięć pozycji miało status otwarty. Nie znalazłem zgłoszeń konkurencyjnych opisujących te konkretne dokumenty. Przed zgłoszeniem warto odświeżyć status. Pobrano 22 publiczne obrazy. Dla tej serii nie potrzeba DECODE.

[Oryginały w laboratorium](../../scratch/exp47/original/) · [Adresy skanów, wymiary, sumy SHA-256](manifest.tsv) · [Transkrypcje AK](AK.tsv) · [Pozycje znaków Piaseckiego](piasecki.tsv)

## Najlepszy trop · korespondencja konfederatów barskich z Teodorem Wesslem

W dwóch niezależnie datowanych listach Piaseckiego widać ten sam układ przerw w ostatnim, dziewiątym wierszu drugiego lub trzeciego arkusza. Zestawiłem [13 marca, skan 11](../../scratch/exp47/original/4938_11.jpg) i [27 kwietnia, skan 4](../../scratch/exp47/original/4980_4.jpg). Pomiary w pikselach podaje [tabela](piasecki.tsv). W każdym obrazie początkiem układu współrzędnych jest lewy górny róg pełnego skanu.

| Data | Pierwsze pięć pozycji względem wiersza powyżej | Dalszy ciąg |
| --- | --- | --- |
| 13 marca | 1,05 · 2,91 · 8,00 · 9,97 · 12,01 | Dopisek i skreślenie |
| 27 kwietnia | 1,06 · 3,03 · 8,12 · 10,01 · 12,08 | Kolejny znak przy 14,97 i przejście do jawnej formuły |

W [skrypcie](piasecki.py) ręczne pomiary 20 grup poprzedniego wiersza służą do wyznaczenia odstępu. Dopasowanie liniowe i wybór najbliższej grupy dają te same kolumny. Piąty znak marcowy ma kształt zawijasa i może pełnić inną funkcję. Nawet przy jego pominięciu zostaje ciąg 1, 3, 8, 10. Jest to przesłanka za wspólnym sposobem rozmieszczania grup. Nie znamy kolejności czytania, kierunku obrotu ani nawet tego, czy użyto kratki. Następny test powinien uwzględnić odstępy w obrębie jednej linii i pionowe przesunięcia grup. Warto ustalić kolejność na dwóch listach i sprawdzić ją bez zmian na lutowym.

| Katalog | Data i źródło | Zakres pracy |
| --- | --- | --- |
| [4938](https://cyphersolver.com/solve/4938.html) | 13 III 1771, Piasecki, [Łódź 154](https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6537302) | Skany 10 i 11. Zachować puste pola końcówki oraz pozycje dopisków. |
| [4980](https://cyphersolver.com/solve/4980.html) | 27 IV 1771, Piasecki, [Łódź 163](https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6537312) | Skany 2–5 i 7. Tekst na skanie 5 ma odrębny nagłówek. Analizować osobno. |
| [4937](https://cyphersolver.com/solve/4937.html) | 27 II 1771, Piasecki, Łódź 154 | Skan 5. Jeden arkusz z 20 wierszami do kontroli hipotezy. |
| [4939](https://cyphersolver.com/solve/4939.html) | 19 III 1771, Piasecki, Łódź 154 | Skan 16. Druga niezależna data. |
| [4679](https://cyphersolver.com/solve/4679.html) | 5 II 1771, Chomentowski, [Łódź 144](https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6537291) | Skany 11 i 12. Nietypowe położenie pojedynczych liter przy końcu. |
| [4680](https://cyphersolver.com/solve/4680.html) | Początek IV 1771, Chomentowski, Łódź 144 | Skany 18 i 19. Sprawdzić zgodność rozstawu z poprzednim listem. |
| [4681](https://cyphersolver.com/solve/4681.html) | 27 III 1771, marszałek wieluński, Łódź 162 | Skany 2–4. Inny nadawca, przydatny do porównania formatu. |

Trzy pliki z końcówką „clear” to listy jawne z innymi datami. Można na nich badać pismo. Nie stanowią potwierdzonego odczytu kryptogramów. Listy te są odrębne od wcześniejszej pracy nad geometrycznym szyfrem 4981.

## Druga seria · Inspektorat AK w Częstochowie

[Archiwum Państwowe w Częstochowie, 8/399/0/-/41](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/14518857). Rok 1944 wynika z opisu teczki. Daty poszczególnych kartek pozostają niepewne. Transkrypcja zachowuje zera początkowe i fizyczne wiersze. Znak zapytania oznacza brak pewnej cyfry. Plik TSV trzeba wczytywać jako tekst.

* [4889](https://cyphersolver.com/solve/4889.html), [skan 5](../../scratch/exp47/original/4889_5.jpg). Maszynopis obejmuje 83 trójki, 75 różnych. Osiem grup pojawia się dwukrotnie. Dwie kolejne grupy 545 w wierszu 5 są wyraźne. Wymagają kontroli 288 w wierszu 1, nadpisane 677 i 274 w wierszu 2 oraz 009 w ostatnim. Najlepsza próbka liczbowa z tej teczki.
* [4890](https://cyphersolver.com/solve/4890.html), [skan 8](../../scratch/exp47/original/4890_8.jpg). Odręcznie zapisano 25 różnych trójek. Krótki nagłówek przypomina „Bej.”, nie przyjmuję go jako identyfikacji adresata. Obie kartki mają wspólną grupę 656, co samo w sobie nie przesądza o wspólnym kluczu.
* [4891](https://cyphersolver.com/solve/4891.html), [skan 10](../../scratch/exp47/original/4891_10.jpg). Wstępny podział na pary. Na obu lewych krawędziach liczba utraconych cyfr pozostaje niepewna. Przy pieczęci sekwencje 89 24 02 58 oraz 7? ?5 03 90 traktuję jako hipotezy. Końcowy znak graficzny pomijam. Trzeba zachować informację o kropkach umieszczonych wysoko i nisko, którą pomija test liczbowy.

[Próba porównawcza](compare_ak.py) odtwarza znany przykład z dokumentów nr 3–4 w [artykule Marka Jedynaka](https://www.academia.edu/34253237/Marek_Jedynak_Zasady_stosowania_kryptonim%C3%B3w_i_szyfr%C3%B3w_w_korespondencji_s%C5%82u%C5%BCbowej_Okr%C4%99gu_Radomsko_Kieleckiego_AK_1943_1944_r_Przegl%C4%85d_Historyczno_Wojskowy_2016_R_XVIII_LXVIII_nr_4_258_s_73_98), s. 94–95. Tabela „Sanatorium” z 1943 r. zastosowana do 4891 w obu kolejnościach współrzędnych nie daje spójnego odczytu. Nie wyklucza to innego klucza z tej rodziny. Nie stosuję tej tablicy dwucyfrowej bezpośrednio do trójek.

## Stan publikacji

Dla dziesięciu pozycji powyżej wykonano pracę lokalną. Nie ma nowych rezerwacji ani zgłoszeń wyników w tej serii. Jedynym wysłanym rozwiązaniem w tej turze jest [445, wątek 2710](https://github.com/dbourdeau/cyphersolver/issues/2710). Zamknięto [wpis o rozpoczęciu pracy](https://github.com/dbourdeau/cyphersolver/issues/2709). Sprawdzono zgodność obu treści z wysłanymi wersjami. Nie dołączono skanów. Punkty zależą od oceny redakcji.
