"""Testy generatora: python src/etap4_test.py (z głównego folderu repo)."""
import unittest

from etap4_gramatyka import generuj, mnoga_rzeczownika, slownik
from etap4_slownik import CZASOWNIKI, PRZYMIOTNIKI, RZECZOWNIKI


def fraza(rzeczownik, okreslnik="okreslony", liczba="poj", przymiotnik="", pozycja="po", **reszta):
    return dict(typ="fraza", rzeczownik=rzeczownik, okreslnik=okreslnik, liczba=liczba,
                przymiotnik=przymiotnik, pozycja=pozycja, **reszta)


def zaimek(osoba, liczba="poj", rodzaj="m", opusc=False):
    return dict(typ="zaimek", osoba=osoba, liczba=liczba, rodzaj=rodzaj, opusc=opusc)


def zdanie(s, v, o=None, czas="presente", forma="twierdzaca", przeczenie=False):
    return generuj({
        "podmiot": s, "dopelnienie": o,
        "orzeczenie": dict(czasownik=v, czas=czas, forma=forma, przeczenie=przeczenie),
    })["zdanie"]


class Slownik(unittest.TestCase):
    def test_po_100_slow(self):
        self.assertGreaterEqual(len(RZECZOWNIKI), 100)
        self.assertGreaterEqual(len(PRZYMIOTNIKI), 100)
        self.assertGreaterEqual(len(CZASOWNIKI), 100)

    def test_bez_duplikatow(self):
        for lista in (RZECZOWNIKI, PRZYMIOTNIKI, CZASOWNIKI):
            slowa = [w[0] for w in lista]
            self.assertEqual(len(slowa), len(set(slowa)))

    def test_mnoga(self):
        wpisy = {r[0]: r for r in RZECZOWNIKI}
        for sg, pl in [("ragazzo", "ragazzi"), ("casa", "case"), ("cane", "cani"), ("barca", "barche"),
                       ("chiave", "chiavi"), ("mucca", "mucche"), ("uomo", "uomini"), ("città", "città")]:
            self.assertEqual(mnoga_rzeczownika(wpisy[sg]), pl)


