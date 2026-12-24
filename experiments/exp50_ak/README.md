# EXP50 · Trzy kartki Inspektoratu AK w Częstochowie

18 grudnia 2026. Katalogi 4889, 4890, 4891. Piaseckiego nie ruszałem. Zgłoszenie bez odczytu: [issue 2716](https://github.com/dbourdeau/cyphersolver/issues/2716). Stan do wznowienia po skróceniu kontekstu jest w tym pliku.

Transkrypcja: `experiments/exp47_polskie_archiwa/AK.tsv`. Skany: `scratch/exp47/original/4889_5.jpg`, `4890_8.jpg`, `4891_10.jpg`.

## Kartki

| Katalog | Zapis | Powtórzenia |
| --- | --- | --- |
| 4889 | 83 trójki, maszynopis, fol. 3 | 75 różnych. Osiem grup po dwa razy, w tym kolejne 545 545. Grupa 009 czytelna |
| 4890 | 25 trójek, rękopis, fol. 6 | wszystkie różne. Jedyna wspólna z 4889 to 656. Krótki nagłówek czytany jako Bej albo Baj, nie jest kluczem ani adresatem |
| 4891 | pary z kropkami, fol. 8 | kropki leżą na linii pisma i rozdzielają pary. Lewa krawędź obu wierszy jest urwana. Cyfry pod pieczęcią zostają ze znakiem zapytania. Końcowy zawijas to nie cyfra |

Drugi odczyt skanu 4889 i 4890 zgadza się z TSV. Sumy kontrolne pozycji cyfr są na poziomie przypadku.

## Jak łamano inne szyfry AK

Sanatorium (Jedynak, PHW 2016, dok. 3–4) złamano, bo UB zabrało kartę klucza razem z depeszą. Tablica jest oknem dziesięciu liter w wierszu, hasło na przekątnej, alfabet `abcdefghijklłmnoprstuwyzż.`, ostatni wiersz bez ł. Cztery wydrukowane depesze schodzą się z tą tablicą. Przypis „Odjeżdżam zaraz” jest pisownią redaktora; kratka 20 daje i, więc szyfr czyta `odieżdżamzaraz.`

Iskra-Dog złamano z częściowego tekstu jawnego: wiersze są kolejnymi literami alfabetu, a hasło stoi w pierwszej kolumnie, nie na przekątnej.

Rozkaz z 10 października 1943 zostawia klucz szyfru ten sam, „S…”. Maski R.10 i R.11 są słowami, nie tymi trójkami. „Szyfr 436” to wskaźnik radiowy depeszy Okulickiego, nie klucz tych kartek. Sygn. 41 w pracy Adamus-Kowalik to rozliczenia i wykazy; klucza z tej teczki tam nie ma. Fonds w USHMM (2015.61) jest tylko w czytelni.

## Kontrole, które przeszły

`push.py` szyfruje 83 i 35 liter korpusu tablicą Sanatorium i odzyskuje zdanie w całości. Polszczyzna tej długości ma wynik około −9,0. Losowe pary po tym samym wspinaniu kończą przy −15,0.

`push2.py` odzyskuje dodatek cyfrowy 4 nałożony na Sanatorium oraz 83 litery zaszyfrowane oknem pierwszej kolumny.

## Wynik na kartkach

Żaden z tych systemów nie czyta kartek.

| Układ | Najlepszy wynik | Przeciw kontroli |
| --- | --- | --- |
| Sanatorium, wolne hasło, obie osie, odrzucenie jednej cyfry trójki albo przegrupowanie strumienia na pary | około −14,2 do −15,1 | polski −9,0, ślepa próba −15,0 |
| Ten sam klucz „sanatorium” plus dodatek o okresie 1, 2 albo 3 | −14,3 do −17,4 | kontrola odzyskała dodatek |
| Okno pierwszej kolumny, wolne hasło | −14,2 do −15,1 na 4889 i 4891 | kontrola odzyskała zdanie |

4890 ma tylko 25 grup. Krótki tekst dopasowuje się do około −10,9 i daje ciągi w rodzaju `actwarowa.zadła.wył.taokn`. To nie jest odczyt.

## Czego z tego nie wynika

Swobodna książka kodowa przy 83 żetonach i 75 typach nie ma progu jednoznaczności. Takiego odczytu nie wolno zgadywać. Warunek powrotu zostaje ten sam: karta klucza albo tekst jawny z tej teczki albo z sąsiedniej jednostki Inspektoratu Częstochowa.
