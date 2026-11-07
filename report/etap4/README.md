# Etap 4: generator struktur syntaktycznych

Zadanie: program, w którym użytkownik buduje poprawne składniowo zdanie SVO (podmiot, orzeczenie, dopełnienie) z list rozwijanych. Słownik: min. 100 rzeczowników, 100 przymiotników i 100 czasowników. Język: włoski.

## Co można wybrać

- **S i O:** fraza rzeczownikowa (rzeczownik, przymiotnik przed nim lub po nim, liczba, określnik) albo zaimek osobowy (osoba, liczba, rodzaj).
- **Określnik:** rodzajnik określony, nieokreślony, zaimek dzierżawczy, wskazujący. W dopełnieniu można go pominąć (`mangio pane`), w podmiocie nie.
- **V:** czasownik przechodni, nieprzechodni lub zwrotny. Dopełnienie jest tylko przy przechodnim.
- **Czas i tryb (14 czasów):**
  - indicativo (oznajmujący): presente, passato prossimo, imperfetto, trapassato prossimo, passato remoto, trapassato remoto, futuro semplice, futuro anteriore,
  - condizionale (przypuszczający): presente, passato,
  - congiuntivo (łączący): presente, passato, imperfetto, trapassato; w zdaniu pojedynczym wyraża życzenie, więc zdanie zaczyna `che` albo `magari` (`Che il ragazzo mangi la mela!`, `Magari piovesse!`),
  - imperativo (rozkazujący) jako forma zdania.
- **Forma:** twierdząca, przecząca, pytająca, rozkazująca.
- **Strona:** czynna albo bierna (tylko czasowniki przechodnie).

## Co pilnuje gramatyka

- Rodzajnik zależy od rodzaju, liczby i początku następnego słowa: `il`, `lo`, `l'`, `la`, `i`, `gli`, `le`, `un`, `uno`, `una`, `un'`.
- Przymiotnik zgadza się z rzeczownikiem. `bello`, `buono` i `quello` skracają się przed nim (`bel`, `buon`, `quell'`).
- Członek rodziny z zaimkiem dzierżawczym w l.poj. nie ma rodzajnika (`mia madre`, ale `la mia bella madre`).
- Orzeczenie zgadza się z podmiotem w osobie i liczbie.
- W passato prossimo `essere` wymusza zgodę imiesłowu z podmiotem (`è arrivata`). Klityki `lo`, `la`, `li`, `le` wymuszają zgodę z dopełnieniem (`l'ho vista`).
- Zaimek w dopełnieniu to klityka: stoi przed czasownikiem (`lo vedo`), a w rozkaźniku dokleja się na końcu (`mangiala`, `fallo`).
- Tryb rozkazujący ma tylko `tu`, `noi` i `voi`. Zakaz dla `tu` to `non` + bezokolicznik (`non mangiare`).

## Strona bierna

- Dopełnienie (O) staje się podmiotem, a podmiot (S) sprawcą z przyimkiem `da`: `Il ragazzo mangia la mela.` -> `La mela è mangiata dal ragazzo.`
- Orzeczenie: `essere` w wybranym czasie + imiesłów zgodny z nowym podmiotem (`è mangiata`), w czasach złożonych `essere` + `stato` + imiesłów (`è stata mangiata`, `sarà stata mangiata`, `fu stata mangiata`).
- `da` łączy się z rodzajnikiem (`dal`, `dallo`, `dall'`, `dalla`, `dai`, `dagli`, `dalle`), po przyimku zaimek ma formę akcentowaną (`da me`, `da te`).
- Zaimek-dopełnienie zmienia formę na podmiotową (`lo` -> `lui`, `le` -> `loro`).
- Sprawcę można pominąć (`La lettera sarà letta?`).
- Tryb rozkazujący w stronie biernej: `Sii amato dallo studente!`, `Non essere amato!`, `Non siate amati!`; podmiotem musi być `ti`, `ci` albo `vi`.
- W czasach prostych zamiast `essere` można użyć `venire` (`la mela viene mangiata`); generator pokazuje to w uwagach.

## Ograniczenia

- Generator sprawdza składnię, nie sens: „Il pane rideva.” jest poprawne składniowo.
- Etap 4 nie korzysta z korpusu, więc warianty apostrofu z etapów 2 i 3 tu nie mają znaczenia. Apostrof pojawia się tylko w zdaniach (`l'uomo`, `un'amica`, `quest'uomo`, `l'ho vista`, `fa'`).
- Generator nie sprawdza, czy rzeczownik bez określnika w dopełnieniu jest policzalny (`Io vedo mela.`), pokazuje tylko uwagę.
- Passato remoto: czasowniki z regularnymi dwiema formami (`vendei`/`vendetti`) mają formę na `-ei`; formy nieregularne (`lessi`, `vidi`, `nacqui`...) są wpisane w `REMOTO_MOCNE`.
- Trapassato remoto (`ebbe mangiato`) w zdaniu pojedynczym jest rzadki, zwykle stoi po `dopo che`; generator go tworzy, bo jest teoretycznie możliwy.
- Szyk jest tylko SVO. Pytanie różni się od zdania oznajmującego znakiem zapytania, tak jak w mówionym włoskim intonacją.
- Rozkaźnik dla `Lei` i `Loro` (forma grzecznościowa) nie jest obsługiwany.
- W słowniku nie ma `essere` ani czasowników modalnych, bo nie pasują do schematu SVO.