class FrazaRzeczownikowa(unittest.TestCase):
    def test_rodzajniki(self):
        for f, oczekiwane in [
            (fraza("ragazzo"), "Il ragazzo dorme."), (fraza("zio"), "Lo zio dorme."),
            (fraza("studente"), "Lo studente dorme."), (fraza("uomo"), "L'uomo dorme."),
            (fraza("donna"), "La donna dorme."), (fraza("amica"), "L'amica dorme."),
            (fraza("ragazzo", liczba="mn"), "I ragazzi dormono."),
            (fraza("zio", liczba="mn"), "Gli zii dormono."),
            (fraza("uomo", liczba="mn"), "Gli uomini dormono."),
            (fraza("donna", liczba="mn"), "Le donne dormono."),
            (fraza("ragazzo", "nieokreslony"), "Un ragazzo dorme."),
            (fraza("studente", "nieokreslony"), "Uno studente dorme."),
            (fraza("amica", "nieokreslony"), "Un'amica dorme."),
            (fraza("donna", "nieokreslony"), "Una donna dorme."),
            (fraza("ragazzo", "nieokreslony", "mn"), "Dei ragazzi dormono."),
            (fraza("uomo", "nieokreslony", "mn"), "Degli uomini dormono."),
            (fraza("donna", "nieokreslony", "mn"), "Delle donne dormono."),
        ]:
            self.assertEqual(zdanie(f, "dormire"), oczekiwane)

    def test_bez_okreslnika(self):
        with self.assertRaises(ValueError):
            zdanie(fraza("cane", "brak", "mn"), "dormire")
        self.assertEqual(zdanie(zaimek(1), "mangiare", fraza("pane", "brak")), "Io mangio pane.")

    def test_wskazujace(self):
        for f, oczekiwane in [
            (fraza("uomo", "wskazujacy", wskazujacy="questo"), "Quest'uomo dorme."),
            (fraza("donna", "wskazujacy", wskazujacy="questo"), "Questa donna dorme."),
            (fraza("ragazzo", "wskazujacy", wskazujacy="quello"), "Quel ragazzo dorme."),
            (fraza("zio", "wskazujacy", wskazujacy="quello"), "Quello zio dorme."),
            (fraza("uomo", "wskazujacy", wskazujacy="quello"), "Quell'uomo dorme."),
            (fraza("ragazzo", "wskazujacy", "mn", wskazujacy="quello"), "Quei ragazzi dormono."),
            (fraza("uomo", "wskazujacy", "mn", wskazujacy="quello"), "Quegli uomini dormono."),
            (fraza("donna", "wskazujacy", "mn", wskazujacy="quello"), "Quelle donne dormono."),
        ]:
            self.assertEqual(zdanie(f, "dormire"), oczekiwane)

    def test_dzierzawcze(self):
        for f, oczekiwane in [
            (fraza("libro", "dzierzawczy", wlasciciel="io"), "Il mio libro dorme."),
            (fraza("casa", "dzierzawczy", wlasciciel="tu"), "La tua casa dorme."),
            (fraza("amico", "dzierzawczy", "mn", wlasciciel="io"), "I miei amici dormono."),
            (fraza("madre", "dzierzawczy", wlasciciel="io"), "Mia madre dorme."),
            (fraza("madre", "dzierzawczy", "mn", wlasciciel="io"), "Le mie madri dormono."),
            (fraza("padre", "dzierzawczy", wlasciciel="loro"), "Il loro padre dorme."),
            (fraza("madre", "dzierzawczy", wlasciciel="io", przymiotnik="bello", pozycja="przed"),
             "La mia bella madre dorme."),
        ]:
            self.assertEqual(zdanie(f, "dormire"), oczekiwane)

    def test_przymiotniki(self):
        for f, oczekiwane in [
            (fraza("casa", przymiotnik="rosso"), "La casa rossa dorme."),
            (fraza("casa", liczba="mn", przymiotnik="bianco"), "Le case bianche dormono."),
            (fraza("ragazzo", przymiotnik="stanco", liczba="mn"), "I ragazzi stanchi dormono."),
            (fraza("donna", przymiotnik="felice", liczba="mn"), "Le donne felici dormono."),
            (fraza("uomo", przymiotnik="bello", pozycja="przed"), "Il bell'uomo dorme."),
            (fraza("ragazzo", przymiotnik="bello", pozycja="przed"), "Il bel ragazzo dorme."),
            (fraza("ragazzo", przymiotnik="bello", pozycja="przed", liczba="mn"), "I bei ragazzi dormono."),
            (fraza("studente", przymiotnik="bello", pozycja="przed"), "Il bello studente dorme."),
            (fraza("amico", przymiotnik="bello", pozycja="przed", liczba="mn"), "I begli amici dormono."),
            (fraza("amico", przymiotnik="buono", pozycja="przed"), "Il buon amico dorme."),
            (fraza("amica", przymiotnik="buono", pozycja="przed"), "La buon'amica dorme."),
            (fraza("studente", przymiotnik="buono", pozycja="przed", okreslnik="nieokreslony"),
             "Un buono studente dorme."),
            (fraza("amico", przymiotnik="vecchio", pozycja="przed"), "Il vecchio amico dorme."),
            (fraza("ragazzo", przymiotnik="alto", pozycja="przed"), "L'alto ragazzo dorme."),
            (fraza("casa", przymiotnik="rosa", liczba="mn"), "Le case rosa dormono."),
        ]:
            self.assertEqual(zdanie(f, "dormire"), oczekiwane)


