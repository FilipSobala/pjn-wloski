# Etap 3: wyniki

Zadanie: policzyć częstość słów, sprawdzić prawo Zipfa, policzyć, ile słów daje 90% tekstu, i wyznaczyć rdzeń języka.

## Jak liczymy

- **Korpus:** ten sam co w etapie 2 (`data/etap2/<wersja>/korpus.txt`), obie wersje apostrofu; główna to `apostrof_usuniety`.
- **Zipf:** sortujemy słowa od najczęstszego (ranga 1) i dopasowujemy prostą w skali log-log: `f = C / r^s`. Zipf mówi, że s jest bliskie 1.
- **90%:** ile najczęstszych słów razem daje 90% wszystkich wystąpień.
- **Rdzeń:** graf, w którym dwa słowa są połączone, jeśli choć raz stoją obok siebie w tekście. Rdzeń to 100 słów z największą liczbą różnych sąsiadów.

## Porównanie wersji

| | apostrof_usuniety | bez_slow_z_apostrofem |
|---|---|---|
| Słów | 238 988 | 228 371 |
| Różnych słów | 21 440 | 21 361 |
| s (Zipf) | 1,124 | 1,113 |
| R^2 (log-log) | 0,973 | 0,973 |
| Słów na 90% tekstu | 5 013 | 5 219 |
| Rdzeń pokrywa tekstu | 47,4% | 47,2% |

Obie wersje spełniają prawo Zipfa w przybliżeniu (s ok. 1,1). W wersji `apostrof_usuniety` w rdzeniu są skróty `l`, `d`, `s` (z `l'`, `d'`, `s'`), w drugiej wersji ich nie ma.

Pełne tabele i wnioski: `<wersja>/wyniki.md`, wykres: `<wersja>/zipf.png`, lista słów na 90% tekstu: `<wersja>/lista_90.tsv`.

Uruchomienie: `pip install -r requirements.txt`, potem `python src/etap3_slowa.py` (z głównego folderu repo).
