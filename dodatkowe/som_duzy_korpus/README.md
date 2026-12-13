# Dodatkowo: sieć Kohonena jako SOM na dużym korpusie

Wersja dodatkowa etapu 5, poza wytycznymi. Wersja zgodna z wytycznymi jest w głównym katalogu (`src/etap5_*.py`, `data/etap5/`, `report/etap5/`).

Czym różni się od wersji głównej:

| | Wersja główna (wytyczne) | Ta wersja (dodatkowa) |
|---|---|---|
| Korpus | korpus z etapu 1 („I promessi sposi”, ok. 222 tys. słów) | 244 książki z Project Gutenberg, 15 mln słów |
| Neuron zwycięski | największy sygnał (neurony liniowe, iloczyn wag i wejścia) | najmniejsza odległość euklidesowa |
| Uczenie | tylko neuron zwycięski | zwycięzca i sąsiedzi na siatce 5 x 10 (SOM) |
| Wagi początkowe | losowe z [0, 1], znormalizowane | losowe z rozkładu normalnego, znormalizowane |
| Wektory wejściowe | liczby wystąpień, znormalizowane | `log(1 + liczba)`, znormalizowane |
| Epoki | 10 000 | 200 |

Większy korpus daje gęstsze wektory (min. 31 par VO na rzeczownik), a sąsiedztwo układa podobne klastry obok siebie na mapie.

## Gdzie co jest
- `src/etap5_korpus.py`: pobiera książki (lista w `data/zrodla.tsv`, teksty w `data/raw/`, poza repo).
- `src/etap5_vo.py`: parser spaCy, pary VO, macierz 1000 x 100 (`data/macierz_vo.tsv`).
- `src/etap5_kohonen.py`: sieć SOM 5 x 10, wyniki w `report/`.
- `report/analiza.md`: ocena klastrów i pola semantyczne.

## Uruchomienie (z głównego folderu repo)
```
python dodatkowe/som_duzy_korpus/src/etap5_korpus.py
python dodatkowe/som_duzy_korpus/src/etap5_vo.py
python dodatkowe/som_duzy_korpus/src/etap5_kohonen.py
```
