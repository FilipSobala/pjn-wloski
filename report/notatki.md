# Decyzje projektowe

Miejsca, w których zadanie nie mówiło dokładnie, co zrobić, i co przyjęliśmy.

## Etap 1: korpus

- **Apostrof:** `l'uomo` dzielimy na `l'` + `uomo`. Skrót `l'` zostaje osobnym słowem (nie rozwijamy go do `lo`/`la`, bo wymagałoby to słownika rodzajów). Jak go liczymy w statystyce, opisuje etap 2.
- **Granice zdań:** korpus to jedna linia bez interpunkcji, więc ostatnie słowo zdania sąsiaduje z pierwszym słowem następnego. Zostawiamy tak, bo zadania etapów 1-3 nie potrzebują podziału na zdania, a takich par jest mało w porównaniu z resztą.
- **Zakres tekstu:** od `CAPITOLO PRIMO` do `FINE`. Wycinamy stronę tytułową, studium M. Scherilla o młodości Manzoniego (ok. 15 tys. słów innego autora), spis rozdziałów, archaizowaną Introduzione (styl XVII w., np. `cadaueri`) i reklamę wydawcy po `FINE`.
- **Śmieci w tekście:** usuwamy nagłówki `CAPITOLO ...` i powtarzany tytuł, podpisy ilustracji (`[Illustrazione: ...]`), przypisy Manzoniego (same łacińskie odnośniki bibliograficzne, ok. 280 słów) i znaczniki `[19]`. Poprawiamy błąd OCR `II padre` -> `Il padre`.
- **Liczby rzymskie:** usuwamy słowa, które są poprawną liczbą rzymską (`xvii`, `iv`, `viii`), ale nie te, które są też włoskimi słowami: `i`, `di`, `mi`, `vi`, `ci`, `li`. Wycięte: `iv` 7, `viii` 4, `ii` 3, `xiii` 2, `v` 2, `m` 1, `l` 1 (20 słów, listę drukuje `src/etap1_korpus.py`). Słowa jak `dimmi`, `vivi`, `ivi` nie są poprawnymi liczbami, więc zostają.
- **Wynik:** 222 038 słów (przed tym czyszczeniem było 239 215).
- **Małe litery:** zamieniamy wszystko na małe litery, więc nazwy własne (`Renzo`) liczą się jak zwykłe słowa.
- **Łącznik:** wyrazy z `-` liczymy jako dwa słowa.
- **Obce wstawki:** łacina i dialekt u Manzoniego zostają, bo są częścią tekstu.

## Etap 2: litery, entropia, Huffman

- **Apostrof:** wersja główna to `apostrof_usuniety` (`l'` -> `l`): apostrof nie jest literą, a słowo zostaje w tekście. Wersja `bez_slow_z_apostrofem` zostaje jako porównanie. Wyniki obu różnią się dopiero w trzecim miejscu po przecinku.
- **Akcenty:** `è`, `à`, `ò` liczymy jako `e`, `a`, `o`, bo w alfabecie włoskim to te same litery z akcentem.
- **Alfabet:** 21 liter włoskich, bez j, k, w, x, y (litery obce). Słowa z nimi usuwamy (36 słów, ok. 0,02%).
- **Spacja:** entropię liczymy razem ze spacją (22 symbole), bo kod Huffmana też koduje spację.
- **Jednostki:** entropię podajemy w natach (`ln`, jak w zadaniu) i w bitach. Z kodem Huffmana porównujemy w bitach, bo jest binarny.

## Etap 3: słowa, Zipf, rdzeń

- **Rdzeń:** 100 słów z największą liczbą różnych sąsiadów (słowa stojące obok siebie w tekście), czyli stopień wierzchołka w grafie bez powtórzeń.
- **Wersja główna:** `apostrof_usuniety`, tak samo jak w etapie 2. W rdzeniu są wtedy skróty `l`, `d`, `s` (z `l'`, `d'`, `s'`). To prawdziwe, bardzo częste słowa funkcyjne, więc zostają.

## Etap 4: generator SVO

- **Słownik:** generator ma własny słownik (108 rzeczowników, 106 przymiotników, 114 czasowników z tłumaczeniem i formami nieregularnymi) zamiast korpusu z etapu 1. Do składni potrzebne są rodzaj, liczba i odmiana, których korpus nie daje.
- **Pytanie:** zdanie pytające różni się znakiem zapytania (`Il ragazzo mangia la mela?`), bo włoski nie wymaga inwersji, a w mowie pytanie oznacza intonacja.
- **Tryb rozkazujący:** `tu`, `noi`, `voi` oraz forma grzecznościowa `Lei` i `Loro` (w tabeli osób to osoba 3). Dla `Lei`/`Loro` bierzemy congiuntivo presente (`Mangi!`, `Mangino!`), a klityka stoi przed czasownikiem (`La mangi!`, `Si sieda!`), a nie na końcu jak przy `tu` (`Mangiala!`).
- **Congiuntivo:** jest, bo zadanie mówi o wszystkich czasach. W zdaniu pojedynczym wyraża życzenie, więc zdanie zaczyna `che` albo `magari`.
- **Strona bierna:** dwie opcje, z `essere` i z `venire` (`la mela viene mangiata`). `venire` tylko w czasach prostych; w złożonych i w rozkaźniku generator zgłasza błąd z wyjaśnieniem, że trzeba użyć `essere`.

## Etap 5: sieć Kohonena

- **Korpus:** korpus z etapu 1, zgodnie z wytycznymi. Wektory są wtedy rzadkie (średnio 3,7 kolokacji na rzeczownik), więc sieć grupuje głównie według najczęstszego czasownika. Wersja na większym korpusie (15 mln słów) jest dodatkiem w `dodatkowe/som_duzy_korpus/`.
- **Wybór rzeczowników:** 1000 najczęstszych rzeczowników spośród tych, które choć raz są dopełnieniem jednego ze 100 czasowników. Rzeczownik bez żadnej kolokacji miałby wektor z samych zer, którego nie da się znormalizować.
- **Czasowniki ogólne:** `avere` i `fare` zostają, bo są przechodnie i najczęstsze. Ich klastry (183 i 129 rzeczowników) nie mają wspólnego znaczenia, co opisujemy w analizie.
