# Etap 5: analiza semantyczna, sieć Kohonena

Cel: sieć Kohonena, która grupuje rzeczowniki według znaczenia na podstawie tego, z jakimi czasownikami przechodnimi występują (frazy VO, np. `mangiare il pane`, `bere il vino`).

## Jak zrobiliśmy (zgodnie z wytycznymi)

| Wytyczna | U nas |
|---|---|
| 100 popularnych czasowników przechodnich | 100 czasowników z największą liczbą dopełnień bliższych w korpusie (`data/etap5/czasowniki.tsv`), bez posiłkowych i modalnych (`essere`, `stare`, `potere`, `dovere`, `volere`) |
| 1000 popularnych rzeczowników | 1000 najczęstszych rzeczowników korpusu spośród tych, które choć raz są dopełnieniem jednego ze 100 czasowników (`data/etap5/rzeczowniki.tsv`) |
| korpus z etapu 1 (min. 100 tys. słów) | „I promessi sposi”, 222 tys. słów (270 tys. tokenów z interpunkcją), ten sam zakres tekstu co w etapie 1 |
| liczba wystąpień kolokacji dla każdego rzeczownika i czasownika | parser zależnościowy spaCy (`it_core_news_md`) szuka par czasownik + dopełnienie bliższe i liczy je po formach podstawowych, więc `mangiò il pane` i `mangiavano pane` to ta sama kolokacja |
| 1000 wektorów po 100 wartości | `data/etap5/macierz_vo.tsv` |
| neurony liniowe, zwycięzca = największy sygnał | sygnał neuronu = iloczyn skalarny wag i wejścia, wygrywa największy |
| uczymy tylko zwycięzcę | `w <- w + eta * (x - w)`, potem normalizacja `w`; pozostałe neurony bez zmian |
| wagi losowe z [0, 1], znormalizowane | wagi z rozkładu jednostajnego [0, 1], wektor wag ma długość 1 |
| wektory wejściowe znormalizowane | wektor liczb wystąpień podzielony przez swoją długość |
| 50 neuronów | 50 |
| 10 000 epok | 10 000 epok po 1000 rzeczowników (10 mln kroków), współczynnik uczenia od 0,1 do 0,001 |

Pliki: `src/etap5_vo.py` (kolokacje i wektory), `src/etap5_kohonen.py` (sieć), wyniki w `report/etap5/` (`klastry.md`, `przypisania.tsv`, `neurony.png`).

## Dane

- Kolokacji VO w korpusie: 5942 (4368 różnych). W macierzy 1000 x 100: 3696, czyli średnio 3,7 na rzeczownik.
- 417 rzeczowników ma tylko jedną kolokację, 230 dwie. Wektory są więc bardzo rzadkie: w większości jedna lub dwie niezerowe składowe.
- Najczęstsze czasowniki: `fare`, `avere`, `dare`, `vedere`, `mettere`, `prendere`, `dire`, `trovare`, `portare`, `sentire`.

## Wyniki uczenia

- Średni sygnał zwycięzcy (podobieństwo rzeczownika do wag jego neuronu, maks. 1): 0,208 przed uczeniem, 0,829 po 10 000 epok. Już po 1000 epok jest 0,828, a od ok. 6000 epok nie zmienia się wcale.
- Wszystkie 50 neuronów ma rzeczowniki, żaden nie jest pusty.
- Rozmiary klastrów są bardzo nierówne: dwa największe mają 183 i 129 rzeczowników, a 14 neuronów ma 5 lub mniej (jeden ma tylko 1).
- To samo przy trzech innych ziarnach losowania (1, 2, 3): 0 pustych neuronów, największy klaster 178-183 rzeczowniki, średni sygnał 0,828-0,833.

## Jak sieć podzieliła rzeczowniki

Prawie każdy neuron „specjalizuje się” w jednym czasowniku: jego waga dla tego czasownika jest bliska 1, a reszta bliska 0 (`klastry.md`, linia „Czasowniki”). Rzeczownik trafia do neuronu swojego najczęstszego czasownika. Powód: wektory mają zwykle 1-2 niezerowe składowe, więc po normalizacji leżą prawie dokładnie na osi jednego czasownika.

Ocena klastrów: **J** (jednorodne pole semantyczne), **C** (wyraźny rdzeń i słowa spoza pola), **F** (frazeologia: rzeczowniki łączy stały związek z czasownikiem, nie znaczenie), **N** (niejednorodny).

