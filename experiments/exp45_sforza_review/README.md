# EXP45 · Uzupełnienia 2400 i 2635 oraz list z Gandawy

18 grudnia 2026. Wyniki lokalne i kopie wysłanych uzupełnień. Analiza wykonana przez OpenAI Codex (GPT-6) bez subagentów. Brak niezależnej kontroli człowieka. Obrazy DECODE pozostały na dysku.

## Co otrzymała redakcja

- [#2688, odpowiedź](https://github.com/dbourdeau/cyphersolver/issues/2688#issuecomment-7845177683) zawiera pierwotny zapis R5466, klucz, wszystkie zmiany, rozliczenie słów oraz powrót do 32 klas pierwszego odczytu R5420. [Kopia](../../scratch/exp45/2688.md)
- [#2689, odpowiedź](https://github.com/dbourdeau/cyphersolver/issues/2689#issuecomment-7845181417) zawiera porównanie znaków, pozycje niewyjaśnionych grup, kontrolę czterech rozróżnień i ocenę wstawek. [Kopia](../../scratch/exp45/2689.md)
- [#2699, zgłoszenie pracy](https://github.com/dbourdeau/cyphersolver/issues/2699) dotyczy tylko R5512. Odczyt częściowy poszedł potem jako [issue 2736](https://github.com/dbourdeau/cyphersolver/issues/2736).

| Rekord | Odczytane | Luki jednowyrazowe | Odcinki bez pewnego podziału | Ocena |
| --- | ---: | ---: | ---: | --- |
| R5466 | 82 | 28 | 0 | Propozycja częściowa, 110 roboczych wyrazów |
| R5420 | 73 | 91 | 0 | Po cofnięciu późniejszych modyfikacji pozostały luźne dopasowania |
| R5551 | 59 | 16 | 24 | Siedem odcinków odpowiada uszkodzonej krawędzi |
| R5561 | 19 | 8 | 14 | Bez jawnego pierwszego wiersza |

[Segmentacja](segmented.txt) zachowuje mechaniczny tekst. Znak ! oznacza lukę, ~ nierozdzielony fragment, | pominiętą wstawkę, ^ kontynuację poprzedniego słowa. Ocena pewności jest redakcyjna. Skrypt sprawdza każdą literę i liczy oznaczenia według [metody projektu](https://cyphersolver.com/method.html). W rodzinie H nie ma pewnego mianownika. W R5420 liczba rozpoznawalnych słów nie świadczy o spójnym odczycie.

### R5466

[Weryfikacja](../../scratch/exp45/seedcheck.py) odtworzyła 29/29 wartości z 557 pozycji. Ziarno 2, 600 000 iteracji, minc 2, model hiszpański z lokalnego hs.py. Skrót SHA-256 serializacji JSON wynosi `e3d80ccb84fd56ca5adc8869f74d87857cf49227e16face1f01873f951f75df8`. Taki wynik można uzyskać ponownie. Nie zachowała się historia pierwotnego polecenia. [Porównanie](../../scratch/exp45/alignment.tsv) wykazuje sześć połączeń f+a, trzy n+t, trzy t+a, dwa tt+g i jedną zamianę o na d. [Lista wartości](../../scratch/exp45/values.tsv) pokazuje osobno późniejsze poprawki według sensu.

[Indeks lokalny](../../scratch/exp45/signs.tsv) zawiera współrzędne 147 przykładów. Ręcznie wybrane środki są przybliżone. W [kontroli](../../scratch/exp45/check.py) potwierdzono identyczność rastrów z oryginalnymi PDF-ami i odtworzono wszystkie wycinki kodem z komentarzy. Lokalnie dostępne są zestawienia [R5466](../../scratch/exp45/5466.png), [R5420](../../scratch/exp45/5420.png), [H](../../scratch/exp45/H.png) i [wstawek](../../scratch/exp45/insertions.png). Kod nie rozstrzyga, czy podobne kształty oznaczają różne znaki.

## [R5512](https://de-crypt.org/decrypt-web/RecordsView/5512) · ASMi, cart. 1598, nr 38

Zapis obejmuje 20 wierszy pierwszego obrazu I30581. Pierwsze porównanie objęło wiersze 1, 6, 16, 19 i 20. Pozostałe 15 zrekonstruowano ze skanu i wcześniejszego szkicu, więc odczyt znaków miejscami zależy od założonego tekstu. [Zapis roboczy](sample.txt), [etykiety](shapes.tsv) i [mechaniczny wynik](sample_replay.txt) są oddzielne. Jedna litera oznacza tu lokalną nazwę kształtu, nawet gdy wygląda jak cyfra. Nawiasy kwadratowe zachowują specjalne grupy. Pojedynczy ? może ukrywać kilka kresek. Podział na słowa i wartości znaków korzystają z wcześniejszego szkicu K1.letters i porównania obrazów. Nie jest to ślepa próba ani przeniesienie bez zmian całego klucza z innej strony.

**Porównanie nazwiska.** Podstawę stanowią [transkrypcja R5511 C17](https://github.com/dbourdeau/cyphersolver/blob/main/targets/sforza1598/outside_prabal-rje_2026-11-19/transcription/R5511_p1_signs.txt) i [klucz prabal-rje](https://github.com/dbourdeau/cyphersolver/blob/main/targets/sforza1598/outside_prabal-rje_2026-11-19/key/R5511_p1_key.tsv) z [PR 825](https://github.com/dbourdeau/cyphersolver/pull/825). Dla ciągu AI AS AB AP AP AK AI AJ AC AL AM, bez dwóch dalszych znaków, wartości opublikowane dają *alissrandum*. Przy jednej zmianie AP AP → p wychodzi *aliprandum*. Na R5512 w. 19 po podobnej parze kresek widać krótką kreskę z łukiem u góry. Czytam ją jako r, podobnie jak w per. Daje to *de Aliprandis* zamiast *de Alipandis* w szkicu. W R5513 w. 18 widać podobną końcówkę. Nazwy klas prabal-rje są lokalne dla strony, więc identycznych etykiet nie przenoszę automatycznie. Kontrola pozostałych par jest opisana dalej.

**Datowanie.** W. 19 daje *ex gant die dodece ge[b/h]ruarii* i *p?trum de aliprandis*. Proponuję Gandawę, 12 lutego, i Pietra Aliprandiego. Pierwszy znak miesiąca przypomina 2. Zapis *februarii* wymaga interpretacji. Roku w tej formule brak. Zbliżenie P2 pokazuje adres z nazwiskiem Simonety i prawdopodobną wzmianką o Rzymie. P1 i P2 mają osobne numery 57 i 58. Związek adresu z zaszyfrowanym listem pozostaje otwarty.

| Wiersze | Odczyt i ograniczenie |
| --- | --- |
| 1 | Książę Geldrii i sytuacja jego córki. Znak po g jest wieloznaczny. |
| 6, 16 | Mowa o Zelandii, dniu 22 i podróży za dziesięć dni. Początek nazwy miasta w w. 6 jest uszkodzony. W w. 16 wariant Bruxela pasuje do znaków. Rachunek 12 + 10 = 22 jest wewnętrznie zgodny. |
| 19, 20 | Podpis i data przed dopiskiem. Grupa 80 jest w Zelandii. W dopisku pojawiają się galery i port Silice. Imię Karola pozostaje hipotezą. |

Za **1473** przemawiają trzy porównania. [Biografia Arnolda z Egmond](https://www.deutsche-biographie.de/sfz60723.html) datuje zastaw Geldrii na 7 grudnia 1472 i śmierć księcia na 23 lutego 1473. [Nederlandse historische bronnen, t. 2](https://www.dbnl.org/tekst/_ned017198001_01/_ned017198001_01_0003.php) podaje, że Karol Śmiały był 19–22 lutego 1473 w Zierikzee, skąd ruszył do Brukseli. Zgadza się kierunek, lecz spodziewanego przyjazdu 22 lutego to źródło nie potwierdza. [Libri & Documenti, 1982, s. 48–49](https://www.milanocastello.it/documents/461595483/478024932/Libri%26Documenti_8%2C%2B1%2B%281982%29.pdf/785ac7a6-2c1f-9fa6-506a-9675e99fc202?t=1729583606824#page=51) wymienia korespondencję Aliprandiego z 10 marca 1473 z Brukseli o Geldrii i Zelandii. To kontekst, bez bezpośredniego datowania R5512.

### Odtworzenie

Z katalogu HistoricalCiphers uruchom `python experiments/exp45_sforza_review/run.py` oraz `python -m unittest discover -s tests -p test_exp45_sforza.py`. Wymagane są pliki tekstowe EXP43 i EXP45. Lokalnie można powtórzyć test modelu przez `python scratch/exp45/seedcheck.py` i kontrolę obrazów przez `python scratch/exp45/check.py`. Ta druga komenda odbudowuje lokalne tabele i kopie odpowiedzi, bez łączenia się z GitHubem.

### Tekst i kontrola znaków

[Włoski tekst roboczy](reading_it.txt) i [tłumaczenie angielskie](reading_en.txt) mają numerację zgodną z pierwszą stroną. Włoskie nawiasy klamrowe oznaczają słowa uzupełnione lub wątpliwe. Nawiasy kwadratowe zachowują grupy. Angielskie nawiasy wskazują odpowiednie niepewne fragmenty. W w. 9–11 związek składniowy zdań jest niepewny. W w. 18 *mesi* może dotyczyć posłańców albo czasu oczekiwania. Fraza o wyjeździe kuriera w w. 19 jest domysłem.

- Spośród 391 proponowanych jednostek 89 oznaczono jako wątpliwe lub specjalne. W pozostałych 302 zapis zgadza się z roboczym kluczem po usunięciu akcentów, zmianie wielkości liter i ujednoliceniu u/v. To wynik kontroli edytorskiej. Nie potwierdza samodzielnie ani podziału, ani poprawności przypisań. Liczby nie stanowią oficjalnego wyniku.
- [Indeks](slots.tsv) pozwala znaleźć każde wystąpienie. Przy pominięciu wszystkich słów ze znakiem K, pętlą O, luką lub grupą specjalną pozostaje 275 mechanicznie prostych pozycji. Pętla O występuje 40 razy w 38 słowach. Rozwinięcia b i h pozostają kontekstowe.
- Reguła K → p obejmuje 45 par kresek w 43 pozycjach wyrazowych. Po odrzuceniu 13 wystąpień *per*, niejasnych grup i powtórek zostaje 21 różnych form. W 19 wcześniejszych edycjach EXP22–39 i EXP42 znaleziono 7 z nich dla p, 2 dla c i 0 dla ss. [Porównanie](alternatives.tsv) obejmuje wszystkie litery a–z, ss i pominięcie znaku. Odtworzenie przez `python experiments/exp45_sforza_review/compare.py`. Test korzysta z dobranego podziału na słowa.
- **Kontrpróba na R5511.** [Wykaz AP](r5511_ap.tsv) powstał z plików prabal-rje podanych wyżej. W 32 wystąpieniach AP mieści się 11 par i 10 pojedynczych etykiet. Po 3 parach oraz 7 pojedynczych AP występuje AF AK, czyli er. Prosta zamiana wyłącznie par nie rozstrzyga siedmiu pojedynczych miejsc. [Kontrola na skanie](r5511_checks.tsv) obejmuje wszystkie dziesięć miejsc przed AF AK. W C09.42 i C16.01 widać dwie niskie krzywizny pomimo różnego podziału w transkrypcji. Dwa miejsca w C15 mają po nich inny układ kropek i cyfry 3. Zmiana wszystkich AP za pomocą prostego podstawienia byłaby nieuzasadniona. [Porównanie wycinków na dysku](../../scratch/exp45/ap.png).

### Grupy liczbowe

| Grupa | Pozycje w R5512 | Hipoteza i test |
| --- | --- | --- |
| 80 | 2, 3, 4?, 5, 9, 11, 17, 20 | Karol Śmiały. Zestawić w. 3 o Geldrii i 20 o Zelandii z R5511.02 i R5513.01. |
| 70 | 5?, 11, 15 | Prawdopodobnie król Anglii Edward IV. W. 14–15 mówią o zakazie w Anglii. W R5511.12 szkic wspomina *Astinc*, szambelana i Calais. [William Hastings](https://richardiii.net/research/articles/the-expedition-of-1475/) pełnił obie funkcje. Zbieżność wymaga dalszej kontroli. |
| 90 | 15 | Bez przypisania. W R5513.16–17 występuje odrębnie od 80. Nie zakładać, że zdanie o Brukseli ma ten sam podmiot. |
| 20 | 10 | Wzmianka o pośle. Nadawca poselstwa nieustalony. |

Numerów w nawiasach nie rozwinięto do nazw w przekładzie. Porównania z innymi listami korzystają z lokalnego K1.letters i wybranych miejsc na obrazach. Grupy zapisane jak Lxx i Lx pozostają osobne od cyfr 70 i 60.

**Dalsza praca.** Priorytet mają odczyt znak po znaku bez dostępu do rekonstrukcji, rozróżnienie b/h oraz kontrola liczb i nazw. [Lokalny szkic zgłoszenia](../../scratch/cyphersolver/2638/issue.md) zawiera pełny zestaw danych tekstowych. Wysłany jako odczyt częściowy: [issue 2736](https://github.com/dbourdeau/cyphersolver/issues/2736).
