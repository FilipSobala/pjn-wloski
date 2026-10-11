# PJN: włoski

Projekt z Przetwarzania języka naturalnego (AGH). Filip Sobala, Dawid Sanocki.

## Co robimy
3 etapy, każdy na tym samym korpusie. Na koniec sprawozdanie.

1. **Etap 1:** korpus po włosku (min. 100 tys. słów), oczyszczony.
2. **Etap 2:** poznamy na labie.
3. **Etap 3:** poznamy na labie.

## Gdzie co jest
- `data/raw/`: surowa książka
- `data/clean/`: czysty korpus
- `src/`: skrypty, jeden na etap
- `report/`: notatki do sprawozdania

## Etap 1: jak
1. Książka z Project Gutenberg do `data/raw/`.
2. `python src/etap1_korpus.py`
3. Wynik: `data/clean/korpus.txt` (same małe litery i słowa).
