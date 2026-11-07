# Etap 3: wyniki (bez_slow_z_apostrofem)

- Słów w tekście: 228371
- Różnych słów: 21361
- Słowa występujące raz: 11148

## Najczęstsze słowa

| Ranga | Słowo | Liczba | Procent | Ranga * liczba |
|---|---|---|---|---|
| 1 | e | 10265 | 4.49% | 10265 |
| 2 | che | 7055 | 3.09% | 14110 |
| 3 | di | 6738 | 2.95% | 20214 |
| 4 | a | 4871 | 2.13% | 19484 |
| 5 | il | 4318 | 1.89% | 21590 |
| 6 | la | 4076 | 1.78% | 24456 |
| 7 | un | 3616 | 1.58% | 25312 |
| 8 | non | 3592 | 1.57% | 28736 |
| 9 | in | 3579 | 1.57% | 32211 |
| 10 | per | 2941 | 1.29% | 29410 |
| 11 | si | 2281 | 1.00% | 25091 |
| 12 | con | 2045 | 0.90% | 24540 |
| 13 | una | 2031 | 0.89% | 26403 |
| 14 | le | 1824 | 0.80% | 25536 |
| 15 | piu | 1759 | 0.77% | 26385 |
| 16 | da | 1640 | 0.72% | 26240 |
| 17 | era | 1617 | 0.71% | 27489 |
| 18 | ma | 1555 | 0.68% | 27990 |
| 19 | se | 1451 | 0.64% | 27569 |
| 20 | del | 1448 | 0.63% | 28960 |
| 21 | gli | 1310 | 0.57% | 27510 |
| 22 | come | 1298 | 0.57% | 28556 |
| 23 | i | 1238 | 0.54% | 28474 |
| 24 | al | 1050 | 0.46% | 25200 |
| 25 | quel | 1018 | 0.45% | 25450 |
| 26 | della | 1007 | 0.44% | 26182 |
| 27 | lo | 847 | 0.37% | 22869 |
| 28 | ne | 835 | 0.37% | 23380 |
| 29 | quella | 793 | 0.35% | 22997 |
| 30 | anche | 785 | 0.34% | 23550 |

## Prawo Zipfa

Zipf: liczba wystąpień f słowa o randze r to ok. C / r^s, gdzie s jest bliskie 1. Na wykresie log-log punkty powinny leżeć na prostej.

- Dopasowane s: 1.113
- C: 47241
- R^2 dopasowania w skali log-log: 0.973
- Wykres: `zipf.png`

| Ranga | Liczba | Z prawa Zipfa (C / r^s) |
|---|---|---|
| 1 | 10265 | 47241 |
| 2 | 7055 | 21846 |
| 5 | 4318 | 7881 |
| 10 | 2941 | 3644 |
| 50 | 488 | 608 |
| 100 | 283 | 281 |
| 500 | 52 | 47 |
| 1000 | 24 | 22 |
| 5000 | 4 | 4 |
| 10000 | 2 | 2 |

## Słowa na 90% tekstu

- 5219 najczęstszych słów (24.4% słownika) daje 90% wszystkich wystąpień.
- Pełna lista tych słów (ranga, słowo, liczba, pokrycie narastająco): `lista_90.tsv`.
- Dla porównania 50%: 120 słów.
- Dla porównania 75%: 1030 słów.
- Dla porównania 95%: 10078 słów.

## Rdzeń języka

Graf: wierzchołek to słowo, krawędź łączy dwa słowa, jeśli choć raz stoją obok siebie w tekście. Rdzeń to 100 słów z największą liczbą różnych sąsiadów (stopień wierzchołka).

- Wierzchołków: 21361, krawędzi: 120258
- Rdzeń pokrywa 47.2% wszystkich wystąpień słów.
- Wspólnych słów z top 100 częstości: 85

