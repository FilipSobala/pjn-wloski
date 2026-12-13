"""Etap 4: gramatyka włoska generatora zdań SVO.

generuj(wybor) dostaje wybór użytkownika (podmiot, orzeczenie, dopełnienie)
i zwraca zdanie, jego części (S, V, O), drzewo składniowe i użyte reguły.
"""
from etap4_slownik import CZASOWNIKI, PRZYMIOTNIKI, RODZINA, RZECZOWNIKI

SAMOGLOSKI = "aeiouàèéìòù"
SPOLGLOSKI_LO = ("gn", "pn", "ps", "z")

RZECZ = {r[0]: r for r in RZECZOWNIKI}
PRZYM = {p[0]: p for p in PRZYMIOTNIKI}
CZAS = {c[0]: c for c in CZASOWNIKI}

ZAIMKI = {
    (1, "poj"): "io", (2, "poj"): "tu", (1, "mn"): "noi", (2, "mn"): "voi", (3, "mn"): "loro",
}
KLITYKI = {
    (1, "poj"): "mi", (2, "poj"): "ti", (1, "mn"): "ci", (2, "mn"): "vi",
    (3, "poj", "m"): "lo", (3, "poj", "f"): "la", (3, "mn", "m"): "li", (3, "mn", "f"): "le",
}
ZWROTNE = {
    (1, "poj"): "mi", (2, "poj"): "ti", (3, "poj"): "si",
    (1, "mn"): "ci", (2, "mn"): "vi", (3, "mn"): "si",
}
DZIERZAWCZE = {
    "io": ("mio", "mia", "miei", "mie"), "tu": ("tuo", "tua", "tuoi", "tue"),
    "lui": ("suo", "sua", "suoi", "sue"), "noi": ("nostro", "nostra", "nostri", "nostre"),
    "voi": ("vostro", "vostra", "vostri", "vostre"), "loro": ("loro", "loro", "loro", "loro"),
}

KONCOWKI = {
    "are": ("o", "i", "a", "iamo", "ate", "ano"),
    "ere": ("o", "i", "e", "iamo", "ete", "ono"),
    "ire": ("o", "i", "e", "iamo", "ite", "ono"),
    "isc": ("isco", "isci", "isce", "iamo", "ite", "iscono"),
}
PRESENTE = {
    "essere": ("sono", "sei", "è", "siamo", "siete", "sono"),
    "avere": ("ho", "hai", "ha", "abbiamo", "avete", "hanno"),
    "andare": ("vado", "vai", "va", "andiamo", "andate", "vanno"),
    "venire": ("vengo", "vieni", "viene", "veniamo", "venite", "vengono"),
    "uscire": ("esco", "esci", "esce", "usciamo", "uscite", "escono"),
    "fare": ("faccio", "fai", "fa", "facciamo", "fate", "fanno"),
    "dire": ("dico", "dici", "dice", "diciamo", "dite", "dicono"),
    "dare": ("do", "dai", "dà", "diamo", "date", "danno"),
    "sapere": ("so", "sai", "sa", "sappiamo", "sapete", "sanno"),
    "bere": ("bevo", "bevi", "beve", "beviamo", "bevete", "bevono"),
    "rimanere": ("rimango", "rimani", "rimane", "rimaniamo", "rimanete", "rimangono"),
    "scegliere": ("scelgo", "scegli", "sceglie", "scegliamo", "scegliete", "scelgono"),
    "spegnere": ("spengo", "spegni", "spegne", "spegniamo", "spegnete", "spengono"),
    "morire": ("muoio", "muori", "muore", "moriamo", "morite", "muoiono"),
    "sedere": ("siedo", "siedi", "siede", "sediamo", "sedete", "siedono"),
    "odiare": ("odio", "odii", "odia", "odiamo", "odiate", "odiano"),
}
FUTURO_RDZEN = {
    "essere": "sar", "avere": "avr", "andare": "andr", "venire": "verr", "fare": "far",
    "dire": "dir", "dare": "dar", "sapere": "sapr", "bere": "berr", "vedere": "vedr",
    "rimanere": "rimarr", "cadere": "cadr",
}
IMPERFETTO_RDZEN = {"essere": "er", "fare": "face", "dire": "dice", "bere": "beve"}
ROZKAZ_TU = {
    "andare": "va'", "fare": "fa'", "dare": "da'", "dire": "di'",
    "avere": "abbi", "sapere": "sappi", "essere": "sii",
}
ROZKAZ_VOI = {"avere": "abbiate", "sapere": "sappiate", "essere": "siate"}