class Czasownik(unittest.TestCase):
    def test_odmiana_presente(self):
        for v, formy in [
            ("parlare", "parlo parli parla parliamo parlate parlano"),
            ("vendere", "vendo vendi vende vendiamo vendete vendono"),
            ("dormire", "dormo dormi dorme dormiamo dormite dormono"),
            ("capire", "capisco capisci capisce capiamo capite capiscono"),
            ("cercare", "cerco cerchi cerca cerchiamo cercate cercano"),
            ("pagare", "pago paghi paga paghiamo pagate pagano"),
            ("mangiare", "mangio mangi mangia mangiamo mangiate mangiano"),
            ("studiare", "studio studi studia studiamo studiate studiano"),
            ("vincere", "vinco vinci vince vinciamo vincete vincono"),
            ("fare", "faccio fai fa facciamo fate fanno"),
            ("andare", "vado vai va andiamo andate vanno"),
        ]:
            o = fraza("libro") if v in ("cercare", "pagare", "mangiare", "studiare", "vendere",
                                        "capire", "vincere", "fare") else None
            wynik = []
            for liczba in ("poj", "mn"):
                for os in (1, 2, 3):
                    z = zdanie(zaimek(os, liczba, opusc=True), v, o)
                    wynik.append(z.split()[0].lower().rstrip("."))
            self.assertEqual(" ".join(wynik), formy)

    def test_czasy(self):
        io, noi, lei = zaimek(1), zaimek(1, "mn"), zaimek(3, rodzaj="f")
        vino = fraza("vino")
        for s, v, o, czas, oczekiwane in [
            (io, "mangiare", vino, "futuro", "Io mangerò il vino."),
            (io, "cercare", vino, "futuro", "Io cercherò il vino."),
            (io, "studiare", vino, "futuro", "Io studierò il vino."),
            (io, "pagare", vino, "condizionale", "Io pagherei il vino."),
            (noi, "bere", vino, "futuro", "Noi berremo il vino."),
            (noi, "vedere", vino, "condizionale", "Noi vedremmo il vino."),
            (lei, "venire", None, "futuro", "Lei verrà."),
            (lei, "andare", None, "condizionale", "Lei andrebbe."),
            (lei, "fare", vino, "imperfetto", "Lei faceva il vino."),
            (noi, "dire", vino, "imperfetto", "Noi dicevamo il vino."),
            (lei, "dormire", None, "imperfetto", "Lei dormiva."),
            (io, "bere", vino, "imperfetto", "Io bevevo il vino."),
            (lei, "uscire", None, "presente", "Lei esce."),
        ]:
            self.assertEqual(zdanie(s, v, o, czas), oczekiwane)

    def test_passato(self):
        lei, lui, noi = zaimek(3, rodzaj="f"), zaimek(3), zaimek(1, "mn", "f")
        for s, v, o, oczekiwane in [
            (zaimek(1), "mangiare", fraza("mela"), "Io ho mangiato la mela."),
            (lei, "mangiare", fraza("mela"), "Lei ha mangiato la mela."),
            (lei, "arrivare", None, "Lei è arrivata."),
            (lui, "arrivare", None, "Lui è arrivato."),
            (noi, "partire", None, "Noi siamo partite."),
            (fraza("ragazzo", liczba="mn"), "tornare", None, "I ragazzi sono tornati."),
            (lei, "dormire", None, "Lei ha dormito."),
            (lui, "scrivere", fraza("lettera"), "Lui ha scritto la lettera."),
            (lui, "vedere", fraza("cane"), "Lui ha visto il cane."),
            (lei, "lavarsi", None, "Lei si è lavata."),
            (zaimek(1), "alzarsi", None, "Io mi sono alzato."),
            (zaimek(3, "mn", "f"), "vestirsi", None, "Loro si sono vestite."),
            (fraza("donna"), "nascere", None, "La donna è nata."),
        ]:
            self.assertEqual(zdanie(s, v, o, "passato"), oczekiwane)

    def test_zwrotne(self):
        for s, v, oczekiwane in [
            (zaimek(1), "lavarsi", "Io mi lavo."),
            (zaimek(2), "svegliarsi", "Tu ti svegli."),
            (zaimek(1, "mn"), "sedersi", "Noi ci sediamo."),
            (zaimek(3), "sedersi", "Lui si siede."),
            (zaimek(2, "mn"), "divertirsi", "Voi vi divertite."),
            (zaimek(3, "mn"), "annoiarsi", "Loro si annoiano."),
        ]:
            self.assertEqual(zdanie(s, v), oczekiwane)


class FormyZdania(unittest.TestCase):
    def test_przeczenie_i_pytanie(self):
        s = fraza("ragazzo")
        o = fraza("mela")
        self.assertEqual(zdanie(s, "mangiare", o, forma="przeczaca"), "Il ragazzo non mangia la mela.")
        self.assertEqual(zdanie(s, "mangiare", o, forma="pytajaca"), "Il ragazzo mangia la mela?")
        self.assertEqual(zdanie(s, "mangiare", o, "passato", "przeczaca"), "Il ragazzo non ha mangiato la mela.")
        self.assertEqual(zdanie(zaimek(1), "lavarsi", forma="przeczaca"), "Io non mi lavo.")

    def test_opuszczony_zaimek(self):
        self.assertEqual(zdanie(zaimek(1, opusc=True), "mangiare", fraza("mela")), "Mangio la mela.")
        self.assertEqual(zdanie(zaimek(3, rodzaj="f", opusc=True), "arrivare", None, "passato"), "È arrivata.")

    def test_rozkazy(self):
        tu, noi, voi = zaimek(2), zaimek(1, "mn"), zaimek(2, "mn")
        mela, la = fraza("mela"), zaimek(3, rodzaj="f")
        for s, v, o, przecz, oczekiwane in [
            (tu, "mangiare", mela, False, "Mangia la mela!"),
            (tu, "leggere", fraza("libro"), False, "Leggi il libro!"),
            (tu, "dormire", None, False, "Dormi!"),
            (tu, "capire", mela, False, "Capisci la mela!"),
            (noi, "mangiare", mela, False, "Mangiamo la mela!"),
            (voi, "mangiare", mela, False, "Mangiate la mela!"),
            (tu, "mangiare", la, False, "Mangiala!"),
            (voi, "mangiare", la, False, "Mangiatela!"),
            (noi, "mangiare", la, False, "Mangiamola!"),
            (tu, "fare", fraza("pizza"), False, "Fa' la pizza!"),
            (tu, "fare", zaimek(3), False, "Fallo!"),
            (tu, "dire", zaimek(3, rodzaj="f"), False, "Dilla!"),
            (tu, "vedere", zaimek(1), False, "Vedimi!"),
            (tu, "andare", None, False, "Va'!"),
            (tu, "venire", None, False, "Vieni!"),
            (tu, "avere", mela, False, "Abbi la mela!"),
            (voi, "sapere", mela, False, "Sappiate la mela!"),
            (tu, "lavarsi", None, False, "Lavati!"),
            (noi, "alzarsi", None, False, "Alziamoci!"),
            (voi, "alzarsi", None, False, "Alzatevi!"),
            (tu, "sedersi", None, False, "Siediti!"),
            (tu, "mangiare", mela, True, "Non mangiare la mela!"),
            (tu, "mangiare", la, True, "Non mangiarla!"),
            (tu, "lavarsi", None, True, "Non lavarti!"),
            (voi, "mangiare", mela, True, "Non mangiate la mela!"),
            (tu, "bere", zaimek(3), True, "Non berlo!"),
        ]:
            self.assertEqual(zdanie(s, v, o, forma="rozkazujaca", przeczenie=przecz), oczekiwane)

    def test_rozkaz_wymaga_zaimka(self):
        with self.assertRaises(ValueError):
            zdanie(fraza("ragazzo"), "dormire", forma="rozkazujaca")
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "dormire", forma="rozkazujaca")


