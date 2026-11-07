# Etap 5: analiza semantyczna, sieć Kohonena

Cel: sieć Kohonena, która grupuje rzeczowniki według znaczenia na podstawie tego, z jakimi czasownikami przechodnimi występują (frazy VO, np. `mangiare il pane`, `bere il vino`).

## Jak zrobiliśmy (zgodnie z wytycznymi)

| Wytyczna | U nas |
|---|---|
| 100 popularnych czasowników przechodnich | 100 czasowników z największą liczbą dopełnień bliższych w korpusie (`data/etap5/czasowniki.tsv`), bez posiłkowych i modalnych (`essere`, `stare`, `potere`, `dovere`, `volere`) |
| 1000 popularnych rzeczowników | 1000 najczęstszych rzeczowników korpusu spośród tych, które choć raz są dopełnieniem jednego ze 100 czasowników (`data/etap5/rzeczowniki.tsv`) |
| korpus z etapu 1 (min. 100 tys. słów) | „I promessi sposi”, 239 tys. słów (290 tys. tokenów z interpunkcją) |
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

- Kolokacji VO w korpusie: 6277 (4647 różnych). W macierzy 1000 x 100: 3765, czyli średnio 3,8 na rzeczownik.
- 407 rzeczowników ma tylko jedną kolokację, 235 dwie. Wektory są więc bardzo rzadkie: w większości jedna lub dwie niezerowe składowe.
- Najczęstsze czasowniki: `fare`, `avere`, `dare`, `vedere`, `mettere`, `prendere`, `dire`, `trovare`, `portare`, `sentire`.

## Wyniki uczenia

- Średni sygnał zwycięzcy (podobieństwo rzeczownika do wag jego neuronu, maks. 1): 0,209 przed uczeniem, 0,831 po 10 000 epok. Wartość ustala się po ok. 5000 epok.
- Wszystkie 50 neuronów ma rzeczowniki, żaden nie jest pusty.
- Rozmiary klastrów są bardzo nierówne: dwa największe mają 185 i 136 rzeczowników, a 17 neuronów ma 5 lub mniej.
- To samo przy trzech innych ziarnach losowania: 0 pustych neuronów, największy klaster 182-184 rzeczowniki, średni sygnał 0,828-0,836.

## Jak sieć podzieliła rzeczowniki

Prawie każdy neuron „specjalizuje się” w jednym czasowniku: jego waga dla tego czasownika jest bliska 1, a reszta bliska 0 (`klastry.md`, linia „Czasowniki”). Rzeczownik trafia do neuronu swojego najczęstszego czasownika. Powód: wektory mają zwykle 1-2 niezerowe składowe, więc po normalizacji leżą prawie dokładnie na osi jednego czasownika.

Ocena klastrów: **J** (jednorodne pole semantyczne), **C** (wyraźny rdzeń i słowa spoza pola), **F** (frazeologia: rzeczowniki łączy stały związek z czasownikiem, nie znaczenie), **N** (niejednorodny).

