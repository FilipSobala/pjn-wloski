# Etap 2: wyniki (apostrof_usuniety)

- Słów przed czyszczeniem: 239215
- Usunięte słowa z apostrofem: 0
- Usunięte słowa ze znakiem spoza alfabetu (j, k, w, x, y, æ...): 227
- Słów po czyszczeniu: 238988
- Znaków (litery i spacje): 1335600
- Liczba symboli: 22 (21 liter + spacja)

## Częstość symboli i kod Huffmana

| Symbol | Liczba | Procent | Kod Huffmana | Długość |
|---|---|---|---|---|
| spacja | 238987 | 17.894% | `111` | 3 |
| e | 132316 | 9.907% | `010` | 3 |
| a | 125893 | 9.426% | `001` | 3 |
| i | 105710 | 7.915% | `1100` | 4 |
| o | 105316 | 7.885% | `1011` | 4 |
| n | 79798 | 5.975% | `1000` | 4 |
| r | 72320 | 5.415% | `0111` | 4 |
| t | 66676 | 4.992% | `0110` | 4 |
| l | 61850 | 4.631% | `0000` | 4 |
| s | 59536 | 4.458% | `11011` | 5 |
| c | 50952 | 3.815% | `10101` | 5 |
| d | 40936 | 3.065% | `10011` | 5 |
| u | 39006 | 2.920% | `10010` | 5 |
| p | 32424 | 2.428% | `00011` | 5 |
| m | 26358 | 1.973% | `110101` | 6 |
| v | 24943 | 1.868% | `110100` | 6 |
| g | 19001 | 1.423% | `101000` | 6 |
| h | 14576 | 1.091% | `000100` | 6 |
| f | 11535 | 0.864% | `1010011` | 7 |
| b | 10671 | 0.799% | `1010010` | 7 |
| q | 8464 | 0.634% | `0001011` | 7 |
| z | 8332 | 0.624% | `0001010` | 7 |

## Entropia a kod Huffmana

- Entropia (ln): 2.7473 nat/symbol
- Entropia (log2): 3.9635 bit/symbol
- Średnia długość kodu Huffmana: 4.0093 bit/symbol
- Różnica (Huffman - entropia): 0.0458 bit/symbol
- Efektywność kodu (entropia / średnia długość): 98.86%
- Dla porównania kod o stałej długości: 5 bit/symbol

## Wnioski

- Najczęstszy symbol to spacja (17.9%), z liter: e, a, i, o, n. Włoski ma dużo samogłosek, bo prawie każde słowo kończy się samogłoską.
- Najrzadsze litery: f, b, q, z. Dostają najdłuższe kody.
- Huffman daje częstym symbolom krótkie kody, a rzadkim długie. Kod jest prefiksowy (żaden kod nie jest początkiem innego), więc tekst da się jednoznacznie odkodować.
- Średnia długość kodu (4.0093 bit) jest większa od entropii (3.9635 bit) o mniej niż 1 bit, zgodnie z teorią (H <= L < H + 1). Entropia to dolna granica: żaden kod znak po znaku nie może być krótszy.
- Huffman jest ok. 20% krótszy niż kod o stałej długości 5 bitów.
- Entropię liczymy w natach (ln, jak w zadaniu) i w bitach (log2). Kod Huffmana jest binarny, więc porównujemy go z entropią w bitach.
