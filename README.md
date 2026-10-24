# PJN: włoski

Projekt z Przetwarzania języka naturalnego (AGH). Filip Sobala, Dawid Sanocki.

## Co robimy
3 etapy, każdy na tym samym korpusie. Na koniec sprawozdanie.

1. **Etap 1:** korpus po włosku (min. 100 tys. słów), oczyszczony.
2. **Etap 2:** częstość liter, entropia, kod Huffmana.
3. **Etap 3:** częstość słów, prawo Zipfa, słowa na 90% tekstu, rdzeń języka.

## Gdzie co jest
- `data/raw/`: surowa książka
- `data/clean/`: czysty korpus
- `data/etap2/`: korpus etapu 2 (tylko litery i spacje), dwa warianty apostrofu
- `src/`: skrypty, jeden na etap
- `report/`: wyniki etapów (`report/etap2/`, `report/etap3/`), wątpliwości i pytania do prowadzącego (`report/notatki.md`)

## Etap 1: jak
1. Książka z Project Gutenberg do `data/raw/`.
2. `python src/etap1_korpus.py`
3. Wynik: `data/clean/korpus.txt` (same małe litery i słowa).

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
