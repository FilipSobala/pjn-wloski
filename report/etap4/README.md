# Etap 4: generator struktur syntaktycznych

Zadanie: program, w którym użytkownik buduje poprawne składniowo zdanie SVO (podmiot, orzeczenie, dopełnienie) z list rozwijanych. Słownik: min. 100 rzeczowników, 100 przymiotników i 100 czasowników. Język: włoski.

## Co można wybrać

- **S i O:** fraza rzeczownikowa (rzeczownik, przymiotnik przed nim lub po nim, liczba, określnik) albo zaimek osobowy (osoba, liczba, rodzaj).
- **Określnik:** rodzajnik określony, nieokreślony, zaimek dzierżawczy, wskazujący. W dopełnieniu można go pominąć (`mangio pane`), w podmiocie nie.
- **V:** czasownik przechodni, nieprzechodni lub zwrotny. Dopełnienie jest tylko przy przechodnim.
- **Czas:** presente, passato prossimo, imperfetto, futuro semplice, condizionale.
- **Forma:** twierdząca, przecząca, pytająca, rozkazująca.

## Co pilnuje gramatyka

- Rodzajnik zależy od rodzaju, liczby i początku następnego słowa: `il`, `lo`, `l'`, `la`, `i`, `gli`, `le`, `un`, `uno`, `una`, `un'`.
- Przymiotnik zgadza się z rzeczownikiem. `bello`, `buono` i `quello` skracają się przed nim (`bel`, `buon`, `quell'`).
- Członek rodziny z zaimkiem dzierżawczym w l.poj. nie ma rodzajnika (`mia madre`, ale `la mia bella madre`).
- Orzeczenie zgadza się z podmiotem w osobie i liczbie.
- W passato prossimo `essere` wymusza zgodę imiesłowu z podmiotem (`è arrivata`). Klityki `lo`, `la`, `li`, `le` wymuszają zgodę z dopełnieniem (`l'ho vista`).
- Zaimek w dopełnieniu to klityka: stoi przed czasownikiem (`lo vedo`), a w rozkaźniku dokleja się na końcu (`mangiala`, `fallo`).
- Tryb rozkazujący ma tylko `tu`, `noi` i `voi`. Zakaz dla `tu` to `non` + bezokolicznik (`non mangiare`).

## Ograniczenia

- Generator sprawdza składnię, nie sens: „Il pane rideva.” jest poprawne składniowo.
- Etap 4 nie korzysta z korpusu, więc warianty apostrofu z etapów 2 i 3 tu nie mają znaczenia. Apostrof pojawia się tylko w zdaniach (`l'uomo`, `un'amica`, `quest'uomo`, `l'ho vista`, `fa'`).
- Generator nie sprawdza, czy rzeczownik bez określnika w dopełnieniu jest policzalny (`Io vedo mela.`), pokazuje tylko uwagę.
- Szyk jest tylko SVO. Pytanie różni się od zdania oznajmującego znakiem zapytania, tak jak w mówionym włoskim intonacją.
- Rozkaźnik dla `Lei` i `Loro` (forma grzecznościowa) nie jest obsługiwany.
- W słowniku nie ma `essere` ani czasowników modalnych, bo nie pasują do schematu SVO.
