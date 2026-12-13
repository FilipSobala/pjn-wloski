# PJN: włoski

Projekt z Przetwarzania języka naturalnego (AGH). Filip Sobala, Dawid Sanocki.

## Co robimy
Etapy 1-3 na tym samym korpusie, etap 4 to generator zdań z interfejsem. Na koniec sprawozdanie.

1. **Etap 1:** korpus po włosku (min. 100 tys. słów), oczyszczony.
2. **Etap 2:** częstość liter, entropia, kod Huffmana.
3. **Etap 3:** częstość słów, prawo Zipfa, słowa na 90% tekstu, rdzeń języka.
4. **Etap 4:** generator struktur syntaktycznych SVO po włosku.
5. **Etap 5:** klasyfikator semantyczny rzeczowników: sieć Kohonena (50 neuronów liniowych) na wektorach kolokacji VO (1000 rzeczowników x 100 czasowników przechodnich) z korpusu etapu 1.

## Gdzie co jest
- `data/raw/`: surowa książka
- `data/clean/`: czysty korpus
- `data/etap2/`: korpus etapu 2 (tylko litery i spacje), dwa warianty apostrofu
- `data/etap5/`: kolokacje VO, wybrane czasowniki i rzeczowniki, macierz 1000 x 100
- `dodatkowe/`: rzeczy ponad wytyczne (wersja SOM na dużym korpusie)
- `src/`: skrypty, jeden na etap
- `report/`: wyniki etapów (`report/etap2/`, `report/etap3/`, `report/etap4/`, `report/etap5/`), decyzje projektowe (`report/notatki.md`)

## Etap 1: jak
1. Książka z Project Gutenberg do `data/raw/`.
2. `python src/etap1_korpus.py`
3. Czyszczenie: tekst od pierwszego rozdziału do słowa FINE (bez strony tytułowej, studium Scherilla, spisu rozdziałów, Introduzione i reklamy wydawcy), bez nagłówków `CAPITOLO`, podpisów ilustracji, przypisów bibliograficznych i liczb rzymskich (`xvii`, `iv`).
4. Wynik: `data/clean/korpus.txt` (same małe litery i słowa, 222 038 słów).

## Etap 2: jak
1. `python src/etap2_statystyka.py`
2. Alfabet: 21 liter włoskich + spacja. Akcenty zamieniamy na litery bazowe (è -> e), słowa z innymi znakami (j, k, w, x, y, æ...) usuwamy.
3. Apostrof: dwa warianty, główny to `apostrof_usuniety` (uzasadnienie w `report/notatki.md`):
   - `apostrof_usuniety`: `l'` -> `l`,
   - `bez_slow_z_apostrofem`: takie słowa wypadają.
4. Wyniki: `report/etap2/<wariant>/wyniki.md` (częstość, entropia, kody Huffmana, wnioski), porównanie wersji: `report/etap2/README.md`.

## Etap 3: jak
1. `pip install -r requirements.txt` (matplotlib do wykresu).
2. `python src/etap3_slowa.py` (potrzebuje korpusów z etapu 2).
3. Liczymy częstość słów, dopasowujemy prawo Zipfa (`f = C / r^s`), liczymy, ile słów daje 90% tekstu, i wyznaczamy rdzeń: 100 słów z największą liczbą różnych sąsiadów w grafie (krawędź = słowa stoją obok siebie w tekście).
4. Obie wersje apostrofu. Wyniki: `report/etap3/<wariant>/wyniki.md` i `zipf.png`, porównanie: `report/etap3/README.md`.

## Etap 4: jak
1. `python src/etap4_generator.py` (bez dodatkowych pakietów, otwiera przeglądarkę).
2. Użytkownik wybiera po kolei S, V i O, a zdanie, drzewo składniowe i użyte reguły zmieniają się na żywo. Do wyboru 14 czasów (indicativo, condizionale, congiuntivo), formy twierdząca, przecząca, pytająca i rozkazująca (także grzecznościowa `Lei`/`Loro`) oraz strona czynna i bierna (z `essere` albo `venire`).
3. Słownik: `src/etap4_slownik.py` (108 rzeczowników, 106 przymiotników, 114 czasowników), gramatyka: `src/etap4_gramatyka.py`, interfejs: `src/etap4_ui.html`.
4. Testy: `python src/etap4_test.py`. Opis: `report/etap4/README.md`.

## Etap 5: jak
1. `pip install -r requirements.txt` (numpy, spaCy i model `it_core_news_md`).
2. `python src/etap5_vo.py`: w korpusie z etapu 1 parser szuka kolokacji czasownik + dopełnienie bliższe, wybiera 100 czasowników przechodnich i 1000 rzeczowników i zapisuje 1000 wektorów po 100 liczb wystąpień (`data/etap5/macierz_vo.tsv`).
3. `python src/etap5_kohonen.py`: sieć Kohonena według wytycznych: 50 neuronów liniowych, zwycięzca = największy sygnał, uczony tylko zwycięzca, wagi losowe z [0, 1] i znormalizowane, wejścia znormalizowane, 10 000 epok. Wyniki w `report/etap5/`.
4. Analiza klastrów, pola semantyczne i puste neurony: `report/etap5/analiza.md`.

## Dodatkowo
`dodatkowe/som_duzy_korpus/`: wersja poza wytycznymi. Sieć z sąsiedztwem (SOM 5 x 10) na korpusie 15 mln słów, dla porównania z wersją główną. Opis w `dodatkowe/som_duzy_korpus/README.md`.

## Podział pracy

**Filip Sobala**
- Etap 1: wybór korpusu („I promessi sposi”), pobranie z Project Gutenberg i podstawowe czyszczenie tekstu
- Etap 2: częstość liter, entropia i kod Huffmana
- Etap 4: generator SVO, czyli słownik, gramatyka (odmiana w 14 czasach, rodzajniki, przymiotniki, klityki, strona bierna z essere), interfejs, drzewo składniowe i testy
- Etap 5: kolokacje VO z parserem spaCy, sieć Kohonena i analiza klastrów
- Dodatkowo: SOM na dużym korpusie (`dodatkowe/som_duzy_korpus/`)
- README i notatki z decyzjami projektowymi

**Dawid Sanocki**
- Etap 3: częstość słów, prawo Zipfa, słowa potrzebne do zrozumienia 90% tekstu, rdzeń języka
- Etap 4: rozkaźnik grzecznościowy Lei/Loro i strona bierna z venire (gramatyka, interfejs, testy, opis)
- Etap 1: dokładniejsze czyszczenie korpusu (strona tytułowa, studium Scherilla, nagłówki rozdziałów, podpisy ilustracji, przypisy, liczby rzymskie), przeliczenie etapów 1, 2, 3 i 5 i aktualizacja wyników w dokumentacji, w tym nowa ocena klastrów sieci Kohonena
- Sprawozdanie