# Passato remoto: czasowniki "mocne" mają nieregularną 1. os. l.poj., 3. os. l.poj. i 3. os. l.mn.
# (lessi, lesse, lessero), a pozostałe osoby regularne (leggesti, leggemmo, leggeste).
REMOTO_MOCNE = {
    "avere": "ebbi", "bere": "bevvi", "leggere": "lessi", "scrivere": "scrissi", "vedere": "vidi",
    "chiudere": "chiusi", "prendere": "presi", "perdere": "persi", "conoscere": "conobbi",
    "sapere": "seppi", "fare": "feci", "dire": "dissi", "dipingere": "dipinsi", "rompere": "ruppi",
    "spingere": "spinsi", "vincere": "vinsi", "nascondere": "nascosi", "accendere": "accesi",
    "spegnere": "spensi", "mettere": "misi", "scegliere": "scelsi", "venire": "venni",
    "rimanere": "rimasi", "cadere": "caddi", "nascere": "nacqui", "ridere": "risi",
    "sorridere": "sorrisi", "piangere": "piansi", "correre": "corsi", "muovere": "mossi",
    "sedere": "sedetti",
}
REMOTO_PELNE = {
    "essere": ("fui", "fosti", "fu", "fummo", "foste", "furono"),
    "dare": ("diedi", "desti", "diede", "demmo", "deste", "diedero"),
}
CONG_PELNE = {
    "essere": ("sia", "sia", "sia", "siamo", "siate", "siano"),
    "avere": ("abbia", "abbia", "abbia", "abbiamo", "abbiate", "abbiano"),
    "dare": ("dia", "dia", "dia", "diamo", "diate", "diano"),
    "sapere": ("sappia", "sappia", "sappia", "sappiamo", "sappiate", "sappiano"),
}
CONG_IMPERFETTO_RDZEN = {"essere": "fo", "dare": "de"}

# Czas złożony -> czas posiłkowego essere/avere (passato prossimo = presente + imiesłów).
ZLOZONE = {
    "passato": "presente", "trapassato": "imperfetto", "trapassato_remoto": "remoto",
    "futuro_anteriore": "futuro", "condizionale_passato": "condizionale",
    "cong_passato": "cong_presente", "cong_trapassato": "cong_imperfetto",
}
# da + rodzajnik określony = przyimek ściągnięty (dal ragazzo, dall'uomo).
DA = {"il": "dal", "lo": "dallo", "l'": "dall'", "la": "dalla", "i": "dai", "gli": "dagli", "le": "dalle"}
SPRAWCA = {"io": "me", "tu": "te"}

CZASY = {
    "presente": "indicativo · presente (teraźniejszy)",
    "passato": "indicativo · passato prossimo (przeszły złożony)",
    "imperfetto": "indicativo · imperfetto (przeszły niedokonany)",
    "trapassato": "indicativo · trapassato prossimo (zaprzeszły)",
    "remoto": "indicativo · passato remoto (przeszły dokonany)",
    "trapassato_remoto": "indicativo · trapassato remoto (zaprzeszły dokonany)",
    "futuro": "indicativo · futuro semplice (przyszły)",
    "futuro_anteriore": "indicativo · futuro anteriore (przyszły uprzedni)",
    "condizionale": "condizionale · presente (przypuszczający teraźniejszy)",
    "condizionale_passato": "condizionale · passato (przypuszczający przeszły)",
    "cong_presente": "congiuntivo · presente (łączący teraźniejszy)",
    "cong_passato": "congiuntivo · passato (łączący przeszły)",
    "cong_imperfetto": "congiuntivo · imperfetto (łączący niedokonany)",
    "cong_trapassato": "congiuntivo · trapassato (łączący zaprzeszły)",
}
STRONY = {"czynna": "czynna", "bierna": "bierna (essere)", "bierna_venire": "bierna (venire)"}
# Posiłkowy strony biernej dla każdej opcji z STRONY.
POSILKOWY_BIERNEJ = {"bierna": "essere", "bierna_venire": "venire"}
# Osoby, które mają rozkaźnik: tu, noi, voi oraz forma grzecznościowa Lei (3 l.poj.) i Loro (3 l.mn.).
OSOBY_ROZKAZU = ((2, "poj"), (1, "mn"), (2, "mn"), (3, "poj"), (3, "mn"))
FORMY = {
    "twierdzaca": "twierdząca", "przeczaca": "przecząca",
    "pytajaca": "pytająca", "rozkazujaca": "rozkazująca",
}


def _indeks(osoba, liczba):
    return osoba - 1 + (3 if liczba == "mn" else 0)


def _przed_lo(slowo):
    # Te początki wymagają form lo, uno, gli (lo zio, uno studente).
    return (slowo[0] == "s" and slowo[1] not in SAMOGLOSKI) or slowo.startswith(SPOLGLOSKI_LO)


def _samogloska(slowo):
    return slowo[0] in SAMOGLOSKI


def rodzajnik_okreslony(nastepne, rodzaj, liczba):
    if rodzaj == "f":
        if liczba == "mn":
            return "le"
        return "l'" if _samogloska(nastepne) else "la"
    if liczba == "mn":
        return "gli" if _samogloska(nastepne) or _przed_lo(nastepne) else "i"
    if _samogloska(nastepne):
        return "l'"
    return "lo" if _przed_lo(nastepne) else "il"


