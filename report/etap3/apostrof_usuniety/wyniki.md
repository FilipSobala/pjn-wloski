# Etap 3: wyniki (apostrof_usuniety)

- Słów w tekście: 238988
- Różnych słów: 21440
- Słowa występujące raz: 11167

## Najczęstsze słowa

| Ranga | Słowo | Liczba | Procent | Ranga * liczba |
|---|---|---|---|---|
| 1 | e | 10267 | 4.30% | 10267 |
| 2 | che | 7055 | 2.95% | 14110 |
| 3 | di | 6738 | 2.82% | 20214 |
| 4 | a | 4960 | 2.08% | 19840 |
| 5 | il | 4318 | 1.81% | 21590 |
| 6 | la | 4076 | 1.71% | 24456 |
| 7 | un | 4020 | 1.68% | 28140 |
| 8 | non | 3592 | 1.50% | 28736 |
| 9 | in | 3579 | 1.50% | 32211 |
| 10 | per | 2941 | 1.23% | 29410 |
| 11 | si | 2281 | 0.95% | 25091 |
| 12 | l | 2179 | 0.91% | 26148 |
| 13 | con | 2045 | 0.86% | 26585 |
| 14 | una | 2031 | 0.85% | 28434 |
| 15 | le | 1824 | 0.76% | 27360 |
| 16 | d | 1797 | 0.75% | 28752 |
| 17 | piu | 1759 | 0.74% | 29903 |
| 18 | da | 1704 | 0.71% | 30672 |
| 19 | era | 1617 | 0.68% | 30723 |
| 20 | ma | 1555 | 0.65% | 31100 |
| 21 | se | 1451 | 0.61% | 30471 |
| 22 | del | 1448 | 0.61% | 31856 |
| 23 | gli | 1310 | 0.55% | 30130 |
| 24 | come | 1298 | 0.54% | 31152 |
| 25 | i | 1238 | 0.52% | 30950 |
| 26 | al | 1050 | 0.44% | 27300 |
| 27 | quel | 1018 | 0.43% | 27486 |
| 28 | della | 1007 | 0.42% | 28196 |
| 29 | ne | 941 | 0.39% | 27289 |
| 30 | s | 861 | 0.36% | 25830 |

## Prawo Zipfa

Zipf: liczba wystąpień f słowa o randze r to ok. C / r^s, gdzie s jest bliskie 1. Na wykresie log-log punkty powinny leżeć na prostej.

- Dopasowane s: 1.124
- C: 52639
- R^2 dopasowania w skali log-log: 0.973
- Wykres: `zipf.png`

| Ranga | Liczba | Z prawa Zipfa (C / r^s) |
|---|---|---|
| 1 | 10267 | 52639 |
| 2 | 7055 | 24159 |
| 5 | 4318 | 8629 |
| 10 | 2941 | 3960 |
| 50 | 547 | 649 |
| 100 | 314 | 298 |
| 500 | 54 | 49 |
| 1000 | 25 | 22 |
| 5000 | 4 | 4 |
| 10000 | 2 | 2 |

## Słowa na 90% tekstu

- 5013 najczęstszych słów (23.4% słownika) daje 90% wszystkich wystąpień.
- Pełna lista tych słów (ranga, słowo, liczba, pokrycie narastająco): `lista_90.tsv`.
- Dla porównania 50%: 117 słów.
- Dla porównania 75%: 959 słów.
- Dla porównania 95%: 9882 słów.

## Rdzeń języka

Graf: wierzchołek to słowo, krawędź łączy dwa słowa, jeśli choć raz stoją obok siebie w tekście. Rdzeń to 100 słów z największą liczbą różnych sąsiadów (stopień wierzchołka).

- Wierzchołków: 21440, krawędzi: 122615
- Rdzeń pokrywa 47.4% wszystkich wystąpień słów.
- Wspólnych słów z top 100 częstości: 87

