# EXP51 · 1580, 2393, 681

18 grudnia 2026. Katalog z października był za notatkami projektu. Wysłane jako nieodczytane: [issue 2732](https://github.com/dbourdeau/cyphersolver/issues/2732), katalog 1580, jednostki 128 i 143. Bez tekstu jawnego.

## 1580 Betański

Już odczytane w projekcie: 131 (klucz 446, 96%), 130 skany 5–6 (kratka 18×18, sejm 1766, 50/81 słów) i 130 skany 2–3 (kratka 17×17 z listu 129).

Skany są w `scratch/exp51/agad/` (pięć kart 128 i pięć kart 143).

128, sygn. 149. Karta 2 to strona 1: pojedyncze litery, bez odstępów między słowami. Karty na skanie 3 to strony 2 i 3, jawny francuski, ciąg dalszy listu (generał, wuj, abbé; pan Rosen i Białystok). Klucz 446 tej strony nie czyta. Proste podstawienie francuskie odpada: ten sam algorytm odzyskuje kontrolę o tej samej długości (wynik około −2,0 na literę), a strona 1 zostaje przy około −4,3. IoC 0,071 i szczyt na e (16%) pasują do przestawienia, nie do podstawienia.

Odpis linii (pierwszy, łączenia połówek paska; kilka liter spornych) jest w `scratch/exp51/agad/read128.txt`. Na tym odpisie, z kontrolą tej samej długości:

- przestawienie kolumnowe z kluczem, szerokości 15–18: kontrola wraca do francuskiego co do litery (−1,896), strona zostaje przy −4,7 do −5,0
- płotki 2–8, kolumny w górę, kolumny zygzakiem: kontrola wraca, strona około −5,5
- kratka 17×17 z listu 129, cztery fazy obrotu i odbicie: kontrola wraca (−1,906, 288 różnych pól), strona −4,5 do −5,1 na siatce z pierwszych 17 liter każdej linii

Żaden z tych odczytów nie jest tekstem jawnym. Nieznanej kratki na brudnym odpisie nie da się tym odróżnić od szumu.

143, sygn. 164, „e 3. Mart 1771”, do „Votre Altesse”. Strony 1, 2 i 4 są jawne (księżna, wielki generał, Gdańsk, Kraśnik, konfederaci). Szyfr jest na stronie 3, prawej karcie skanu 3. W notatce `agad130` ten blok jest już opisany jako niekratka.

Strona 3 pocięta: 18 linii tekstu, pasek na dole to krawędź karty (`scratch/exp51/agad/lines143/`). Pierwszy odpis 12 linii (379 liter, `read143.txt`) czytany jak stoi daje −4,18 na literę. Klucz 446 psuje to do −6,76. Ten sam algorytm podstawienia, który odzyskuje francuską kontrolę, zostaje przy szyfrze (−4,16). To nie jest odczyt: odpis jest za gruby, żeby zamykać system. Litery siedzą grupkami (widać „de”, „le”, „la”), ale odstępy nie dzielą się na dwa rozmiary, więc to jeszcze nie słowa.

## 2393 Pandolfini

`targets/pandolfini1515`, odczyt częściowy 12 listopada 2026, klucz Dudouta v6. 592 z 771 słów dosłownie (76,8%). Kody .15. i .22. otwarte. Serwer IIIF Florencji nie odpowiada.

## 681 Taylor

Skan NARA vol. 11 klatka 0046 jest lokalnie (`scratch/exp51/v11-0046.jpg`, 7330×4767). Klucz COME RETRIBUTION, tekst jawny = szyfr minus klucz. Przy przesunięciu 0 opublikowane grupy dają `ONE OQ THE TRNINS` na początku i nie dają `BALES` na końcu. Jeśli druga kreska grupy po „brought” jest zawijasem, a nie literą, ta sama faza czyta i początek (`ONE OF THE TRAINS` po dwóch znanych poprawkach liter), i `BALES OF COTTON FOR THE`. To jest propozycja z 6 grudnia, sprawdzona jeszcze raz na skanie. Siedmiu spornych liter nie da się z tej odbitki rozstrzygnąć pewniej niż cztery wcześniejsze odpisy. Do przyjętego wyniku tego nie dopisuję.