def rodzajnik_nieokreslony(nastepne, rodzaj, liczba):
    if liczba == "mn":
        # W l.mn. rolę rodzajnika nieokreślonego pełni di + rodzajnik.
        return {"i": "dei", "gli": "degli", "le": "delle"}[
            rodzajnik_okreslony(nastepne, rodzaj, "mn")
        ]
    if rodzaj == "f":
        return "un'" if _samogloska(nastepne) else "una"
    return "uno" if _przed_lo(nastepne) else "un"


def _jak_rodzajnik(rdzen, nastepne, rodzaj, liczba):
    # quello i bello odmieniają się jak rodzajnik określony: quel, quello, quell', quei...
    koncowka = {"il": "l", "lo": "llo", "l'": "ll'", "la": "lla", "i": "i", "gli": "gli", "le": "lle"}
    return rdzen + koncowka[rodzajnik_okreslony(nastepne, rodzaj, liczba)]


def wskazujacy(ktory, nastepne, rodzaj, liczba):
    if ktory == "quello":
        return _jak_rodzajnik("que", nastepne, rodzaj, liczba)
    if liczba == "mn":
        return "questi" if rodzaj == "m" else "queste"
    if _samogloska(nastepne):
        return "quest'"
    return "questo" if rodzaj == "m" else "questa"


def mnoga_rzeczownika(wpis):
    if len(wpis) > 3:
        return wpis[3]
    slowo, rodzaj = wpis[0], wpis[1]
    if slowo.endswith(("ca", "ga")) and rodzaj == "f":
        return slowo[:-1] + "he"
    if slowo.endswith("a") and rodzaj == "f":
        return slowo[:-1] + "e"
    return slowo[:-1] + "i"


def forma_przymiotnika(wpis, rodzaj, liczba):
    slowo = wpis[0]
    if len(wpis) > 2:
        mn_m, mn_f = wpis[2], wpis[3]
    elif slowo.endswith("o"):
        mn_m, mn_f = slowo[:-1] + "i", slowo[:-1] + "e"
    else:
        mn_m, mn_f = slowo[:-1] + "i", slowo[:-1] + "i"
    if liczba == "mn":
        return mn_m if rodzaj == "m" else mn_f
    if rodzaj == "f" and slowo.endswith("o"):
        return slowo[:-1] + "a"
    return slowo


def przymiotnik_przed(wpis, nastepne, rodzaj, liczba):
    # bello i buono przed rzeczownikiem skracają się (bel ragazzo, buon amico).
    if wpis[0] == "bello":
        return _jak_rodzajnik("be", nastepne, rodzaj, liczba)
    if wpis[0] == "buono" and liczba == "poj":
        if rodzaj == "f":
            return "buon'" if _samogloska(nastepne) else "buona"
        return "buono" if _przed_lo(nastepne) else "buon"
    return forma_przymiotnika(wpis, rodzaj, liczba)


def fraza_rzeczownikowa(f, notatki):
    """Zwraca listę (kategoria, słowo) oraz (osoba, liczba, rodzaj) frazy."""
    wpis = RZECZ.get(f.get("rzeczownik"))
    if wpis is None:
        raise ValueError("Wybierz rzeczownik.")
    rodzaj, liczba = wpis[1], f.get("liczba", "poj")
    rzecz = wpis[0] if liczba == "poj" else mnoga_rzeczownika(wpis)

    przym = PRZYM.get(f.get("przymiotnik"))
    rdzen = [("N", rzecz)]
    if przym and f.get("pozycja") == "przed":
        rdzen.insert(0, ("Adj", przymiotnik_przed(przym, rzecz, rodzaj, liczba)))
    elif przym:
        rdzen.append(("Adj", forma_przymiotnika(przym, rodzaj, liczba)))
    pierwsze = rdzen[0][1]

    okreslnik = f.get("okreslnik", "okreslony")
    tokeny = []
    if okreslnik == "okreslony":
        art = rodzajnik_okreslony(pierwsze, rodzaj, liczba)
        tokeny = [("Det", art)]
        notatki.append(f"Rodzajnik „{art}” zależy od rodzaju, liczby i początku słowa „{pierwsze}”.")
    elif okreslnik == "nieokreslony":
        tokeny = [("Det", rodzajnik_nieokreslony(pierwsze, rodzaj, liczba))]
        if liczba == "mn":
            notatki.append("W l.mn. „dei/degli/delle” zastępują rodzajnik nieokreślony.")
    elif okreslnik == "wskazujacy":
        tokeny = [("Det", wskazujacy(f.get("wskazujacy", "questo"), pierwsze, rodzaj, liczba))]
    elif okreslnik == "dzierzawczy":
        wlasciciel = f.get("wlasciciel", "io")
        pos = DZIERZAWCZE[wlasciciel][(rodzaj == "f") + 2 * (liczba == "mn")]
        bez_rodzajnika = (
            wpis[0] in RODZINA and liczba == "poj" and not przym and wlasciciel != "loro"
        )
        if bez_rodzajnika:
            notatki.append("Członek rodziny w l.poj. z zaimkiem dzierżawczym nie ma rodzajnika.")
        else:
            tokeny.append(("Det", rodzajnik_okreslony(pos, rodzaj, liczba)))
        tokeny.append(("Pos", pos))
    return tokeny + rdzen, (3, liczba, rodzaj)


