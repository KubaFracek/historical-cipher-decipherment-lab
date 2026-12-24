# EXP49 · R5512, adres i domknięcie odczytu

18 grudnia 2026. Kontynuacja EXP45 i zgłoszenia pracy [#2699](https://github.com/dbourdeau/cyphersolver/issues/2699). Bez nowej ślepej transkrypcji: podział na słowa i etykiety pochodzą z wcześniejszego szkicu, sprawdzonego na obrazie. Wysłane jako odczyt częściowy: [issue 2736](https://github.com/dbourdeau/cyphersolver/issues/2736).

## Adres na drugiej stronie

DECODE R5512, obraz I30581, strona P2. Pismo jawne, nie szyfr:

```text
Dño Cicho Simonete a Roma
oratori in campo de flore
ppe messer Firman
```

Czytam to jako *Domino Cicco Simonetta, a Roma, oratori in Campo de' Fiori, per messer Firman*. Na tej samej karcie jest ołówkowa 58 i pieczęć z notą kartonu 1597 (29). Szyfr jest na P1, ołówek 57, w rekordzie kartonu 1598 nr 38. Wspólny rekord DECODE łączy obie strony. Nie wynika z tego, że Cicco był w Rzymie w dniu listu.

## Udział słów

`python experiments/exp49_r5512/count.py` liczy 391 pól z `exp45_sforza_review/slots.tsv`.

| Klasa | Liczba |
| --- | ---: |
| Słowa, które dają sens | 347 |
| Kody zostawione jako numery | 13 |
| Luki, w tym *apreoia* i *becho* | 31 |

347 / 378 = 91,8% tekstu poza kodami. 347 / 391 = 88,7%, gdy kody liczyć jako nieodczytane. Próg 95% nie jest osiągnięty. Odczyt zostaje częściowy.

Pętla z kreską w prawo jest h, bez niej b, według tabeli EXP46. *Gheler*, *Bruxela*, *Brabant*, *gebruarii* i *Che* stoją na tej regule. *Becho* / *hecho* nadal nie jest słowem.

## Kody

- **80.** Ten sam człowiek jest w Zelandii w R5511 i w R5512, trzyma syna księcia Geldrii i układa małżeństwo córki. To propozycja Karola Śmiałego. Nazwiska nie ma na karcie.
- **70.** W R5511 hrabia Hastings, szambelan 70, jest w Calais. W R5512 70 wydaje w Anglii zakaz ładowania towarów. To propozycja Edwarda IV.
- **22.** Data, dwudziesty drugi, nie kryptonim.
- **90, 100, M, L, Lx, Lxx, Lxxxx, DC.** Zostają otwarte. R5513 wysyła Ferry'ego de Cluny do 90, a opata Casanovy do 100. To za mało, żeby wpisać imię.
- **Silice.** Litery dają *silice*. Nie poprawiam tego na Zierikzee.

Rok 1473 jest zgodny z pobytem Karola w Zelandii i ze śmiercią Arnolda z Egmond 23 lutego, ale na karcie roku nie ma. Formuła to Gandawa, 12 lutego, Piotr Aliprandi.

## Czego nie domykam

*Apreoia* ma pełne wartości znaków i nie daje słowa. *Becho* też. Reszta luk to pojedyncze niepewne kreski. Ten stan jest w [issue 2736](https://github.com/dbourdeau/cyphersolver/issues/2736).
