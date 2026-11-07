# Dodatkowo: analiza klastrów sieci SOM (duży korpus)

Zadanie: klasyfikator semantyczny rzeczowników oparty na sieci Kohonena. 1000 rzeczowników, każdy opisany wektorem 100 liczb: ile razy wystąpił jako dopełnienie bliższe każdego ze 100 czasowników przechodnich (frazy VO). Sieć ma 50 neuronów. Sprawdzamy, czy klastry tworzą pola semantyczne, ile ich jest i czy są neurony, które się niczego nie nauczyły.

## Dane

- Korpus: 244 książki prozy włoskiej z Project Gutenberg (głównie XIX i początek XX wieku), 15 mln słów, 17,7 mln tokenów (`dodatkowe/som_duzy_korpus/data/zrodla.tsv`).
- Parser zależnościowy spaCy `it_core_news_md`: 462 350 par VO, 210 813 różnych par.
- 100 czasowników przechodnich z największą liczbą dopełnień (`dodatkowe/som_duzy_korpus/data/czasowniki.tsv`). Pominęliśmy czasowniki posiłkowe i modalne (`essere`, `avere`, `stare`, `potere`, `dovere`, `volere`) oraz „lekkie” `fare`, bo ich dopełnienie mało mówi o znaczeniu rzeczownika (`avere paura`, `fare visita`). Pominęliśmy też czasowniki nieprzechodnie, które parser czasem błędnie łączy z dopełnieniem (`parere`, `andare`, `cadere`...).
- 1000 rzeczowników najczęściej będących dopełnieniem tych czasowników (`dodatkowe/som_duzy_korpus/data/rzeczowniki.tsv`). Najrzadszy (`odio`) ma 31 par VO.
- Macierz 1000 x 100: `dodatkowe/som_duzy_korpus/data/macierz_vo.tsv` (121 705 par).

## Sieć

- 50 neuronów na siatce 5 x 10, sąsiedztwo gaussowskie, uczenie online przez 200 epok, współczynnik uczenia od 0,5 do 0,01, promień sąsiedztwa od 4 do 0,5 (`dodatkowe/som_duzy_korpus/src/etap5_kohonen.py`, własna implementacja w numpy).
- Wektor wejściowy: `log(1 + liczba)`, znormalizowany do długości 1. Bez normalizacji częste rzeczowniki (`mano`, `occhio`) miałyby wielokrotnie dłuższe wektory od rzadkich i sieć grupowałaby je według częstości, a nie według czasowników, z którymi występują.
- Błąd kwantyzacji spadł z 1,254 (losowe wagi) do 0,672. Błąd topograficzny: 10,1% (dla 9 na 10 rzeczowników dwa najbliższe neurony sąsiadują na siatce).

Pełna lista klastrów: `klastry.md`, mapa: `mapa.png`, granice klastrów: `umatrix.png`, przypisanie każdego rzeczownika: `przypisania.tsv`.

## Ocena klastrów

Każdy neuron oceniliśmy ręcznie: **J** (jednorodny, prawie wszystkie rzeczowniki z jednego pola), **C** (częściowo jednorodny, wyraźny rdzeń i kilka słów spoza pola), **F** (frazeologiczny, rzeczowniki łączy stały związek z czasownikiem, a nie znaczenie), **N** (niejednorodny).