def _rdzen_bezokolicznika(bezokolicznik):
    return bezokolicznik[:-2] + "e" if bezokolicznik.endswith("si") else bezokolicznik


def _klasa(inf, wpis):
    if len(wpis) > 3 and wpis[3].get("isc"):
        return "isc"
    return inf[-3:]


def _dolacz_are(rdzen, koncowka):
    # Pisownia -are: cerco/cerchi, mangio/mangi, studio/studi, mangerò, studierò.
    if rdzen[-1] in "cg" and koncowka[0] in "ie":
        return rdzen + "h" + koncowka
    if rdzen[-1] == "i" and (koncowka[0] == "i" or (koncowka[0] == "e" and rdzen[-2] in "cg")):
        return rdzen[:-1] + koncowka
    return rdzen + koncowka


def presente(inf, klasa, i):
    if inf in PRESENTE:
        return PRESENTE[inf][i]
    koncowka = KONCOWKI[klasa][i]
    return _dolacz_are(inf[:-3], koncowka) if klasa == "are" else inf[:-3] + koncowka


def _rdzen_futuro(inf, klasa):
    if inf in FUTURO_RDZEN:
        return FUTURO_RDZEN[inf]
    return _dolacz_are(inf[:-3], "er") if klasa == "are" else inf[:-1]


def passato_remoto(inf, i):
    if inf in REMOTO_PELNE:
        return REMOTO_PELNE[inf][i]
    if i in (1, 3, 4):
        # tu, noi, voi: zawsze od tematu regularnego (mangia-sti, vende-mmo, face-ste).
        return IMPERFETTO_RDZEN.get(inf, inf[:-2]) + {1: "sti", 3: "mmo", 4: "ste"}[i]
    if inf in REMOTO_MOCNE:
        mocny = REMOTO_MOCNE[inf]
        return {0: mocny, 2: mocny[:-1] + "e", 5: mocny[:-1] + "ero"}[i]
    koncowki = {"are": ("ai", "ò", "arono"), "ere": ("ei", "é", "erono"), "ire": ("ii", "ì", "irono")}
    return inf[:-3] + koncowki[inf[-3:]][(0, 2, 5).index(i)]


def cong_presente(inf, klasa, i):
    if inf in CONG_PELNE:
        return CONG_PELNE[inf][i]
    if i == 3:
        return presente(inf, klasa, 3)
    if i == 4:
        return presente(inf, klasa, 3)[:-3] + "ate"
    loro = i == 5
    if inf in PRESENTE and inf != "odiare":
        # Nieregularne biorą temat z 1. osoby presente: vado -> vada, faccio -> faccia.
        return PRESENTE[inf][0][:-1] + ("ano" if loro else "a")
    if klasa == "are":
        return _dolacz_are(inf[:-3], "ino" if loro else "i")
    if klasa == "isc":
        return inf[:-3] + ("iscano" if loro else "isca")
    return inf[:-3] + ("ano" if loro else "a")


def odmien(inf, klasa, czas, i):
    if czas == "presente":
        return presente(inf, klasa, i)
    if czas == "remoto":
        return passato_remoto(inf, i)
    if czas == "cong_presente":
        return cong_presente(inf, klasa, i)
    if czas == "cong_imperfetto":
        rdzen = CONG_IMPERFETTO_RDZEN.get(inf) or IMPERFETTO_RDZEN.get(inf, inf[:-2])
        return rdzen + ("ssi", "ssi", "sse", "ssimo", "ste", "ssero")[i]
    if czas == "imperfetto":
        if inf == "essere":
            return ("ero", "eri", "era", "eravamo", "eravate", "erano")[i]
        rdzen = IMPERFETTO_RDZEN.get(inf, inf[:-2])
        return rdzen + ("vo", "vi", "va", "vamo", "vate", "vano")[i]
    if czas == "futuro":
        return _rdzen_futuro(inf, klasa) + ("ò", "ai", "à", "emo", "ete", "anno")[i]
    if czas == "condizionale":
        return _rdzen_futuro(inf, klasa) + ("ei", "esti", "ebbe", "emmo", "este", "ebbero")[i]
    raise ValueError(f"Nieznany czas: {czas}")


def imieslow(inf, wpis):
    if len(wpis) > 3 and "pos" in wpis[3]:
        return wpis[3]["pos"]
    return inf[:-3] + {"are": "ato", "ere": "uto", "ire": "ito"}[inf[-3:]]


