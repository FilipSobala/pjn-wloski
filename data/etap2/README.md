# Etap 2: korpus do analizy liter

Korpus z `data/clean/korpus.txt` po czyszczeniu do 21 liter włoskich i spacji. Tworzy go `src/etap2_statystyka.py`.

Są dwie wersje obsługi apostrofu (`l'`, `dell'`, `po'`). Główna to `apostrof_usuniety`, druga służy do porównania:

- `apostrof_usuniety/`: apostrof znika, słowo zostaje (`l'` -> `l`).
- `bez_slow_z_apostrofem/`: słowa z apostrofem są usunięte w całości.

Wyniki obu wersji różnią się dopiero w trzecim miejscu po przecinku.