| Neuron | Czasownik | Rzeczowniki (przykłady) | Pole | Ocena |
|---|---|---|---|---|
| #33 | sentire | vergogna, rabbia, fame, rimorso, orrore, pietà, rumor, bisbiglio | uczucia i doznania (to, co się czuje lub słyszy) | J |
| #7 | accrescere | passione, disposizione, persuasione | stany wewnętrzne | J |
| #15 | provare (+ sapere) | curiosità, invidia, gioia, ira, desiderio, allegrezza | uczucia | C |
| #46 | indicare, esprimere | impazienza, agitazione, affetto, tormento, fiducia | uczucia wyrażane | C |
| #34 | mostrare, ripetere | disprezzo, sdegno, maraviglia, timore, canzone, formola | uczucia okazywane i powtarzane teksty | C |
| #19 | attraversare | sala, spazio, orto, bosco, cortile | miejsca | C |
| #3 | visitare | palazzo, villa, parrocchia, chiesa, ammalato, infermo | miejsca i chorzy odwiedzani | C |
| #38 | costeggiare | fianco, confine, canale | brzegi i granice | C |
| #0 | scoprire | casetta, campanile | budynki | C |
| #28 | aprire, chiudere | finestra, bocca, uscio, sportello, armadio, adito | to, co się otwiera i zamyka | C |
| #23 | passare | cancello, ponte, stecconato, porta, muro, processione | przejścia i przeszkody | C |
| #4 | raccontare | avventura, storia, accaduto, accidente, avvenimento, circostanza | opowieści i zdarzenia | C |
| #10 | dire | parola, parolina, bugia, verità, silenzio, no, preghiera | wypowiedzi (plus osoby: re, conte, oste) | C |
| #9 | ricevere | danaro, premio, risposta, avviso, addio, sollievo | to, co się dostaje | C |
| #24 | portare | abito, livrea, roba, fiasco, piatto, arma, spada, croce | rzeczy noszone | C |
| #49 | chiamare | guardiano, console, sagrestano, cappellano, curato, donna | ludzie | C |
| #29 | usare | violenza, artifizio, misericordia, venerazione, baldanza | sposoby postępowania | C |
| #30 | formare | crocchio, lega, massa, catena | zbiorowości | C |
| #21 | battere | palma, pugno, dente | części ciała | C |
| #40 | accettare | ricompensa, condizione | to, co się przyjmuje | C |
| #27 | fare | inchino, saluto, festa, cerimonia, colpo, spettacolo | `fare` + rzeczownik | F |
| #18 | dare | occhiata, retta, spinta, benedizione, udienza, avvertimento | `dare` + rzeczownik | F |
| #17 | mettere | mano, piede, dito, mente | `mettere mano/piede` | F |
| #20 | prendere | partito, misura, rincorsa, cura, impegno, terra | `prendere` + rzeczownik | F |
| #42 | riprendere | fiato, filo, animo, corso, racconto | `riprendere fiato/animo` (plus osoby) | F |
| pozostałe 25 | avere, vedere, trovare, tenere, toccare + scrivere... | np. `avere`: bisogno, governatore, motivo, luna, sonno, pelle | brak wspólnego pola | N |

Podsumowanie: 2 neurony jednorodne, 18 częściowo jednorodnych, 5 frazeologicznych, 25 niejednorodnych. Granica J/C: w klastrze J do pola pasuje ok. 3/4 rzeczowników lub więcej, w C mniej, ale rdzeń jest wyraźny.

## Pola semantyczne

Wyraźne pola, które sieć wytworzyła sama: uczucia i stany wewnętrzne (#33, #15, #46, #34, #7), miejsca i budynki (#19, #3, #38, #0), rzeczy otwierane (#28), przejścia (#23), opowieści i wypowiedzi (#4, #10), rzeczy noszone (#24), to, co się dostaje lub przyjmuje (#9, #40), ludzie (#49), sposoby postępowania (#29), zbiorowości (#30), części ciała (#21). To ok. 11 pól, z czego największe są uczucia (5 neuronów) i miejsca (4).

Najlepiej działają czasowniki o wąskim znaczeniu (`sentire`, `provare`, `attraversare`, `aprire`, `raccontare`): ich dopełnienia naprawdę należą do jednego pola. Gdy neuron dzieli dwa czasowniki o różnym znaczeniu, klaster się rozjeżdża: #1 łączy `toccare` (fondo, tasto, petto) ze `scrivere` (trattato, dispaccio, lettera), więc teksty nie mają tu osobnego klastra. Czasowniki ogólne (`avere`, `fare`, `vedere`, `trovare`, `tenere`) łączą się z czymkolwiek, więc ich neurony są niejednorodne, a przy tym największe (183, 129 i 80 rzeczowników dla `fare`, `avere` i `vedere`).

## Czy są neurony, które się niczego nie nauczyły

Nie. Każdy neuron wygrał w czasie uczenia (najmniej #12: 10 000 razy, czyli 1 rzeczownik x 10 000 epok) i każdy ma po uczeniu co najmniej 1 rzeczownik. Tak samo przy trzech innych ziarnach.

Powód: wektory wejściowe wskazują w ok. 100 różnych kierunkach (osie czasowników), a neuronów jest tylko 50. Losowe wagi z [0, 1] różnią się na tyle, że każdy neuron jest najbliżej przynajmniej jednej grupy wektorów i od pierwszej epoki ją „przejmuje”. Gdyby wektory były gęste i podobne do siebie, część neuronów nigdy by nie wygrała.

## Wnioski

- Sieć grupuje rzeczowniki, ale przy 222 tys. słów korpusu wektory są za rzadkie (średnio 3,7 kolokacji na rzeczownik), żeby uchwycić podobieństwo między wieloma czasownikami naraz. Klaster to w praktyce „rzeczowniki, których najczęstszym czasownikiem jest X”.
- Gdy czasownik ma wąskie znaczenie, taki klaster jest polem semantycznym (uczucia, miejsca, opowieści, rzeczy otwierane).
- Żaden neuron nie jest martwy, ale rozmiary klastrów są bardzo nierówne.
- Większy korpus daje gęstsze wektory i dużo lepsze klastry. Sprawdziliśmy to dodatkowo w `dodatkowe/som_duzy_korpus/` (15 mln słów, sieć z sąsiedztwem): tam 28 z 50 neuronów jest jednorodnych.

## Uruchomienie

```
pip install -r requirements.txt
python src/etap5_vo.py        # kolokacje VO i macierz 1000 x 100 (ok. 10 s)
python src/etap5_kohonen.py   # sieć Kohonena, 10 000 epok (ok. 35-100 s, zależnie od komputera)
```