def _zgoda(imieslow_m, rodzaj, liczba):
    return imieslow_m[:-1] + {
        ("m", "poj"): "o", ("f", "poj"): "a", ("m", "mn"): "i", ("f", "mn"): "e",
    }[(rodzaj, liczba)]


def rozkazujacy(inf, klasa, osoba, liczba):
    if osoba == 3:
        # Forma grzecznościowa: Lei = 3 os. l.poj., Loro = 3 os. l.mn. congiuntivo presente
        # (mangi, mangino, faccia, sia).
        return cong_presente(inf, klasa, _indeks(osoba, liczba))
    if (osoba, liczba) == (2, "poj"):
        if inf in ROZKAZ_TU:
            return ROZKAZ_TU[inf]
        return inf[:-3] + "a" if klasa == "are" else presente(inf, klasa, 1)
    if (osoba, liczba) == (2, "mn") and inf in ROZKAZ_VOI:
        return ROZKAZ_VOI[inf]
    return presente(inf, klasa, _indeks(osoba, liczba))


def dolacz_klityke(forma, klityka):
    # fa' + lo = fallo, mangia + la = mangiala.
    if forma.endswith("'"):
        return forma[:-1], klityka[0] + klityka
    return forma, klityka


def _podmiot(wybor, rozkaz, notatki):
    """Zwraca (cechy, tokeny frazy lub None, gdy podmiot jest ukryty)."""
    p = wybor.get("podmiot") or {}
    if p.get("typ") == "fraza":
        if rozkaz:
            raise ValueError("Tryb rozkazujący wymaga zaimka: tu, noi, voi albo Lei, Loro (os. 3).")
        if p.get("okreslnik") == "brak":
            raise ValueError("Podmiot przed czasownikiem musi mieć określnik.")
        tokeny, cechy = fraza_rzeczownikowa(p, notatki)
        return cechy, tokeny
    osoba, liczba, rodzaj = int(p.get("osoba", 1)), p.get("liczba", "poj"), p.get("rodzaj", "m")
    if rozkaz:
        if (osoba, liczba) not in OSOBY_ROZKAZU:
            raise ValueError("Tryb rozkazujący wymaga zaimka: tu, noi, voi albo Lei, Loro (os. 3).")
        notatki.append("W trybie rozkazującym podmiot jest ukryty.")
        if osoba == 3:
            _notatka_grzecznosciowa(liczba, notatki)
        return (osoba, liczba, rodzaj), None
    if p.get("opusc"):
        notatki.append("Włoski może opuścić zaimek, bo osobę widać w końcówce czasownika.")
        return (osoba, liczba, rodzaj), None
    zaimek = ZAIMKI.get((osoba, liczba)) or ("lui" if rodzaj == "m" else "lei")
    return (osoba, liczba, rodzaj), [("Pron", zaimek)]


def _dopelnienie(wybor, cechy_s, notatki):
    """Zwraca (tokeny frazy, klityka, cechy, czy_zwrotne)."""
    o = wybor.get("dopelnienie") or {}
    if o.get("typ") == "fraza":
        if o.get("okreslnik") == "brak":
            notatki.append("Bez określnika można tylko przy rzeczownikach niepoliczalnych i w l.mn. (mangio pane).")
        tokeny, cechy = fraza_rzeczownikowa(o, notatki)
        return tokeny, None, cechy, False
    osoba, liczba, rodzaj = int(o.get("osoba", 3)), o.get("liczba", "poj"), o.get("rodzaj", "m")
    klityka = KLITYKI.get((osoba, liczba)) or KLITYKI[(osoba, liczba, rodzaj)]
    # Ta sama osoba 1. lub 2. w S i O to czynność na sobie: vedo + mi = mi sono visto.
    zwrotne = osoba < 3 and (osoba, liczba) == cechy_s[:2]
    notatki.append(f"Zaimek-dopełnienie to klityka „{klityka}”: stoi przy czasowniku, nie po nim.")
    return None, klityka, (osoba, liczba, rodzaj), zwrotne


def _sklej(tokeny):
    tekst = ""
    for slowo in tokeny:
        if slowo:
            tekst += slowo if not tekst or tekst.endswith("'") else " " + slowo
    return tekst


def _wezel(etykieta, *dzieci):
    return {"etykieta": etykieta, "dzieci": [d for d in dzieci if d]}


def _lisc(kategoria, slowo):
    return {"etykieta": kategoria, "slowo": slowo, "dzieci": []}


def _np(tokeny):
    return _wezel("NP", *[_lisc(k, s) for k, s in tokeny if s])


def _notatka_grzecznosciowa(liczba, notatki):
    forma = "Lei" if liczba == "poj" else "Loro"
    notatki.append(
        f"Forma grzecznościowa „{forma}”: rozkaźnik to congiuntivo presente "
        f"(3 os. {'l.poj.' if liczba == 'poj' else 'l.mn.'}), a klityka stoi przed czasownikiem (La mangi!)."
    )
    if liczba == "mn":
        notatki.append("„Loro” w rozkaźniku jest dziś bardzo formalne, zwykle mówi się „voi”.")


