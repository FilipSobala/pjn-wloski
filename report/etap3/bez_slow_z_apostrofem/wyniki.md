# Etap 3: wyniki (bez_slow_z_apostrofem)

- Słów w tekście: 212151
- Różnych słów: 18989
- Słowa występujące raz: 9749

## Najczęstsze słowa

| Ranga | Słowo | Liczba | Procent | Ranga * liczba |
|---|---|---|---|---|
| 1 | e | 9494 | 4.48% | 9494 |
| 2 | che | 6692 | 3.15% | 13384 |
| 3 | di | 6248 | 2.95% | 18744 |
| 4 | a | 4592 | 2.16% | 18368 |
| 5 | il | 3937 | 1.86% | 19685 |
| 6 | la | 3794 | 1.79% | 22764 |
| 7 | un | 3463 | 1.63% | 24241 |
| 8 | in | 3397 | 1.60% | 27176 |
| 9 | non | 3379 | 1.59% | 30411 |
| 10 | per | 2809 | 1.32% | 28090 |
| 11 | si | 2175 | 1.03% | 23925 |
| 12 | una | 1967 | 0.93% | 23604 |
| 13 | con | 1961 | 0.92% | 25493 |
| 14 | piu | 1671 | 0.79% | 23394 |
| 15 | le | 1664 | 0.78% | 24960 |
| 16 | era | 1545 | 0.73% | 24720 |
| 17 | da | 1540 | 0.73% | 26180 |
| 18 | ma | 1458 | 0.69% | 26244 |
| 19 | se | 1390 | 0.66% | 26410 |
| 20 | del | 1265 | 0.60% | 25300 |
| 21 | come | 1262 | 0.59% | 26502 |
| 22 | gli | 1248 | 0.59% | 27456 |
| 23 | i | 1139 | 0.54% | 26197 |
| 24 | quel | 980 | 0.46% | 23520 |
| 25 | al | 944 | 0.44% | 23600 |
| 26 | della | 929 | 0.44% | 24154 |
| 27 | lo | 804 | 0.38% | 21708 |
| 28 | ne | 764 | 0.36% | 21392 |
| 29 | quella | 762 | 0.36% | 22098 |
| 30 | anche | 760 | 0.36% | 22800 |

## Prawo Zipfa

Zipf: liczba wystąpień f słowa o randze r to ok. C / r^s, gdzie s jest bliskie 1. Na wykresie log-log punkty powinny leżeć na prostej.

- Dopasowane s: 1.134
- C: 51193
- R^2 dopasowania w skali log-log: 0.974
- Wykres: `zipf.png`

| Ranga | Liczba | Z prawa Zipfa (C / r^s) |
|---|---|---|
| 1 | 9494 | 51193 |
| 2 | 6692 | 23331 |
| 5 | 3937 | 8256 |
| 10 | 2809 | 3763 |
| 50 | 466 | 607 |
| 100 | 273 | 277 |
| 500 | 49 | 45 |
| 1000 | 22 | 20 |
| 5000 | 3 | 3 |
| 10000 | 1 | 1 |

## Słowa na 90% tekstu

- 4536 najczęstszych słów (23.9% słownika) daje 90% wszystkich wystąpień.
- Pełna lista tych słów (ranga, słowo, liczba, pokrycie narastająco): `lista_90.tsv`.
- Dla porównania 50%: 113 słów.
- Dla porównania 75%: 915 słów.
- Dla porównania 95%: 8811 słów.

## Rdzeń języka

Graf: wierzchołek to słowo, krawędź łączy dwa słowa, jeśli choć raz stoją obok siebie w tekście. Rdzeń to 100 słów z największą liczbą różnych sąsiadów (stopień wierzchołka).

- Wierzchołków: 18989, krawędzi: 110282
- Rdzeń pokrywa 47.9% wszystkich wystąpień słów.
- Wspólnych słów z top 100 częstości: 86

