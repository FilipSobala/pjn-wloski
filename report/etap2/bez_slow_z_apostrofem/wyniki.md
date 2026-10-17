# Etap 2: wyniki (bez_slow_z_apostrofem)

- Słów przed czyszczeniem: 239215
- Usunięte słowa z apostrofem: 10633
- Usunięte słowa ze znakiem spoza alfabetu (j, k, w, x, y, æ...): 211
- Słów po czyszczeniu: 228371
- Znaków (litery i spacje): 1304608
- Liczba symboli: 22 (21 liter + spacja)

## Częstość symboli i kod Huffmana

| Symbol | Liczba | Procent | Kod Huffmana | Długość |
|---|---|---|---|---|
| spacja | 228370 | 17.505% | `111` | 3 |
| e | 130194 | 9.980% | `010` | 3 |
| a | 124872 | 9.572% | `001` | 3 |
| i | 105686 | 8.101% | `1100` | 4 |
| o | 104710 | 8.026% | `1011` | 4 |
| n | 78491 | 6.016% | `1001` | 4 |
| r | 72158 | 5.531% | `0111` | 4 |
| t | 65933 | 5.054% | `0110` | 4 |
| s | 58397 | 4.476% | `0000` | 4 |
| l | 56466 | 4.328% | `11011` | 5 |
| c | 49858 | 3.822% | `10101` | 5 |
| d | 37745 | 2.893% | `10001` | 5 |
| u | 37677 | 2.888% | `10000` | 5 |
| p | 32128 | 2.463% | `00011` | 5 |
| m | 26096 | 2.000% | `110101` | 6 |
| v | 24667 | 1.891% | `110100` | 6 |
| g | 18848 | 1.445% | `101000` | 6 |
| h | 14131 | 1.083% | `000100` | 6 |
| f | 11526 | 0.883% | `1010011` | 7 |
| b | 10618 | 0.814% | `1010010` | 7 |
| z | 8293 | 0.636% | `0001011` | 7 |
| q | 7744 | 0.594% | `0001010` | 7 |

## Entropia a kod Huffmana

- Entropia (ln): 2.7486 nat/symbol
- Entropia (log2): 3.9654 bit/symbol
- Średnia długość kodu Huffmana: 4.0096 bit/symbol
- Różnica (Huffman - entropia): 0.0442 bit/symbol
- Efektywność kodu (entropia / średnia długość): 98.90%
- Dla porównania kod o stałej długości: 5 bit/symbol

## Wnioski

- Najczęstszy symbol to spacja (17.5%), z liter: e, a, i, o, n. Włoski ma dużo samogłosek, bo prawie każde słowo kończy się samogłoską.
- Najrzadsze litery: f, b, z, q. Dostają najdłuższe kody.
- Huffman daje częstym symbolom krótkie kody, a rzadkim długie. Kod jest prefiksowy (żaden kod nie jest początkiem innego), więc tekst da się jednoznacznie odkodować.
- Średnia długość kodu (4.0096 bit) jest większa od entropii (3.9654 bit) o mniej niż 1 bit, zgodnie z teorią (H <= L < H + 1). Entropia to dolna granica: żaden kod znak po znaku nie może być krótszy.
- Huffman jest ok. 20% krótszy niż kod o stałej długości 5 bitów.
- Entropię liczymy w natach (ln, jak w zadaniu) i w bitach (log2). Kod Huffmana jest binarny, więc porównujemy go z entropią w bitach.