def _notatka_czasu(czas, notatki):
    if czas in ("remoto", "trapassato_remoto"):
        notatki.append("Passato remoto to czas literacki i południowy, w mowie zwykle passato prossimo.")
    if czas == "trapassato_remoto":
        notatki.append("Trapassato remoto występuje zwykle w zdaniu podrzędnym po „dopo che”, „appena”.")


def _wynik(czesci, drzewo, forma, czas, rozkaz, notatki, cechy, strona):
    # Congiuntivo w zdaniu pojedynczym: życzenie lub zachęta (Che entri! Magari piovesse!).
    if czas.startswith("cong") and not rozkaz:
        partykula = "magari" if czas in ("cong_imperfetto", "cong_trapassato") else "che"
        czesci.insert(0, {"rola": "Part", "tekst": partykula, "doklej": False, "tytul": "partykuła"})
        drzewo["dzieci"].insert(0, _lisc("Part", partykula))
        notatki.append(f"Congiuntivo w zdaniu pojedynczym wyraża życzenie, więc zdanie zaczyna „{partykula}”.")

    # Pierwsza litera zdania wielka, na końcu znak zależny od formy.
    pierwsza = czesci[0]["tekst"]
    czesci[0]["tekst"] = pierwsza[0].upper() + pierwsza[1:]
    if forma == "pytajaca":
        znak = "?"
    elif rozkaz or czas.startswith("cong"):
        znak = "!"
    else:
        znak = "."
    zdanie = ""
    for c in czesci:
        zdanie += c["tekst"] if c["doklej"] or not zdanie else " " + c["tekst"]
    zdanie += znak

    osoba, liczba, rodzaj = cechy
    return {
        "zdanie": zdanie,
        "czesci": czesci,
        "znak": znak,
        "drzewo": drzewo,
        "notatki": notatki,
        "cechy": {"osoba": osoba, "liczba": liczba, "rodzaj": rodzaj},
        "strona": strona,
    }


def _drzewo_podmiotu(tokeny):
    if not tokeny:
        return _wezel("S", _lisc("∅", "ukryty"))
    if len(tokeny) == 1 and tokeny[0][0] == "Pron":
        return _wezel("S", _lisc("Pron", tokeny[0][1]))
    return _wezel("S", _np(tokeny))


def _sprawca(p, notatki):
    """Dawny podmiot w stronie biernej: da + fraza albo da + zaimek (dal ragazzo, da me)."""
    if p.get("typ") == "fraza":
        if p.get("okreslnik") == "brak":
            raise ValueError("Podmiot musi mieć określnik.")
        tokeny, _ = fraza_rzeczownikowa(p, notatki)
        if tokeny[0][0] == "Det" and tokeny[0][1] in DA:
            sciagniety = DA[tokeny[0][1]]
            notatki.append(f"Przyimek „da” łączy się z rodzajnikiem: da + {tokeny[0][1]} = {sciagniety}.")
            return [("P+Det", sciagniety)] + tokeny[1:]
        return [("P", "da")] + tokeny
    if p.get("opusc"):
        notatki.append("Sprawcę w stronie biernej można pominąć.")
        return None
    osoba, liczba, rodzaj = int(p.get("osoba", 1)), p.get("liczba", "poj"), p.get("rodzaj", "m")
    zaimek = ZAIMKI.get((osoba, liczba)) or ("lui" if rodzaj == "m" else "lei")
    if zaimek in SPRAWCA:
        notatki.append(f"Po przyimku zaimek ma formę akcentowaną: da {SPRAWCA[zaimek]}.")
    return [("P", "da"), ("Pron", SPRAWCA.get(zaimek, zaimek))]


BLAD_BIERNA_ROZKAZ = (
    "W stronie biernej w trybie rozkazującym dopełnienie musi być zaimkiem: "
    "ti, ci, vi albo lo/la (Lei), li/le (Loro)."
)


