# Etap 1: wątpliwości przy czyszczeniu korpusu

- **Apostrof:** `l'uomo` dzielimy na `l'` + `uomo`. Pytanie: czy `l'` liczyć jako osobne słowo, czy łączyć je z `lo`/`la`? To samo dotyczy `de'` i `po'`.
- **Granice zdań:** korpus jest w jednej linii bez interpunkcji, więc ostatnie słowo zdania „sąsiaduje” z pierwszym słowem następnego. Jeśli zdania będą potrzebne, zapisujemy jedno zdanie w linii.
- **Liczby rzymskie:** `xvii` czy `iv` przechodzą jako słowa. Usuwać?
- **Nie-tekst książki:** w korpusie zostały strona tytułowa (`edizione hoepli`), nagłówki rozdziałów (`capitolo`) i podpisy ilustracji. Wycinać?
- **Małe litery:** nie odróżniamy już nazw własnych (`Renzo`) od zwykłych słów.
- **Łącznik:** wyrazy z `-` rozpadają się na dwa słowa.
- **Obce wstawki:** łacina i dialekt u Manzoniego zostają w korpusie jako „włoskie” słowa.

# Etap 2: pytania do prowadzącego

- **Apostrof:** co robić ze słowami typu `l'`, `dell'`, `po'`? Usunąć sam apostrof (`l'` -> `l`), usunąć całe słowa, czy rozwinąć skrót (`l'` -> `lo`/`la`, wymaga słownika rodzajów)? Mamy dwie pierwsze wersje, wyniki liter prawie się nie różnią. Do decyzji domyślnie `l'` -> `l`.
- **Akcenty:** czy `è`, `à`, `ò` liczyć jako zwykłe `e`, `a`, `o` (tak zrobiliśmy), czy jako osobne symbole?
- **Obce litery:** czy j, k, w, x, y wykluczać (tak zrobiliśmy, 21 liter wg Wikipedii), czy brać pełne 26?
- **Spacja w entropii:** entropię liczymy razem ze spacją (22 symbole), bo Huffman ma kodować spację. Czy podać też entropię samych liter?
- **Jednostki:** w zadaniu jest `ln` (naty), a Huffman daje bity. Podajemy oba wyniki, porównujemy w bitach. Czy tak ma być?

# Etap 3: pytania do prowadzącego

- **Rdzeń:** liczymy go jako 100 słów z największą liczbą różnych sąsiadów (słowa stojące obok siebie w tekście). Czy chodziło o to, czy o inną miarę (np. liczbę wszystkich połączeń z powtórzeniami)?
- **Granice zdań:** korpus nie ma interpunkcji, więc graf łączy też ostatnie słowo zdania z pierwszym słowem następnego.
- **Skróty z apostrofem:** w wersji `apostrof_usuniety` w rdzeniu są `l`, `d`, `s`. To jeden z powodów, żeby zdecydować, co robić z apostrofem.

# Etap 4: pytania do prowadzącego

- **Korpus:** generator ma własny słownik i nie korzysta z korpusu z etapu 1. Czy tak może zostać?
- **Pytania:** zdanie pytające różni się tylko znakiem zapytania (`Il ragazzo mangia la mela?`), bo włoski nie wymaga inwersji. Czy to wystarczy?
- **Forma grzecznościowa:** tryb rozkazujący ma tylko `tu`, `noi`, `voi`. Czy dodać `Lei` i `Loro`?
- **Congiuntivo:** w zdaniu pojedynczym występuje tylko jako życzenie (`Che il ragazzo mangi la mela!`). Dodaliśmy go, bo zadanie mówi o wszystkich czasach. Czy tak może zostać?
- **Strona bierna:** tworzymy ją z `essere`. Czy pokazywać też wariant z `venire` (`la mela viene mangiata`) jako osobną opcję?

# Etap 5: pytania do prowadzącego

- **Wektory rzadkie:** na korpusie z etapu 1 rzeczownik ma średnio 3,8 kolokacji VO, a 407 z 1000 tylko jedną. Sieć grupuje wtedy głównie według najczęstszego czasownika. Czy wolno wziąć większy korpus (mamy wersję na 15 mln słów w `dodatkowe/`)?
- **Wybór rzeczowników:** bierzemy 1000 najczęstszych rzeczowników spośród tych, które choć raz są dopełnieniem jednego ze 100 czasowników, bo inaczej część wektorów byłaby samymi zerami (nie da się ich znormalizować). Czy tak może być?
- **Czasowniki ogólne:** `avere` i `fare` są przechodnie i najczęstsze, więc są w setce, ale ich klastry (185 i 136 rzeczowników) nie mają wspólnego znaczenia. Czy je zostawić?
