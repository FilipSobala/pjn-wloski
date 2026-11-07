# PJN: włoski

Projekt z Przetwarzania języka naturalnego (AGH). Filip Sobala, Dawid Sanocki.

## Co robimy
Etapy 1-3 na tym samym korpusie, etap 4 to generator zdań z interfejsem. Na koniec sprawozdanie.

1. **Etap 1:** korpus po włosku (min. 100 tys. słów), oczyszczony.
2. **Etap 2:** częstość liter, entropia, kod Huffmana.
3. **Etap 3:** częstość słów, prawo Zipfa, słowa na 90% tekstu, rdzeń języka.
4. **Etap 4:** generator struktur syntaktycznych SVO po włosku.
5. **Etap 5:** klasyfikator semantyczny rzeczowników: sieć Kohonena (50 neuronów) na wektorach par VO (1000 rzeczowników x 100 czasowników przechodnich).

## Gdzie co jest
- `data/raw/`: surowa książka
- `data/clean/`: czysty korpus
- `data/etap2/`: korpus etapu 2 (tylko litery i spacje), dwa warianty apostrofu
- `data/etap5/`: lista książek większego korpusu, pary VO i macierz 1000 x 100
- `src/`: skrypty, jeden na etap
- `report/`: wyniki etapów (`report/etap2/`, `report/etap3/`, `report/etap4/`, `report/etap5/`), wątpliwości i pytania do prowadzącego (`report/notatki.md`)

## Etap 1: jak
1. Książka z Project Gutenberg do `data/raw/`.
2. `python src/etap1_korpus.py`
3. Wynik: `data/clean/korpus.txt` (same małe litery i słowa, 239 215 słów).

## Etap 2: jak
1. `python src/etap2_statystyka.py`
2. Alfabet: 21 liter włoskich + spacja. Akcenty zamieniamy na litery bazowe (è -> e), słowa z innymi znakami (j, k, w, x, y, æ...) usuwamy.
3. Apostrof: dwa warianty, do decyzji prowadzącego:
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
2. Użytkownik wybiera po kolei S, V i O, a zdanie, drzewo składniowe i użyte reguły zmieniają się na żywo. Do wyboru 14 czasów (indicativo, condizionale, congiuntivo), formy twierdząca, przecząca, pytająca i rozkazująca oraz strona czynna i bierna.
3. Słownik: `src/etap4_slownik.py` (108 rzeczowników, 106 przymiotników, 114 czasowników), gramatyka: `src/etap4_gramatyka.py`, interfejs: `src/etap4_ui.html`.
4. Testy: `python src/etap4_test.py`. Opis: `report/etap4/README.md`.

## Etap 5: jak
1. `pip install -r requirements.txt` (numpy, spaCy i model `it_core_news_md`).
2. `python src/etap5_korpus.py`: pobiera ok. 15 mln słów włoskiej prozy z Project Gutenberg (jedna książka z etapu 1 daje za mało par VO dla 1000 rzeczowników).
3. `python src/etap5_vo.py`: parser zależnościowy wyciąga pary czasownik + dopełnienie bliższe, wybiera 100 czasowników przechodnich i 1000 rzeczowników, zapisuje macierz `data/etap5/macierz_vo.tsv`.
4. `python src/etap5_kohonen.py`: sieć Kohonena 5 x 10 (50 neuronów), wyniki w `report/etap5/` (`klastry.md`, `mapa.png`, `umatrix.png`, `przypisania.tsv`).
5. Analiza klastrów (pola semantyczne, puste neurony): `report/etap5/analiza.md`.