def _generuj_bierna(wybor, orz, inf, wpis, forma, czas, rozkaz, notatki, strona="bierna"):
    """Strona bierna: O staje się podmiotem, S sprawcą (La mela è mangiata dal ragazzo).

    strona = "bierna" (posiłkowy essere) albo "bierna_venire" (La mela viene mangiata).
    """
    posilkowy = POSILKOWY_BIERNEJ[strona]
    if posilkowy == "venire":
        if rozkaz:
            raise ValueError(
                "Strona bierna z „venire” nie ma trybu rozkazującego. "
                "Rozkaźnik strony biernej tworzy się z „essere” (Sii amato!, Sia amato!)."
            )
        if czas in ZLOZONE:
            raise ValueError(
                "Strona bierna z „venire” jest tylko w czasach prostych. W czasach złożonych "
                "używa się „essere” (La mela è stata mangiata, nie *è venuta mangiata)."
            )
    o = wybor.get("dopelnienie") or {}
    if o.get("typ") == "fraza":
        if rozkaz:
            raise ValueError(BLAD_BIERNA_ROZKAZ)
        if o.get("okreslnik") == "brak":
            raise ValueError("W stronie biernej dopełnienie staje się podmiotem, więc musi mieć określnik.")
        tokeny_p, cechy = fraza_rzeczownikowa(o, notatki)
    else:
        cechy = (int(o.get("osoba", 3)), o.get("liczba", "poj"), o.get("rodzaj", "m"))
        if rozkaz:
            if cechy[:2] not in OSOBY_ROZKAZU:
                raise ValueError(BLAD_BIERNA_ROZKAZ)
            tokeny_p = None
            notatki.append("W trybie rozkazującym podmiot jest ukryty.")
            if cechy[0] == 3:
                _notatka_grzecznosciowa(cechy[1], notatki)
        else:
            zaimek = ZAIMKI.get(cechy[:2]) or ("lui" if cechy[2] == "m" else "lei")
            tokeny_p = [("Pron", zaimek)]
            notatki.append(f"Zaimek-dopełnienie w stronie biernej staje się podmiotem: „{zaimek}”.")
    osoba, liczba, rodzaj = cechy
    i = _indeks(osoba, liczba)
    tokeny_a = _sprawca(wybor.get("podmiot") or {}, notatki)

    part = _zgoda(imieslow(inf, wpis), rodzaj, liczba)
    notatki.append(f"Strona bierna: {posilkowy} + imiesłów zgodny z nowym podmiotem („{part}”).")
    if rozkaz:
        if orz.get("przeczenie") and (osoba, liczba) == (2, "poj"):
            glowny = "essere"
            notatki.append("Zakaz dla „tu”: non + bezokolicznik.")
        else:
            glowny = rozkazujacy("essere", "ere", osoba, liczba)
        slowa_v = [("Aux", glowny), ("V", part)]
    elif czas in ZLOZONE:
        stato = _zgoda("stato", rodzaj, liczba)
        slowa_v = [("Aux", odmien("essere", "ere", ZLOZONE[czas], i)), ("Aux", stato), ("V", part)]
        notatki.append(f"Czas złożony w stronie biernej: essere + „{stato}” + imiesłów.")
    elif posilkowy == "venire":
        slowa_v = [("Aux", odmien("venire", "ire", czas, i)), ("V", part)]
        notatki.append("„Venire” zamiast „essere” podkreśla czynność, a nie stan; działa tylko w czasach prostych.")
    else:
        slowa_v = [("Aux", odmien("essere", "ere", czas, i)), ("V", part)]
        notatki.append("W czasach prostych zamiast essere można użyć venire (la mela viene mangiata).")
    if not rozkaz:
        _notatka_czasu(czas, notatki)

    przeczenie = forma == "przeczaca" or (rozkaz and orz.get("przeczenie"))
    czesci = []

    def dodaj(rola, tekst, tytul=None):
        czesci.append({"rola": rola, "tekst": tekst, "doklej": False, "tytul": tytul})

    if tokeny_p:
        dodaj("O", _sklej([s for _, s in tokeny_p]), "podmiot strony biernej (dawne dopełnienie)")
    dzieci_vp = []
    if przeczenie:
        dodaj("V", "non")
        dzieci_vp.append(_lisc("Neg", "non"))
    for kategoria, slowo in slowa_v:
        dodaj("V", slowo)
        dzieci_vp.append(_lisc(kategoria, slowo))
    if tokeny_a:
        dodaj("S", _sklej([s for _, s in tokeny_a]), "dopełnienie sprawcy (dawny podmiot)")
        dzieci_vp.append(_wezel("PP", *[_lisc(k, s) for k, s in tokeny_a]))

    drzewo = _wezel("Zdanie", _drzewo_podmiotu(tokeny_p), _wezel("VP", *dzieci_vp))
    return _wynik(czesci, drzewo, forma, czas, rozkaz, notatki, cechy, strona)


