# Etap 2: wyniki

Zadanie: ustalić alfabet włoski, oczyścić tekst do liter i spacji, policzyć częstość liter, entropię (`h = -Σ p_i ln p_i`), zbudować kod Huffmana (ze spacją) i porównać jego średnią długość z entropią.

## Decyzje

- **Alfabet:** 21 liter włoskich (a b c d e f g h i l m n o p q r s t u v z) + spacja = 22 symbole. Litery j, k, w, x, y są obce (Wikipedia), słowa z nimi usuwamy.
- **Akcenty:** `è`, `à`, `ò`... to w alfabecie włoskim te same litery z akcentem, więc zamieniamy je na bazowe (`è` -> `e`).
- **Apostrof:** nie jest literą, więc nie liczymy go. Dwie wersje, każda w osobnym folderze; główna to `apostrof_usuniety`:
  - `apostrof_usuniety/`: `l'` -> `l`,
  - `bez_slow_z_apostrofem/`: słowa z apostrofem usunięte.

## Porównanie wersji

| | apostrof_usuniety | bez_slow_z_apostrofem |
|---|---|---|
| Słów | 238 988 | 228 371 |
| Znaków | 1 335 600 | 1 304 608 |
| Entropia (nat/symbol) | 2,7473 | 2,7486 |
| Entropia (bit/symbol) | 3,9635 | 3,9654 |
| Średnia długość Huffmana (bit/symbol) | 4,0093 | 4,0096 |
| Efektywność kodu | 98,86% | 98,90% |

Wybór wersji prawie nie zmienia wyników (różnica w trzecim miejscu po przecinku).

Pełne tabele (procent każdej litery, kody Huffmana) i wnioski: `<wersja>/wyniki.md`.

Uruchomienie: `python src/etap2_statystyka.py` (z głównego folderu repo).
