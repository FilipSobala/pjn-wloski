# Etap 5: dane do analizy semantycznej

- `zrodla.tsv`: lista 244 książek z Project Gutenberg (id, autor, tytuł, liczba słów), razem ok. 15 mln słów. Same teksty (`raw/`) nie są w repo, pobiera je `dodatkowe/som_duzy_korpus/src/etap5_korpus.py`.
- `pary_vo.tsv`: pary czasownik + dopełnienie bliższe (lematy) występujące co najmniej 2 razy, z liczbą wystąpień.
- `czasowniki.tsv`: 100 czasowników przechodnich z największą liczbą dopełnień.
- `rzeczowniki.tsv`: 1000 rzeczowników najczęściej będących dopełnieniem tych czasowników.
- `macierz_vo.tsv`: wektory rzeczowników (wiersze) x czasowniki (kolumny), w komórce liczba par VO.
- `statystyki.txt`: liczba akapitów, tokenów i par VO.

Pliki tworzy `dodatkowe/som_duzy_korpus/src/etap5_vo.py` (parser zależnościowy spaCy `it_core_news_md`).