def generuj(wybor):
    notatki = []
    orz = wybor.get("orzeczenie") or {}
    wpis = CZAS.get(orz.get("czasownik"))
    if wpis is None:
        raise ValueError("Wybierz czasownik.")
    inf_slownik, typ = wpis[0], wpis[1]
    inf = _rdzen_bezokolicznika(inf_slownik)
    klasa = _klasa(inf, wpis)
    forma = orz.get("forma", "twierdzaca")
    czas = orz.get("czas", "presente")
    if czas not in CZASY:
        raise ValueError(f"Nieznany czas: {czas}")
    rozkaz = forma == "rozkazujaca"
    strona = orz.get("strona", "czynna")
    if strona not in STRONY:
        raise ValueError(f"Nieznana strona: {strona}")

    if strona in POSILKOWY_BIERNEJ:
        if typ != "p":
            raise ValueError("Strona bierna jest tylko dla czasowników przechodnich.")
        return _generuj_bierna(wybor, orz, inf, wpis, forma, czas, rozkaz, notatki, strona)

    cechy_s, tokeny_s = _podmiot(wybor, rozkaz, notatki)
    osoba, liczba, rodzaj = cechy_s
    i = _indeks(osoba, liczba)

    tokeny_o, klityka_o, cechy_o, ta_sama_osoba = None, None, None, False
    if typ == "p":
        tokeny_o, klityka_o, cechy_o, ta_sama_osoba = _dopelnienie(wybor, cechy_s, notatki)

    klityka = ZWROTNE[(osoba, liczba)] if typ == "z" else klityka_o
    zwrotne = typ == "z" or ta_sama_osoba
    rola_klityki = "V" if typ == "z" else "O"

    # Czasownik: lista (kategoria, słowo) bez klityki.
    if rozkaz:
        if orz.get("przeczenie") and (osoba, liczba) == (2, "poj"):
            glowny = inf[:-1] if klityka else inf
            notatki.append("Zakaz dla „tu”: non + bezokolicznik.")
        else:
            glowny = rozkazujacy(inf, klasa, osoba, liczba)
        slowa_v = [("V", glowny)]
    elif czas in ZLOZONE:
        aux = "essere" if zwrotne or (len(wpis) > 3 and wpis[3].get("aux") == "essere") else "avere"
        part = imieslow(inf, wpis)
        forma_aux = odmien(aux, "ere", ZLOZONE[czas], i)
        if aux == "essere":
            part = _zgoda(part, rodzaj, liczba)
            notatki.append(f"Z „essere” imiesłów zgadza się z podmiotem: „{part}”.")
        elif klityka in ("lo", "la", "li", "le"):
            part = _zgoda(part, cechy_o[2], cechy_o[1])
            notatki.append(f"Klityka „{klityka}” wymusza zgodę imiesłowu: „{part}”.")
        else:
            notatki.append("Z „avere” imiesłów zostaje w formie na -o.")
        slowa_v = [("Aux", forma_aux), ("V", part)]
    else:
        slowa_v = [("V", odmien(inf, klasa, czas, i))]
    if not rozkaz:
        _notatka_czasu(czas, notatki)

    przeczenie = forma == "przeczaca" or (rozkaz and orz.get("przeczenie"))
    czesci = []

    def dodaj(rola, tekst, doklej=False):
        czesci.append({"rola": rola, "tekst": tekst, "doklej": doklej, "tytul": None})

    if tokeny_s:
        dodaj("S", _sklej([s for _, s in tokeny_s]))
    if przeczenie:
        dodaj("V", "non")

    dzieci_vp = [_lisc("Neg", "non")] if przeczenie else []
    pierwszy_v = slowa_v[0][1]
    if rozkaz and klityka and osoba != 3:
        # Klityka dokleja się na końcu rozkaźnika i bezokolicznika: mangiala, lavati.
        # Wyjątek: Lei/Loro (congiuntivo), tam klityka stoi przed czasownikiem (La mangi!).
        rdzen_v, doklejka = dolacz_klityke(pierwszy_v, klityka)
        dodaj("V", rdzen_v)
        dodaj(rola_klityki, doklejka, doklej=True)
        dzieci_vp += [_lisc("V", rdzen_v), _lisc("Cl", doklejka)]
    else:
        if klityka:
            elizja = klityka in ("lo", "la") and pierwszy_v[0] in SAMOGLOSKI + "h"
            pokazana = "l'" if elizja else klityka
            dodaj(rola_klityki, pokazana)
            dzieci_vp.append(_lisc("Cl", pokazana))
        for kategoria, slowo in slowa_v:
            dodaj("V", slowo, doklej=czesci[-1]["tekst"].endswith("'") if czesci else False)
            dzieci_vp.append(_lisc(kategoria, slowo))

    drzewo_o = None
    if tokeny_o:
        dodaj("O", _sklej([s for _, s in tokeny_o]))
        drzewo_o = _np(tokeny_o)

    drzewo = _wezel("Zdanie", _drzewo_podmiotu(tokeny_s), _wezel("VP", *dzieci_vp, drzewo_o))
    return _wynik(czesci, drzewo, forma, czas, rozkaz, notatki, cechy_s, "czynna")


def slownik():
    """Słownik dla interfejsu."""
    return {
        "rzeczowniki": [
            {"slowo": r[0], "rodzaj": r[1], "pl": r[2], "mnoga": mnoga_rzeczownika(r)}
            for r in sorted(RZECZOWNIKI, key=lambda r: r[0])
        ],
        "przymiotniki": [
            {"slowo": p[0], "pl": p[1]} for p in sorted(PRZYMIOTNIKI, key=lambda p: p[0])
        ],
        "czasowniki": [
            {"slowo": c[0], "typ": c[1], "pl": c[2]}
            for c in sorted(CZASOWNIKI, key=lambda c: c[0])
        ],
        "czasy": CZASY,
        "formy": FORMY,
        "strony": STRONY,
    }
