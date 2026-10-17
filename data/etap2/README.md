# Etap 2: korpus do analizy liter

Korpus z `data/clean/korpus.txt` po czyszczeniu do 21 liter włoskich i spacji. Tworzy go `src/etap2_statystyka.py`.

Są dwie wersje, bo jeszcze nie wiemy od prowadzącego, co robić z apostrofem (`l'`, `dell'`, `po'`):

- `apostrof_usuniety/`: apostrof znika, słowo zostaje (`l'` -> `l`).
- `bez_slow_z_apostrofem/`: słowa z apostrofem są usunięte w całości.

Gdy prowadzący zdecyduje, niepotrzebną wersję usuwamy.