| Nr | Słowo | Sąsiadów | Liczba wystąpień |
|---|---|---|---|
| 1 | e | 6463 | 10265 |
| 2 | di | 4512 | 6738 |
| 3 | che | 3713 | 7055 |
| 4 | a | 3253 | 4871 |
| 5 | il | 2585 | 4318 |
| 6 | la | 2507 | 4076 |
| 7 | un | 2296 | 3616 |
| 8 | per | 2264 | 2941 |
| 9 | in | 2233 | 3579 |
| 10 | non | 1922 | 3592 |
| 11 | si | 1663 | 2281 |
| 12 | con | 1542 | 2045 |
| 13 | le | 1468 | 1824 |
| 14 | da | 1463 | 1640 |
| 15 | una | 1453 | 2031 |
| 16 | piu | 1434 | 1759 |
| 17 | ma | 1407 | 1555 |
| 18 | del | 1294 | 1448 |
| 19 | era | 1188 | 1617 |
| 20 | come | 1147 | 1298 |
| 21 | i | 1064 | 1238 |
| 22 | al | 1043 | 1050 |
| 23 | della | 997 | 1007 |
| 24 | gli | 997 | 1310 |
| 25 | se | 880 | 1451 |
| 26 | ne | 836 | 835 |
| 27 | o | 827 | 692 |
| 28 | lo | 805 | 847 |
| 29 | cosi | 785 | 674 |
| 30 | alla | 776 | 746 |
| 31 | anche | 706 | 785 |
| 32 | quel | 671 | 1018 |
| 33 | nel | 654 | 562 |
| 34 | quella | 610 | 793 |
| 35 | aveva | 581 | 757 |
| 36 | poi | 573 | 628 |
| 37 | senza | 560 | 455 |
| 38 | io | 547 | 632 |
| 39 | ora | 481 | 459 |
| 40 | quando | 481 | 488 |
| 41 | renzo | 480 | 590 |
| 42 | qualche | 464 | 481 |
| 43 | perche | 458 | 430 |
| 44 | chi | 454 | 547 |
| 45 | altro | 443 | 550 |
| 46 | delle | 431 | 356 |
| 47 | due | 430 | 507 |
| 48 | ci | 427 | 538 |
| 49 | loro | 426 | 467 |
| 50 | dal | 409 | 282 |
| 51 | nella | 408 | 343 |
| 52 | ogni | 408 | 437 |
| 53 | disse | 407 | 616 |
| 54 | mi | 397 | 414 |
| 55 | uno | 394 | 443 |
| 56 | questo | 390 | 561 |
| 57 | cosa | 381 | 589 |
| 58 | suo | 379 | 619 |
| 59 | tutto | 374 | 530 |
| 60 | dove | 371 | 327 |
| 61 | vi | 370 | 355 |
| 62 | tanto | 366 | 384 |
| 63 | sua | 364 | 581 |
| 64 | sempre | 360 | 335 |
| 65 | questa | 358 | 421 |
| 66 | fu | 354 | 323 |
| 67 | li | 353 | 326 |
| 68 | dalla | 351 | 265 |
| 69 | gia | 351 | 338 |
| 70 | tutti | 348 | 407 |
| 71 | qui | 347 | 370 |
| 72 | tra | 347 | 364 |
| 73 | ha | 335 | 451 |
| 74 | col | 329 | 243 |
| 75 | lucia | 329 | 400 |
| 76 | eran | 326 | 253 |
| 77 | lui | 325 | 589 |
| 78 | bene | 323 | 373 |
| 79 | fosse | 322 | 421 |
| 80 | altra | 311 | 305 |
| 81 | son | 310 | 307 |
| 82 | altri | 303 | 357 |
| 83 | subito | 302 | 291 |
| 84 | gran | 299 | 361 |
| 85 | ai | 291 | 192 |
| 86 | ad | 286 | 210 |
| 87 | esser | 285 | 232 |
| 88 | pero | 284 | 228 |
| 89 | ho | 280 | 385 |
| 90 | far | 279 | 412 |
| 91 | sul | 277 | 216 |
| 92 | suoi | 276 | 265 |
| 93 | mai | 273 | 263 |
| 94 | dopo | 271 | 315 |
| 95 | fatto | 270 | 392 |
| 96 | alle | 259 | 204 |
| 97 | allora | 255 | 229 |
| 98 | prima | 253 | 297 |
| 99 | quelle | 247 | 280 |
| 100 | ben | 245 | 183 |

## Wnioski

- Włoski w tym korpusie spełnia prawo Zipfa w przybliżeniu: s = 1.11 (bliskie 1), punkty na wykresie log-log układają się prawie w prostą. Odchylenia są na początku (kilka najczęstszych słów) i na końcu (dużo słów występujących raz).
- Mało słów robi większość tekstu: 5219 słów daje 90% wystąpień.
- Rdzeń to głównie słowa funkcyjne (rodzajniki, przyimki, spójniki, zaimki). Stoją obok prawie każdego innego słowa, więc mają najwięcej połączeń. Rdzeń prawie pokrywa się z listą najczęstszych słów.