| Neuron | Pole semantyczne | Przykłady | Ocena |
|---|---|---|---|
| #0 | miejsca, pomieszczenia, krajobraz | città, stanza, villaggio, giardino, valle, porto | J |
| #1 | miejsca i drogi, przeciwnicy, chwile | casa, strada, castello / nemico, vittima / ora, minuto | N |
| #2 | ludzie: rodzina i bliscy | padre, madre, fratello, marito, figlio, zio | J |
| #3 | ludzie: tytuły i zawody | conte, duca, dottore, regina, prete, avvocato, medico | J |
| #4 | wypowiedzi | preghiera, motto, bugia, canzone, sillaba | J |
| #5 | czynności trwające w czasie | discorso, viaggio, racconto, studio, colloquio | J |
| #6 | zdarzenia i czyny | atto, scena, vittoria, guerra, ritorno, vendetta | J |
| #7 | obowiązki i nieszczęścia | pericolo, dovere, sventura, disgrazia, obbligo | C |
| #8 | stany i odczucia (abstrakcyjne) | dolore, miseria, stupore, meraviglia, difficoltà | C |
| #9 | uczucia i emocje | tenerezza, gioia, orrore, paura, vergogna, pietà | J |
| #10 | obiekty widziane z daleka: niebo, góry, budowle | sole, luna, stella, cielo, mare, montagna, muro | J |
| #11 | obiekty oglądane: obrazy, rośliny, statki | albero, ritratto, quadro, statua, barca | C |
| #12 | ludzie bliscy i kochani | bambino, figlia, fidanzato, sposo, amante | J |
| #13 | prawie pusty | mattina | – |
| #14 | utwory i teksty literackie | romanzo, articolo, pagina, poesia, capitolo | J |
| #15 | słowa i utwory | parola, frase, storia, dramma, promessa, domanda | C |
| #16 | sprawy, plany, języki | cosa, fatto, caso, progetto / inglese, latino | C |
| #17 | pojęcia moralne | amore, male, verità, bene, colpa, errore | J |
| #18 | uczucia wobec ludzi, godność | affetto, amicizia, rispetto, dignità | C |
| #19 | doznania fizyczne i emocje odczuwane | brivido, freddo, tremito, rimorso, febbre | J |
| #20 | granice i odcinki czasu | confine, limite, soglia, notte, inverno, mese | C |
| #21 | światło i zjawiska | ombra, riflesso, raggio, fumo, fiamma, lampo | C |
| #22 | rzeczy materialne, rośliny, ciało | fiore, acqua, corpo, cadavere, ramo, foglia | C |
| #23 | dary i wiadomości | regalo, dono, messaggio, telegramma, invito, saluto | J |
| #24 | pismo i dokumenty | lettera, biglietto, libro, giornale, documento | J |
| #25 | słowa bardzo ogólne | parte, vita, nome, tempo, mondo | N |
| #26 | pojęcia rozumowe | ragione, idea, causa, motivo, legge, opinione | J |
| #27 | zalety i cechy | virtù, forza, bellezza, carattere, intelligenza | J |
| #28 | to, co się traci (stany ducha) | speranza, coraggio, fiducia, calma, pazienza | J |
| #29 | dźwięki i zapachy | grido, suono, sospiro, voce, odore, profumo | J |
| #30 | części ciała (twarz, głowa) | fronte, piede, faccia, volto, collo, guancia | C |
| #31 | części ciała i materiały | naso, gamba, capello, osso / pietra, ferro | C |
| #32 | ubrania i ozdoby | abito, anello, vestito, guanto, scarpa, camicia | J |
| #33 | pieniądze, jedzenie, naczynia | denaro, moneta, bottiglia, bicchiere, caffè, cibo | J |
| #34 | `prendere` + rzeczownik | prendere cura, interesse, servizio, dimora | F |
| #35 | wygląd i sposób bycia | forma, colore, espressione, aria, fisonomia | J |
| #36 | podstawa, środek, materia | modo, mezzo, argomento, materia, base | C |
| #37 | rzeczy abstrakcyjne dawane | pace, segno, prova, fortuna, gloria, morte | N |
| #38 | wartości i pieniądze dawane | fede, somma, soldo, libertà, onore | N |
| #39 | `dare` + rzeczownik | dare importanza, rilievo, sapore | F |
| #40 | to, co się otwiera i zamyka | bocca, occhio, porta, finestra, uscio, palpebra | J |
| #41 | ręce i rzeczy w ręku | mano, dito, braccio, testa, bastone, bandiera | J |
| #42 | broń i rzeczy noszone | fucile, spada, coltello, pistola, cappello, chiave | J |
| #43 | drobne przedmioty, rzeczy zapalane | borsa, scatola, candela, sigaretta, lampada, pipa | J |
| #44 | `prendere` + rzeczownik | prendere il largo, possesso, decisione, sonno, fuga | F |
| #45 | postawa i sposób | atteggiamento, aspetto, tono, posizione | C |
| #46 | schronienie i rozwiązanie | rifugio, asilo, ricovero, rimedio, soluzione | J |
| #47 | pomoc, o którą się prosi | aiuto, conforto, soccorso, pane, pranzo, elemosina | J |
| #48 | zgody i polecenia | permesso, consenso, ordine, consiglio, licenza | J |
| #49 | `dare` + rzeczownik | dare un'occhiata, retta, ascolto, un calcio, appuntamento | F |

Podsumowanie: 28 neuronów jednorodnych, 13 częściowo jednorodnych, 4 frazeologiczne, 4 niejednorodne, 1 prawie pusty.

## Ile pól semantycznych powstało

Kilka neuronów obok siebie pokrywa to samo szersze pole, a sieć dzieli je na węższe podpola. Po połączeniu sąsiednich neuronów o tym samym znaczeniu wychodzi ok. 20 pól:

1. ludzie (#2 rodzina, #3 tytuły i zawody, #12 bliscy),
2. miejsca i krajobraz (#0, #10),
3. ciało (#30, #31, #41, częściowo #40),
4. uczucia i doznania (#9, #19, #8, #18),
5. teksty i wypowiedzi (#4, #14, #15, #24),
6. zdarzenia i czynności (#5, #6),
7. pojęcia abstrakcyjne: moralne, rozumowe, zalety, stany ducha (#17, #26, #27, #28),
8. dźwięki i zapachy (#29),
9. ubrania i ozdoby (#32),
10. broń i narzędzia (#42),
11. drobne przedmioty codzienne (#43),
12. pieniądze i jedzenie (#33),
13. dary i wiadomości (#23),
14. rzeczy otwierane i zamykane (#40),
15. schronienie i rozwiązanie (#46),
16. pomoc i prośby (#47),
17. zgody i polecenia (#48),
18. wygląd i postawa (#35, #45),
19. światło i zjawiska (#21),
20. granice i odcinki czasu (#20).

Pola podobne leżą obok siebie na mapie: ludzie w lewym górnym rogu (#2, #3, #12), emocje w prawym górnym (#8, #9, #18, #19), ciało i przedmioty trzymane w ręku w lewym dolnym (#30, #31, #40, #41, #42), a to, co się daje i dostaje, w prawym dolnym (#47, #48, #49). To pokazuje, że sieć zachowuje topologię: blisko na siatce = podobne znaczenie.

## Czy są neurony, które się niczego nie nauczyły

- Żaden neuron nie jest pusty: każdy jest zwycięzcą dla co najmniej jednego rzeczownika. Tak samo przy pięciu innych ziarnach losowania (tabela w `klastry.md`).
- Neuron #13 ma tylko jeden rzeczownik (`mattina`). Leży na granicy między ludźmi (#3, #12) a tekstami (#14). To neuron pośredni, który prawie nic nie reprezentuje, czyli praktycznie nie nauczył się własnej kategorii.
- Neuron #34 (6 rzeczowników) i #4 (9) są małe, ale ich zawartość jest spójna.
- Brak martwych neuronów wynika z sąsiedztwa: na początku promień obejmuje całą siatkę, więc każdy neuron jest przesuwany w stronę danych.

## Co sieć grupuje inaczej niż człowiek

- **Frazeologia zamiast znaczenia:** #34, #39, #44 i #49 łączą rzeczowniki tylko dlatego, że tworzą stałe związki z jednym czasownikiem (`prendere il largo`, `prendere possesso`, `dare retta`, `dare un'occhiata`). Wektor VO widzi kolokację, nie znaczenie.
- **Funkcja zamiast kategorii:** #40 łączy oczy i usta z drzwiami i oknami, bo wszystkie się `aprire` i `chiudere`. #43 łączy świecę, papierosa i fajkę przez `accendere`. To pole „co się z tym robi”, a nie „czym to jest”.
- **Słowa ogólne:** `parte`, `vita`, `nome`, `tempo` (#25) występują z prawie każdym czasownikiem, więc trafiają do środka mapy i tworzą niejednorodny klaster.
- **Błędy parsera i lematyzacji:** pojedyncze słowa jak `tesore`, `brividio`, `rema`, `sig` (skrót), `largo` (z `prendere il largo`) to błędy lematyzacji lub fragmenty frazeologizmów. Jest ich mało i nie psują głównych klastrów.
- **Język korpusu:** proza z XIX wieku ma formy dawne (`giuoco`, `figliuolo`, `imagine`, `danaro`), które sieć umieszcza tam, gdzie ich współczesne odpowiedniki (`danaro` obok `denaro` w #33).

## Wnioski

- Sieć Kohonena spontanicznie wytworzyła klastry rzeczowników z jednego pola semantycznego: 28 z 50 neuronów jest jednorodnych, a 13 kolejnych ma wyraźny rdzeń.
- Powstało ok. 20 pól semantycznych, a podobne pola leżą obok siebie na mapie.
- Żaden neuron nie jest pusty; jeden (#13) jest prawie pusty i działa jako neuron pośredni między klastrami.
- Wektory VO dobrze rozróżniają rzeczy konkretne (ludzie, ciało, ubrania, broń, miejsca), gorzej abstrakcyjne, bo te łączą się z tymi samymi ogólnymi czasownikami (`dare`, `sentire`, `perdere`).

## Uruchomienie

```
pip install -r requirements.txt
python dodatkowe/som_duzy_korpus/src/etap5_korpus.py    # pobiera książki (ok. 15 mln słów) do dodatkowe/som_duzy_korpus/data/raw
python dodatkowe/som_duzy_korpus/src/etap5_vo.py        # parser, pary VO, macierz 1000 x 100 (kilka minut)
python dodatkowe/som_duzy_korpus/src/etap5_kohonen.py   # sieć Kohonena i wyniki w dodatkowe/som_duzy_korpus/report
```