class DopelnienieZaimek(unittest.TestCase):
    def test_klityki(self):
        io, lui = zaimek(1), zaimek(3)
        for s, o, oczekiwane in [
            (lui, zaimek(1), "Lui mi vede."), (io, zaimek(2), "Io ti vedo."),
            (io, zaimek(3), "Io lo vedo."), (io, zaimek(3, rodzaj="f"), "Io la vedo."),
            (io, zaimek(3, "mn"), "Io li vedo."), (io, zaimek(3, "mn", "f"), "Io le vedo."),
            (lui, zaimek(1, "mn"), "Lui ci vede."), (lui, zaimek(2, "mn"), "Lui vi vede."),
        ]:
            self.assertEqual(zdanie(s, "vedere", o), oczekiwane)

    def test_elizja_i_zgoda(self):
        io = zaimek(1)
        la, lo = zaimek(3, rodzaj="f"), zaimek(3)
        for v, o, czas, forma, oczekiwane in [
            ("amare", la, "presente", "twierdzaca", "Io l'amo."),
            ("vedere", la, "passato", "twierdzaca", "Io l'ho vista."),
            ("vedere", lo, "passato", "twierdzaca", "Io l'ho visto."),
            ("vedere", zaimek(3, "mn"), "passato", "twierdzaca", "Io li ho visti."),
            ("vedere", zaimek(3, "mn", "f"), "passato", "twierdzaca", "Io le ho viste."),
            ("mangiare", la, "passato", "przeczaca", "Io non l'ho mangiata."),
            ("vedere", zaimek(2), "passato", "twierdzaca", "Io ti ho visto."),
            ("vedere", lo, "futuro", "przeczaca", "Io non lo vedrò."),
        ]:
            self.assertEqual(zdanie(io, v, o, czas, forma), oczekiwane)

    def test_ta_sama_osoba(self):
        self.assertEqual(zdanie(zaimek(1), "vedere", zaimek(1)), "Io mi vedo.")
        self.assertEqual(zdanie(zaimek(1, rodzaj="f"), "vedere", zaimek(1), "passato"), "Io mi sono vista.")


class Calosc(unittest.TestCase):
    def test_kazde_slowo_generuje_zdanie(self):
        d = slownik()
        tu = zaimek(2)
        for c in d["czasowniki"]:
            o = fraza("libro") if c["typ"] == "p" else None
            for czas in ("presente", "passato", "imperfetto", "futuro", "condizionale"):
                for forma in ("twierdzaca", "przeczaca", "pytajaca"):
                    self.assertTrue(zdanie(tu, c["slowo"], o, czas, forma))
            self.assertTrue(zdanie(tu, c["slowo"], o, forma="rozkazujaca"))
        for r in d["rzeczowniki"]:
            for liczba in ("poj", "mn"):
                for okr in ("okreslony", "nieokreslony"):
                    self.assertTrue(zdanie(fraza(r["slowo"], okr, liczba), "dormire"))

    def test_drzewo_zawiera_slowa(self):
        w = generuj({
            "podmiot": fraza("ragazzo", przymiotnik="alto"),
            "orzeczenie": dict(czasownik="mangiare", czas="passato", forma="twierdzaca"),
            "dopelnienie": fraza("mela"),
        })
        self.assertEqual(w["zdanie"], "Il ragazzo alto ha mangiato la mela.")
        self.assertEqual([c["rola"] for c in w["czesci"]], ["S", "V", "V", "O"])
        self.assertEqual(w["drzewo"]["dzieci"][1]["etykieta"], "VP")


if __name__ == "__main__":
    unittest.main()