| Nr | Słowo | Sąsiadów | Liczba wystąpień |
|---|---|---|---|
| 1 | e | 5909 | 9494 |
| 2 | di | 4135 | 6248 |
| 3 | che | 3469 | 6692 |
| 4 | a | 3012 | 4592 |
| 5 | la | 2303 | 3794 |
| 6 | il | 2295 | 3937 |
| 7 | un | 2167 | 3463 |
| 8 | per | 2155 | 2809 |
| 9 | in | 2102 | 3397 |
| 10 | non | 1781 | 3379 |
| 11 | si | 1574 | 2175 |
| 12 | con | 1452 | 1961 |
| 13 | una | 1411 | 1967 |
| 14 | da | 1375 | 1540 |
| 15 | piu | 1366 | 1671 |
| 16 | le | 1322 | 1664 |
| 17 | ma | 1306 | 1458 |
| 18 | era | 1135 | 1545 |
| 19 | come | 1111 | 1262 |
| 20 | del | 1103 | 1265 |
| 21 | i | 982 | 1139 |
| 22 | gli | 944 | 1248 |
| 23 | della | 925 | 929 |
| 24 | al | 919 | 944 |
| 25 | se | 836 | 1390 |
| 26 | lo | 764 | 804 |
| 27 | ne | 760 | 764 |
| 28 | cosi | 753 | 647 |
| 29 | o | 752 | 633 |
| 30 | alla | 724 | 701 |
| 31 | anche | 689 | 760 |
| 32 | quel | 642 | 980 |
| 33 | nel | 604 | 513 |
| 34 | quella | 582 | 762 |
| 35 | poi | 559 | 605 |
| 36 | aveva | 549 | 717 |
| 37 | senza | 546 | 442 |
| 38 | io | 491 | 583 |
| 39 | renzo | 477 | 585 |
| 40 | ora | 474 | 449 |
| 41 | quando | 450 | 461 |
| 42 | qualche | 449 | 466 |
| 43 | chi | 443 | 531 |
| 44 | perche | 435 | 408 |
| 45 | altro | 433 | 533 |
| 46 | ci | 421 | 528 |
| 47 | due | 413 | 480 |
| 48 | loro | 411 | 449 |
| 49 | disse | 405 | 612 |
| 50 | delle | 400 | 328 |
| 51 | ogni | 397 | 420 |
| 52 | uno | 375 | 421 |
| 53 | cosa | 374 | 579 |
| 54 | questo | 373 | 536 |
| 55 | dal | 364 | 253 |
| 56 | nella | 363 | 307 |
| 57 | tutto | 363 | 516 |
| 58 | mi | 360 | 377 |
| 59 | dove | 358 | 315 |
| 60 | tanto | 349 | 365 |
| 61 | suo | 348 | 567 |
| 62 | tutti | 340 | 388 |
| 63 | vi | 340 | 326 |
| 64 | sempre | 339 | 317 |
| 65 | questa | 337 | 403 |
| 66 | li | 336 | 307 |
| 67 | sua | 333 | 539 |
| 68 | tra | 331 | 350 |
| 69 | dalla | 326 | 246 |
| 70 | lucia | 326 | 397 |
| 71 | fu | 325 | 297 |
| 72 | gia | 321 | 312 |
| 73 | ha | 318 | 430 |
| 74 | qui | 316 | 348 |
| 75 | eran | 314 | 244 |
| 76 | bene | 312 | 358 |
| 77 | fosse | 312 | 411 |
| 78 | col | 310 | 231 |
| 79 | lui | 302 | 556 |
| 80 | altra | 301 | 294 |
| 81 | subito | 294 | 285 |
| 82 | altri | 285 | 338 |
| 83 | gran | 285 | 349 |
| 84 | son | 284 | 290 |
| 85 | esser | 276 | 225 |
| 86 | pero | 275 | 220 |
| 87 | ho | 273 | 376 |
| 88 | far | 271 | 403 |
| 89 | fatto | 265 | 381 |
| 90 | dopo | 263 | 301 |
| 91 | sul | 253 | 197 |
| 92 | ad | 252 | 183 |
| 93 | suoi | 252 | 245 |
| 94 | mai | 250 | 243 |
| 95 | prima | 239 | 281 |
| 96 | alle | 238 | 187 |
| 97 | allora | 236 | 211 |
| 98 | quelle | 235 | 267 |
| 99 | voi | 235 | 358 |
| 100 | ancora | 234 | 187 |

## Wnioski

- Włoski w tym korpusie spełnia prawo Zipfa w przybliżeniu: s = 1.13 (bliskie 1), punkty na wykresie log-log układają się prawie w prostą. Odchylenia są na początku (kilka najczęstszych słów) i na końcu (dużo słów występujących raz).
- Mało słów robi większość tekstu: 4536 słów daje 90% wystąpień.
- Rdzeń to głównie słowa funkcyjne (rodzajniki, przyimki, spójniki, zaimki). Stoją obok prawie każdego innego słowa, więc mają najwięcej połączeń. Rdzeń prawie pokrywa się z listą najczęstszych słów.
