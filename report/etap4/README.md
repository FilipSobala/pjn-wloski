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
  - imperativo (rozkazujący) jako forma zdania, dla `tu`, `noi`, `voi` i formy grzecznościowej `Lei`, `Loro`.
- **Forma:** twierdząca, przecząca, pytająca, rozkazująca.
- **Strona:** czynna, bierna z `essere` albo bierna z `venire` (tylko czasowniki przechodnie).

## Co pilnuje gramatyka

- Rodzajnik zależy od rodzaju, liczby i początku następnego słowa: `il`, `lo`, `l'`, `la`, `i`, `gli`, `le`, `un`, `uno`, `una`, `un'`.
- Przymiotnik zgadza się z rzeczownikiem. `bello`, `buono` i `quello` skracają się przed nim (`bel`, `buon`, `quell'`).
- Członek rodziny z zaimkiem dzierżawczym w l.poj. nie ma rodzajnika (`mia madre`, ale `la mia bella madre`).
- Orzeczenie zgadza się z podmiotem w osobie i liczbie.
- W passato prossimo `essere` wymusza zgodę imiesłowu z podmiotem (`è arrivata`). Klityki `lo`, `la`, `li`, `le` wymuszają zgodę z dopełnieniem (`l'ho vista`).
- Zaimek w dopełnieniu to klityka: stoi przed czasownikiem (`lo vedo`), a w rozkaźniku dokleja się na końcu (`mangiala`, `fallo`).
- Tryb rozkazujący ma `tu`, `noi`, `voi` oraz formę grzecznościową `Lei` i `Loro` (opis niżej). Zakaz dla `tu` to `non` + bezokolicznik (`non mangiare`).

## Rozkaźnik grzecznościowy (Lei, Loro)

- W trybie rozkazującym osoba 3 to forma grzecznościowa: `Lei` (l.poj.) i `Loro` (l.mn.). Podmiot jest ukryty, tak jak przy `tu`, `noi`, `voi`.
- Forma czasownika to congiuntivo presente: 3 os. l.poj. dla `Lei`, 3 os. l.mn. dla `Loro` (`Mangi la mela!`, `Mangino la mela!`, `Vada!`, `Faccia!`, `Abbia pazienza!`).
- Klityka nie dokleja się do czasownika jak przy `tu` (`Mangiala!`), tylko stoi przed nim: `La mangi!`, `Lo faccia!`, `Mi dica!`, a przy czasownikach zwrotnych `Si sieda!`, `Si alzino!`.
- Zakaz: zwykłe `non` przed klityką i czasownikiem (`Non la mangi!`, `Non si siedano!`), bez bezokolicznika.
- Strona bierna: `essere` w congiuntivo + imiesłów zgodny z adresatem (`Sia amato dal professore!`, `Siano amate!`).
- `Loro` w rozkaźniku jest dziś bardzo formalne (w mowie zwykle `voi`); generator pisze o tym w uwagach.

## Strona bierna

- Dopełnienie (O) staje się podmiotem, a podmiot (S) sprawcą z przyimkiem `da`: `Il ragazzo mangia la mela.` -> `La mela è mangiata dal ragazzo.`
- Orzeczenie: `essere` w wybranym czasie + imiesłów zgodny z nowym podmiotem (`è mangiata`), w czasach złożonych `essere` + `stato` + imiesłów (`è stata mangiata`, `sarà stata mangiata`, `fu stata mangiata`).
- `da` łączy się z rodzajnikiem (`dal`, `dallo`, `dall'`, `dalla`, `dai`, `dagli`, `dalle`), po przyimku zaimek ma formę akcentowaną (`da me`, `da te`).
- Zaimek-dopełnienie zmienia formę na podmiotową (`lo` -> `lui`, `le` -> `loro`).
- Sprawcę można pominąć (`La lettera sarà letta?`).
- Tryb rozkazujący w stronie biernej: `Sii amato dallo studente!`, `Non essere amato!`, `Non siate amati!`, `Sia amato dal professore!`; podmiotem musi być `ti`, `ci`, `vi` albo `lo`/`la` (`Lei`), `li`/`le` (`Loro`).

## Strona bierna z venire

- Włoski ma dwie strony bierne: z `essere` i z `venire`. W polu „Strona” jest osobna opcja „bierna (venire)”.
- `venire` w wybranym czasie + imiesłów zgodny z nowym podmiotem, tak samo jak przy `essere`: `La mela viene mangiata dal ragazzo.`, `I libri vengono visti dallo zio.`
- Działa tylko w czasach prostych: `viene` (presente), `veniva` (imperfetto), `venne` (passato remoto), `verrà` (futuro), `verrebbe` (condizionale), `venga` (congiuntivo presente), `venisse` (congiuntivo imperfetto).
- W czasach złożonych i w trybie rozkazującym generator zgłasza błąd z wyjaśnieniem, bo wtedy używa się `essere` (`La mela è stata mangiata`, nie `*è venuta mangiata`).
- `venire` podkreśla czynność (`La porta viene chiusa alle otto` = ktoś ją zamyka), a `essere` może oznaczać też stan (`La porta è chiusa` = jest zamknięta).

## Ograniczenia

- Generator sprawdza składnię, nie sens: „Il pane rideva.” jest poprawne składniowo.
- Etap 4 nie korzysta z korpusu, więc warianty apostrofu z etapów 2 i 3 tu nie mają znaczenia. Apostrof pojawia się tylko w zdaniach (`l'uomo`, `un'amica`, `quest'uomo`, `l'ho vista`, `fa'`).
- Generator nie sprawdza, czy rzeczownik bez określnika w dopełnieniu jest policzalny (`Io vedo mela.`), pokazuje tylko uwagę.
- Passato remoto: czasowniki z regularnymi dwiema formami (`vendei`/`vendetti`) mają formę na `-ei`; formy nieregularne (`lessi`, `vidi`, `nacqui`...) są wpisane w `REMOTO_MOCNE`.
- Trapassato remoto (`ebbe mangiato`) w zdaniu pojedynczym jest rzadki, zwykle stoi po `dopo che`; generator go tworzy, bo jest teoretycznie możliwy.
- Szyk jest tylko SVO. Pytanie różni się od zdania oznajmującego znakiem zapytania, tak jak w mówionym włoskim intonacją.
- W słowniku nie ma `essere` ani czasowników modalnych, bo nie pasują do schematu SVO.
