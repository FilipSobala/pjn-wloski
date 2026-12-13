# Etap 3: wyniki (apostrof_usuniety)

- Słów w tekście: 222002
- Różnych słów: 19071
- Słowa występujące raz: 9767

## Najczęstsze słowa

| Ranga | Słowo | Liczba | Procent | Ranga * liczba |
|---|---|---|---|---|
| 1 | e | 9496 | 4.28% | 9496 |
| 2 | che | 6692 | 3.01% | 13384 |
| 3 | di | 6248 | 2.81% | 18744 |
| 4 | a | 4678 | 2.11% | 18712 |
| 5 | il | 3937 | 1.77% | 19685 |
| 6 | un | 3849 | 1.73% | 23094 |
| 7 | la | 3794 | 1.71% | 26558 |
| 8 | in | 3397 | 1.53% | 27176 |
| 9 | non | 3379 | 1.52% | 30411 |
| 10 | per | 2809 | 1.27% | 28090 |
| 11 | si | 2175 | 0.98% | 23925 |
| 12 | una | 1967 | 0.89% | 23604 |
| 13 | con | 1961 | 0.88% | 25493 |
| 14 | l | 1919 | 0.86% | 26866 |
| 15 | d | 1677 | 0.76% | 25155 |
| 16 | piu | 1671 | 0.75% | 26736 |
| 17 | le | 1664 | 0.75% | 28288 |
| 18 | da | 1600 | 0.72% | 28800 |
| 19 | era | 1545 | 0.70% | 29355 |
| 20 | ma | 1458 | 0.66% | 29160 |
| 21 | se | 1390 | 0.63% | 29190 |
| 22 | del | 1265 | 0.57% | 27830 |
| 23 | come | 1262 | 0.57% | 29026 |
| 24 | gli | 1248 | 0.56% | 29952 |
| 25 | i | 1139 | 0.51% | 28475 |
| 26 | quel | 980 | 0.44% | 25480 |
| 27 | al | 944 | 0.43% | 25488 |
| 28 | della | 929 | 0.42% | 26012 |
| 29 | ne | 867 | 0.39% | 25143 |
| 30 | s | 824 | 0.37% | 24720 |

## Prawo Zipfa

Zipf: liczba wystąpień f słowa o randze r to ok. C / r^s, gdzie s jest bliskie 1. Na wykresie log-log punkty powinny leżeć na prostej.

- Dopasowane s: 1.145
- C: 57386
- R^2 dopasowania w skali log-log: 0.975
- Wykres: `zipf.png`

| Ranga | Liczba | Z prawa Zipfa (C / r^s) |
|---|---|---|
| 1 | 9496 | 57386 |
| 2 | 6692 | 25945 |
| 5 | 3937 | 9085 |
| 10 | 2809 | 4107 |
| 50 | 528 | 650 |
| 100 | 297 | 294 |
| 500 | 51 | 47 |
| 1000 | 23 | 21 |
| 5000 | 3 | 3 |
| 10000 | 1 | 2 |

## Słowa na 90% tekstu

- 4351 najczęstszych słów (22.8% słownika) daje 90% wszystkich wystąpień.
- Pełna lista tych słów (ranga, słowo, liczba, pokrycie narastająco): `lista_90.tsv`.
- Dla porównania 50%: 111 słów.
- Dla porównania 75%: 857 słów.
- Dla porównania 95%: 8638 słów.

## Rdzeń języka

Graf: wierzchołek to słowo, krawędź łączy dwa słowa, jeśli choć raz stoją obok siebie w tekście. Rdzeń to 100 słów z największą liczbą różnych sąsiadów (stopień wierzchołka).

- Wierzchołków: 19071, krawędzi: 112422
- Rdzeń pokrywa 48.0% wszystkich wystąpień słów.
- Wspólnych słów z top 100 częstości: 88

