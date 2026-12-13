# Etap 2: wyniki (bez_slow_z_apostrofem)

- Słów przed czyszczeniem: 222038
- Usunięte słowa z apostrofem: 9851
- Usunięte słowa ze znakiem spoza alfabetu (j, k, w, x, y, æ...): 36
- Słów po czyszczeniu: 212151
- Znaków (litery i spacje): 1210705
- Liczba symboli: 22 (21 liter + spacja)

## Częstość symboli i kod Huffmana

| Symbol | Liczba | Procent | Kod Huffmana | Długość |
|---|---|---|---|---|
| spacja | 212150 | 17.523% | `111` | 3 |
| e | 120679 | 9.968% | `010` | 3 |
| a | 116223 | 9.600% | `001` | 3 |
| o | 97575 | 8.059% | `1100` | 4 |
| i | 96907 | 8.004% | `1011` | 4 |
| n | 73006 | 6.030% | `1001` | 4 |
| r | 67047 | 5.538% | `0111` | 4 |
| t | 61218 | 5.056% | `0110` | 4 |
| s | 54507 | 4.502% | `0000` | 4 |
| l | 51758 | 4.275% | `11011` | 5 |
| c | 46676 | 3.855% | `10101` | 5 |
| u | 35046 | 2.895% | `10001` | 5 |
| d | 34951 | 2.887% | `10000` | 5 |
| p | 29865 | 2.467% | `00011` | 5 |
| m | 23779 | 1.964% | `110101` | 6 |
| v | 23184 | 1.915% | `110100` | 6 |
| g | 17297 | 1.429% | `101000` | 6 |
| h | 13323 | 1.100% | `000100` | 6 |
| f | 10709 | 0.885% | `1010011` | 7 |
| b | 9844 | 0.813% | `1010010` | 7 |
| z | 7690 | 0.635% | `0001011` | 7 |
| q | 7271 | 0.601% | `0001010` | 7 |

## Entropia a kod Huffmana

- Entropia (ln): 2.7487 nat/symbol
- Entropia (log2): 3.9655 bit/symbol
- Średnia długość kodu Huffmana: 4.0090 bit/symbol
- Różnica (Huffman - entropia): 0.0435 bit/symbol
- Efektywność kodu (entropia / średnia długość): 98.91%
- Dla porównania kod o stałej długości: 5 bit/symbol

## Wnioski

- Najczęstszy symbol to spacja (17.5%), z liter: e, a, o, i, n. Włoski ma dużo samogłosek, bo prawie każde słowo kończy się samogłoską.
- Najrzadsze litery: f, b, z, q. Dostają najdłuższe kody.
- Huffman daje częstym symbolom krótkie kody, a rzadkim długie. Kod jest prefiksowy (żaden kod nie jest początkiem innego), więc tekst da się jednoznacznie odkodować.
- Średnia długość kodu (4.0090 bit) jest większa od entropii (3.9655 bit) o mniej niż 1 bit, zgodnie z teorią (H <= L < H + 1). Entropia to dolna granica: żaden kod znak po znaku nie może być krótszy.
- Huffman jest ok. 20% krótszy niż kod o stałej długości 5 bitów.
- Entropię liczymy w natach (ln, jak w zadaniu) i w bitach (log2). Kod Huffmana jest binarny, więc porównujemy go z entropią w bitach.
