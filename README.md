# PJN: włoski

Projekt z Przetwarzania języka naturalnego (AGH). Filip Sobala, Dawid Sanocki.

## Co robimy
3 etapy, każdy na tym samym korpusie. Na koniec sprawozdanie.

1. **Etap 1:** korpus po włosku (min. 100 tys. słów), oczyszczony.
2. **Etap 2:** częstość liter, entropia, kod Huffmana.
3. **Etap 3:** poznamy na labie.

## Gdzie co jest
- `data/raw/`: surowa książka
- `data/clean/`: czysty korpus
- `data/etap2/`: korpus etapu 2 (tylko litery i spacje), dwa warianty apostrofu
- `src/`: skrypty, jeden na etap
- `report/`: wyniki etapów (`report/etap2/`), wątpliwości i pytania do prowadzącego (`report/notatki.md`)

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