| Nr | Słowo | Sąsiadów | Liczba wystąpień |
|---|---|---|---|
| 1 | e | 5758 | 9496 |
| 2 | di | 4111 | 6248 |
| 3 | che | 3385 | 6692 |
| 4 | a | 3042 | 4678 |
| 5 | la | 2309 | 3794 |
| 6 | il | 2299 | 3937 |
| 7 | un | 2189 | 3849 |
| 8 | per | 2132 | 2809 |
| 9 | in | 2078 | 3397 |
| 10 | non | 1749 | 3379 |
| 11 | si | 1575 | 2175 |
| 12 | da | 1427 | 1600 |
| 13 | d | 1424 | 1677 |
| 14 | con | 1401 | 1961 |
| 15 | l | 1394 | 1919 |
| 16 | piu | 1354 | 1671 |
| 17 | le | 1321 | 1664 |
| 18 | ma | 1303 | 1458 |
| 19 | una | 1300 | 1967 |
| 20 | del | 1106 | 1265 |
| 21 | come | 1095 | 1262 |
| 22 | i | 983 | 1139 |
| 23 | era | 950 | 1545 |
| 24 | gli | 939 | 1248 |
| 25 | della | 925 | 929 |
| 26 | al | 920 | 944 |
| 27 | ne | 874 | 867 |
| 28 | se | 812 | 1390 |
| 29 | lo | 764 | 804 |
| 30 | o | 750 | 633 |
| 31 | cosi | 748 | 647 |
| 32 | alla | 724 | 701 |
| 33 | s | 684 | 824 |
| 34 | anche | 662 | 760 |
| 35 | quel | 648 | 980 |
| 36 | de | 646 | 566 |
| 37 | nel | 604 | 513 |
| 38 | quella | 575 | 762 |
| 39 | poi | 553 | 605 |
| 40 | senza | 549 | 442 |
| 41 | aveva | 530 | 717 |
| 42 | renzo | 467 | 585 |
| 43 | dell | 466 | 374 |
| 44 | ora | 456 | 449 |
| 45 | qualche | 450 | 466 |
| 46 | all | 449 | 415 |
| 47 | chi | 445 | 531 |
| 48 | quando | 443 | 461 |
| 49 | perche | 436 | 408 |
| 50 | io | 424 | 583 |
| 51 | ci | 416 | 528 |
| 52 | disse | 404 | 612 |
| 53 | delle | 400 | 328 |
| 54 | due | 396 | 480 |
| 55 | loro | 385 | 449 |
| 56 | cosa | 376 | 579 |
| 57 | questo | 376 | 536 |
| 58 | dal | 364 | 253 |
| 59 | ogni | 364 | 420 |
| 60 | nella | 363 | 307 |
| 61 | mi | 360 | 377 |
| 62 | altro | 357 | 533 |
| 63 | dove | 353 | 315 |
| 64 | tutto | 353 | 516 |
| 65 | suo | 350 | 567 |
| 66 | tanto | 348 | 365 |
| 67 | questa | 338 | 403 |
| 68 | li | 337 | 307 |
| 69 | sua | 336 | 539 |
| 70 | sempre | 334 | 317 |
| 71 | tra | 333 | 362 |
| 72 | vi | 332 | 326 |
| 73 | dalla | 326 | 246 |
| 74 | lucia | 323 | 397 |
| 75 | gia | 322 | 312 |
| 76 | tutti | 321 | 388 |
| 77 | fu | 319 | 297 |
| 78 | qui | 316 | 348 |
| 79 | bene | 312 | 358 |
| 80 | uno | 311 | 421 |
| 81 | col | 310 | 231 |
| 82 | fosse | 309 | 411 |
| 83 | lui | 297 | 556 |
| 84 | subito | 293 | 285 |
| 85 | son | 286 | 290 |
| 86 | gran | 284 | 349 |
| 87 | ha | 276 | 430 |
| 88 | altri | 275 | 338 |
| 89 | ch | 273 | 342 |
| 90 | pero | 273 | 220 |
| 91 | fatto | 265 | 381 |
| 92 | eran | 264 | 244 |
| 93 | far | 264 | 403 |
| 94 | dopo | 259 | 301 |
| 95 | sul | 253 | 197 |
| 96 | ad | 252 | 183 |
| 97 | mai | 251 | 243 |
| 98 | quell | 241 | 256 |
| 99 | ho | 240 | 376 |
| 100 | alle | 238 | 187 |

## Wnioski

- Włoski w tym korpusie spełnia prawo Zipfa w przybliżeniu: s = 1.15 (bliskie 1), punkty na wykresie log-log układają się prawie w prostą. Odchylenia są na początku (kilka najczęstszych słów) i na końcu (dużo słów występujących raz).
- Mało słów robi większość tekstu: 4351 słów daje 90% wystąpień.
- Rdzeń to głównie słowa funkcyjne (rodzajniki, przyimki, spójniki, zaimki). Stoją obok prawie każdego innego słowa, więc mają najwięcej połączeń. Rdzeń prawie pokrywa się z listą najczęstszych słów.