| Neuron | Czasownik | Rzeczowniki (przykłady) | Pole | Ocena |
|---|---|---|---|---|
| #25 | provare | invidia, gioia, ira, curiosità, desiderio, ribrezzo | uczucia | J |
| #33 | sentire | vergogna, rabbia, fame, rimorso, orrore, smania | uczucia i doznania | J |
| #31 | attraversare | sala, orto, bosco, cortile, città, piazza, campo | miejsca | J |
| #34 | aprire | bocca, finestra, uscio, sportello, adito | to, co się otwiera | J |
| #36 | raccontare | avventura, storia, avvenimento, accidente, circostanza | opowieści i zdarzenia | C |
| #28 | scrivere | trattato, poemetto, elogio, esortazione, lettera | teksty | C |
| #38 | dire | parola, bugia, verità, preghiera, silenzio, no | wypowiedzi (plus osoby: re, conte) | C |
| #49 | ripetere | canzone, formola, minaccia | wypowiedzi | C |
| #22 | finire | frase, racconto, conversa | wypowiedzi | C |
| #18 | ricevere | danaro, premio, bacio, risposta, avviso | to, co się dostaje | C |
| #46 | portare | abito, roba, fiasco, piatto, arma, croce, spada | rzeczy noszone | C |
| #17 | passare | ponte, cancello, porta, muro, stecconato | przejścia i przeszkody | C |
| #43 | vedere | lago, sole, albero, montagna, pietra, portico, raggio | rzeczy widziane | C |
| #3 | visitare | palazzo, villa, parrocchia, ammalato | miejsca odwiedzane | C |
| #8 | mangiare | boccone, pane | jedzenie | C |
| #35 | godere | fama, comodo, credito | dobra niematerialne | C |
| #37 | usare | violenza, misericordia, artifizio, arte | sposoby postępowania | C |
| #40 | seguire | convoglio, sentiero, corso, indicazione | drogi | C |
| #32 | esprimere | impazienza, agitazione | uczucia | C |
| #23 | scoprire | paese, campanile | miejsca | C |
| #6 | aiutare | ospite, duca, donna | ludzie | C |
| #27 | fare | inchino, saluto, chiasso, festa, sforzo, cerimonia | `fare` + rzeczownik | F |
| #39 | dare | occhiata, retta, spinta, benedizione, udienza, ordine | `dare` + rzeczownik | F |
| #20 | mettere | mano, piede, dito, mente | `mettere mano/piede` | F |
| pozostałe 26 | avere, prendere, trovare, tenere, toccare... | np. `avere`: governatore, motivo, luna, sonno, pelle | brak wspólnego pola | N |

Podsumowanie: 4 neurony jednorodne, 17 częściowo jednorodnych, 3 frazeologiczne, 26 niejednorodnych.

## Pola semantyczne

Wyraźne pola, które sieć wytworzyła sama: uczucia (#25, #33, #32), miejsca (#31, #3, #23), rzeczy otwierane (#34), teksty i wypowiedzi (#28, #38, #49, #22, #36), rzeczy noszone (#46), to, co się dostaje (#18), jedzenie (#8), drogi i przejścia (#17, #40). To ok. 9 pól.

Najlepiej działają czasowniki o wąskim znaczeniu (`provare`, `attraversare`, `aprire`, `scrivere`): ich dopełnienia naprawdę należą do jednego pola. Czasowniki ogólne (`avere`, `fare`, `prendere`, `trovare`, `tenere`) łączą się z czymkolwiek, więc ich neurony są niejednorodne, a przy tym największe (185 i 136 rzeczowników dla `fare` i `avere`).

## Czy są neurony, które się niczego nie nauczyły

Nie. Każdy neuron wygrał w czasie uczenia (najmniej #23: 19 996 razy, czyli 2 rzeczowniki x 10 000 epok) i każdy ma po uczeniu co najmniej 2 rzeczowniki. Tak samo przy trzech innych ziarnach.

Powód: wektory wejściowe wskazują w ok. 100 różnych kierunkach (osie czasowników), a neuronów jest tylko 50. Losowe wagi z [0, 1] różnią się na tyle, że każdy neuron jest najbliżej przynajmniej jednej grupy wektorów i od pierwszej epoki ją „przejmuje”. Gdyby wektory były gęste i podobne do siebie, część neuronów nigdy by nie wygrała.

## Wnioski

- Sieć grupuje rzeczowniki, ale przy 239 tys. słów korpusu wektory są za rzadkie (średnio 3,8 kolokacji na rzeczownik), żeby uchwycić podobieństwo między wieloma czasownikami naraz. Klaster to w praktyce „rzeczowniki, których najczęstszym czasownikiem jest X”.
- Gdy czasownik ma wąskie znaczenie, taki klaster jest polem semantycznym (uczucia, miejsca, teksty, rzeczy otwierane).
- Żaden neuron nie jest martwy, ale rozmiary klastrów są bardzo nierówne.
- Większy korpus daje gęstsze wektory i dużo lepsze klastry. Sprawdziliśmy to dodatkowo w `dodatkowe/som_duzy_korpus/` (15 mln słów, sieć z sąsiedztwem): tam 28 z 50 neuronów jest jednorodnych.

## Uruchomienie

```
pip install -r requirements.txt
python src/etap5_vo.py        # kolokacje VO i macierz 1000 x 100 (ok. 10 s)
python src/etap5_kohonen.py   # sieć Kohonena, 10 000 epok (ok. 35 s)
```
