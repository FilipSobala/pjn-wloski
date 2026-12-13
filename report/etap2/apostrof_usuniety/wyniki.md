# Etap 2: wyniki (apostrof_usuniety)

- Słów przed czyszczeniem: 222038
- Usunięte słowa z apostrofem: 0
- Usunięte słowa ze znakiem spoza alfabetu (j, k, w, x, y, æ...): 36
- Słów po czyszczeniu: 222002
- Znaków (litery i spacje): 1239533
- Liczba symboli: 22 (21 liter + spacja)

## Częstość symboli i kod Huffmana

| Symbol | Liczba | Procent | Kod Huffmana | Długość |
|---|---|---|---|---|
| spacja | 222001 | 17.910% | `111` | 3 |
| e | 122677 | 9.897% | `010` | 3 |
| a | 117183 | 9.454% | `001` | 3 |
| o | 98149 | 7.918% | `1100` | 4 |
| i | 96925 | 7.819% | `1011` | 4 |
| n | 74245 | 5.990% | `1001` | 4 |
| r | 67201 | 5.421% | `0111` | 4 |
| t | 61940 | 4.997% | `0110` | 4 |
| l | 56610 | 4.567% | `0000` | 4 |
| s | 55598 | 4.485% | `11011` | 5 |
| c | 47721 | 3.850% | `11010` | 5 |
| d | 37921 | 3.059% | `10001` | 5 |
| u | 36305 | 2.929% | `10000` | 5 |
| p | 30143 | 2.432% | `00011` | 5 |
| m | 24019 | 1.938% | `101011` | 6 |
| v | 23445 | 1.891% | `101010` | 6 |
| g | 17423 | 1.406% | `101000` | 6 |
| h | 13741 | 1.109% | `000100` | 6 |
| f | 10717 | 0.865% | `1010011` | 7 |
| b | 9895 | 0.798% | `1010010` | 7 |
| q | 7945 | 0.641% | `0001011` | 7 |
| z | 7729 | 0.624% | `0001010` | 7 |

## Entropia a kod Huffmana

- Entropia (ln): 2.7474 nat/symbol
- Entropia (log2): 3.9637 bit/symbol
- Średnia długość kodu Huffmana: 4.0096 bit/symbol
- Różnica (Huffman - entropia): 0.0459 bit/symbol
- Efektywność kodu (entropia / średnia długość): 98.85%
- Dla porównania kod o stałej długości: 5 bit/symbol

## Wnioski

- Najczęstszy symbol to spacja (17.9%), z liter: e, a, o, i, n. Włoski ma dużo samogłosek, bo prawie każde słowo kończy się samogłoską.
- Najrzadsze litery: f, b, q, z. Dostają najdłuższe kody.
- Huffman daje częstym symbolom krótkie kody, a rzadkim długie. Kod jest prefiksowy (żaden kod nie jest początkiem innego), więc tekst da się jednoznacznie odkodować.
- Średnia długość kodu (4.0096 bit) jest większa od entropii (3.9637 bit) o mniej niż 1 bit, zgodnie z teorią (H <= L < H + 1). Entropia to dolna granica: żaden kod znak po znaku nie może być krótszy.
- Huffman jest ok. 20% krótszy niż kod o stałej długości 5 bitów.
- Entropię liczymy w natach (ln, jak w zadaniu) i w bitach (log2). Kod Huffmana jest binarny, więc porównujemy go z entropią w bitach.