| Nr | Słowo | Sąsiadów | Liczba wystąpień |
|---|---|---|---|
| 1 | e | 6295 | 10267 |
| 2 | di | 4487 | 6738 |
| 3 | che | 3620 | 7055 |
| 4 | a | 3275 | 4960 |
| 5 | il | 2589 | 4318 |
| 6 | la | 2513 | 4076 |
| 7 | un | 2316 | 4020 |
| 8 | per | 2237 | 2941 |
| 9 | in | 2207 | 3579 |
| 10 | non | 1888 | 3592 |
| 11 | si | 1663 | 2281 |
| 12 | l | 1639 | 2179 |
| 13 | d | 1545 | 1797 |
| 14 | da | 1518 | 1704 |
| 15 | con | 1482 | 2045 |
| 16 | le | 1467 | 1824 |
| 17 | piu | 1422 | 1759 |
| 18 | ma | 1401 | 1555 |
| 19 | una | 1342 | 2031 |
| 20 | del | 1297 | 1448 |
| 21 | come | 1133 | 1298 |
| 22 | i | 1065 | 1238 |
| 23 | al | 1043 | 1050 |
| 24 | della | 997 | 1007 |
| 25 | era | 997 | 1617 |
| 26 | gli | 992 | 1310 |
| 27 | ne | 949 | 941 |
| 28 | se | 856 | 1451 |
| 29 | o | 825 | 692 |
| 30 | lo | 805 | 847 |
| 31 | de | 786 | 683 |
| 32 | cosi | 779 | 674 |
| 33 | alla | 776 | 746 |
| 34 | s | 717 | 861 |
| 35 | anche | 678 | 785 |
| 36 | quel | 677 | 1018 |
| 37 | nel | 654 | 562 |
| 38 | quella | 603 | 793 |
| 39 | poi | 568 | 628 |
| 40 | senza | 563 | 455 |
| 41 | aveva | 562 | 757 |
| 42 | dell | 529 | 424 |
| 43 | all | 479 | 439 |
| 44 | quando | 473 | 488 |
| 45 | io | 470 | 632 |
| 46 | renzo | 470 | 590 |
| 47 | qualche | 465 | 481 |
| 48 | ora | 464 | 459 |
| 49 | perche | 460 | 430 |
| 50 | chi | 456 | 547 |
| 51 | delle | 431 | 356 |
| 52 | ci | 422 | 538 |
| 53 | due | 413 | 507 |
| 54 | dal | 409 | 282 |
| 55 | nella | 408 | 343 |
| 56 | disse | 406 | 616 |
| 57 | loro | 399 | 467 |
| 58 | mi | 397 | 414 |
| 59 | questo | 393 | 561 |
| 60 | cosa | 383 | 589 |
| 61 | suo | 380 | 619 |
| 62 | ogni | 373 | 437 |
| 63 | sua | 367 | 581 |
| 64 | altro | 365 | 550 |
| 65 | dove | 365 | 327 |
| 66 | tanto | 364 | 384 |
| 67 | tutto | 364 | 530 |
| 68 | vi | 362 | 355 |
| 69 | questa | 359 | 421 |
| 70 | sempre | 355 | 335 |
| 71 | li | 354 | 326 |
| 72 | gia | 352 | 338 |
| 73 | dalla | 351 | 265 |
| 74 | fu | 348 | 323 |
| 75 | tra | 346 | 376 |
| 76 | qui | 344 | 370 |
| 77 | col | 329 | 243 |
| 78 | tutti | 327 | 407 |
| 79 | uno | 327 | 443 |
| 80 | lucia | 326 | 400 |
| 81 | bene | 323 | 373 |
| 82 | fosse | 319 | 421 |
| 83 | lui | 319 | 589 |
| 84 | son | 311 | 307 |
| 85 | subito | 301 | 291 |
| 86 | gran | 298 | 361 |
| 87 | ha | 295 | 451 |
| 88 | altri | 294 | 357 |
| 89 | ch | 292 | 367 |
| 90 | ai | 290 | 192 |
| 91 | ad | 286 | 210 |
| 92 | pero | 280 | 228 |
| 93 | que | 280 | 306 |
| 94 | sul | 277 | 216 |
| 95 | eran | 275 | 253 |
| 96 | mai | 274 | 263 |
| 97 | far | 272 | 412 |
| 98 | fatto | 269 | 392 |
| 99 | dopo | 267 | 315 |
| 100 | alle | 259 | 204 |

## Wnioski

- Włoski w tym korpusie spełnia prawo Zipfa w przybliżeniu: s = 1.12 (bliskie 1), punkty na wykresie log-log układają się prawie w prostą. Odchylenia są na początku (kilka najczęstszych słów) i na końcu (dużo słów występujących raz).
- Mało słów robi większość tekstu: 5013 słów daje 90% wystąpień.
- Rdzeń to głównie słowa funkcyjne (rodzajniki, przyimki, spójniki, zaimki). Stoją obok prawie każdego innego słowa, więc mają najwięcej połączeń. Rdzeń prawie pokrywa się z listą najczęstszych słów.
