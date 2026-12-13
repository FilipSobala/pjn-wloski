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
| Słów | 222 002 | 212 151 |
| Znaków | 1 239 533 | 1 210 705 |
| Entropia (nat/symbol) | 2,7474 | 2,7487 |
| Entropia (bit/symbol) | 3,9637 | 3,9655 |
| Średnia długość Huffmana (bit/symbol) | 4,0096 | 4,0090 |
| Efektywność kodu | 98,85% | 98,91% |

Wybór wersji prawie nie zmienia wyników (różnica w trzecim miejscu po przecinku).

Pełne tabele (procent każdej litery, kody Huffmana) i wnioski: `<wersja>/wyniki.md`.

Uruchomienie: `python src/etap2_statystyka.py` (z głównego folderu repo).
