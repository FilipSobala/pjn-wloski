"""Testy generatora: python src/etap4_test.py (z głównego folderu repo)."""
import unittest

from etap4_gramatyka import ZLOZONE, generuj, mnoga_rzeczownika, slownik
from etap4_slownik import CZASOWNIKI, PRZYMIOTNIKI, RZECZOWNIKI


def fraza(rzeczownik, okreslnik="okreslony", liczba="poj", przymiotnik="", pozycja="po", **reszta):
    return dict(typ="fraza", rzeczownik=rzeczownik, okreslnik=okreslnik, liczba=liczba,
                przymiotnik=przymiotnik, pozycja=pozycja, **reszta)


def zaimek(osoba, liczba="poj", rodzaj="m", opusc=False):
    return dict(typ="zaimek", osoba=osoba, liczba=liczba, rodzaj=rodzaj, opusc=opusc)


def zdanie(s, v, o=None, czas="presente", forma="twierdzaca", przeczenie=False, strona="czynna"):
    return generuj({
        "podmiot": s, "dopelnienie": o,
        "orzeczenie": dict(czasownik=v, czas=czas, forma=forma, przeczenie=przeczenie, strona=strona),
    })["zdanie"]


def odmiana(v, czas, o=None):
    # Sześć form (io ... loro) z opuszczonym zaimkiem, bez partykuły i znaku.
    formy = []
    for liczba in ("poj", "mn"):
        for os in (1, 2, 3):
            slowa = zdanie(zaimek(os, liczba, opusc=True), v, o, czas).rstrip(".!").split()
            formy.append(slowa[1 if czas.startswith("cong") else 0].lower())
    return " ".join(formy)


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

    def test_rozkaz_grzecznosciowy(self):
        # Lei = os. 3 l.poj., Loro = os. 3 l.mn.: congiuntivo presente, klityka przed czasownikiem.
        lei, lei_f, loro = zaimek(3), zaimek(3, rodzaj="f"), zaimek(3, "mn")
        mela, la, lo = fraza("mela"), zaimek(3, rodzaj="f"), zaimek(3)
        for s, v, o, przecz, oczekiwane in [
            (lei, "mangiare", mela, False, "Mangi la mela!"),
            (loro, "mangiare", mela, False, "Mangino la mela!"),
            (lei_f, "mangiare", la, False, "La mangi!"),
            (lei, "mangiare", la, True, "Non la mangi!"),
            (lei, "mangiare", mela, True, "Non mangi la mela!"),
            (loro, "mangiare", la, True, "Non la mangino!"),
            (lei, "fare", lo, False, "Lo faccia!"),
            (lei, "sedersi", None, False, "Si sieda!"),
            (loro, "alzarsi", None, False, "Si alzino!"),
            (lei, "sedersi", None, True, "Non si sieda!"),
            (lei, "amare", la, False, "L'ami!"),
            (lei, "dire", zaimek(1), False, "Mi dica!"),
            (lei, "andare", None, False, "Vada!"),
            (loro, "venire", None, False, "Vengano!"),
            (lei, "cercare", fraza("libro"), False, "Cerchi il libro!"),
            (lei, "capire", mela, False, "Capisca la mela!"),
            (lei, "avere", mela, False, "Abbia la mela!"),
            (lei, "sapere", mela, False, "Sappia la mela!"),
            (loro, "dare", mela, False, "Diano la mela!"),
            (lei, "uscire", None, False, "Esca!"),
            (lei, "bere", lo, False, "Lo beva!"),
        ]:
            self.assertEqual(zdanie(s, v, o, forma="rozkazujaca", przeczenie=przecz), oczekiwane)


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


class NoweCzasy(unittest.TestCase):
    def test_passato_remoto(self):
        libro = fraza("libro")
        for v, o, formy in [
            ("mangiare", libro, "mangiai mangiasti mangiò mangiammo mangiaste mangiarono"),
            ("vendere", libro, "vendei vendesti vendé vendemmo vendeste venderono"),
            ("dormire", None, "dormii dormisti dormì dormimmo dormiste dormirono"),
            ("leggere", libro, "lessi leggesti lesse leggemmo leggeste lessero"),
            ("fare", libro, "feci facesti fece facemmo faceste fecero"),
            ("dire", libro, "dissi dicesti disse dicemmo diceste dissero"),
            ("avere", libro, "ebbi avesti ebbe avemmo aveste ebbero"),
            ("dare", libro, "diedi desti diede demmo deste diedero"),
            ("venire", None, "venni venisti venne venimmo veniste vennero"),
            ("vedere", libro, "vidi vedesti vide vedemmo vedeste videro"),
            ("nascere", None, "nacqui nascesti nacque nascemmo nasceste nacquero"),
        ]:
            self.assertEqual(odmiana(v, "remoto", o), formy)

    def test_congiuntivo(self):
        libro = fraza("libro")
        for v, czas, o, formy in [
            ("mangiare", "cong_presente", libro, "mangi mangi mangi mangiamo mangiate mangino"),
            ("cercare", "cong_presente", libro, "cerchi cerchi cerchi cerchiamo cerchiate cerchino"),
            ("leggere", "cong_presente", libro, "legga legga legga leggiamo leggiate leggano"),
            ("capire", "cong_presente", libro, "capisca capisca capisca capiamo capiate capiscano"),
            ("fare", "cong_presente", libro, "faccia faccia faccia facciamo facciate facciano"),
            ("andare", "cong_presente", None, "vada vada vada andiamo andiate vadano"),
            ("avere", "cong_presente", libro, "abbia abbia abbia abbiamo abbiate abbiano"),
            ("mangiare", "cong_imperfetto", libro,
             "mangiassi mangiassi mangiasse mangiassimo mangiaste mangiassero"),
            ("fare", "cong_imperfetto", libro, "facessi facessi facesse facessimo faceste facessero"),
            ("dare", "cong_imperfetto", libro, "dessi dessi desse dessimo deste dessero"),
        ]:
            self.assertEqual(odmiana(v, czas, o), formy)

    def test_czasy_zlozone(self):
        s, o, ja = fraza("ragazzo"), fraza("mela"), zaimek(1, rodzaj="f")
        for czas, czynna, nieprzechodni in [
            ("trapassato", "Il ragazzo aveva mangiato la mela.", "Io ero arrivata."),
            ("trapassato_remoto", "Il ragazzo ebbe mangiato la mela.", "Io fui arrivata."),
            ("futuro_anteriore", "Il ragazzo avrà mangiato la mela.", "Io sarò arrivata."),
            ("condizionale_passato", "Il ragazzo avrebbe mangiato la mela.", "Io sarei arrivata."),
            ("cong_passato", "Che il ragazzo abbia mangiato la mela!", "Che io sia arrivata!"),
            ("cong_trapassato", "Magari il ragazzo avesse mangiato la mela!", "Magari io fossi arrivata!"),
        ]:
            self.assertEqual(zdanie(s, "mangiare", o, czas), czynna)
            self.assertEqual(zdanie(ja, "arrivare", None, czas), nieprzechodni)

    def test_congiuntivo_formy(self):
        s, o = fraza("ragazzo"), fraza("mela")
        self.assertEqual(zdanie(s, "mangiare", o, "cong_presente"), "Che il ragazzo mangi la mela!")
        self.assertEqual(zdanie(s, "mangiare", o, "cong_presente", "przeczaca"), "Che il ragazzo non mangi la mela!")
        self.assertEqual(zdanie(s, "mangiare", o, "cong_imperfetto", "pytajaca"), "Magari il ragazzo mangiasse la mela?")
        self.assertEqual(zdanie(zaimek(3, rodzaj="f"), "lavarsi", None, "cong_presente"), "Che lei si lavi!")
        self.assertEqual(zdanie(zaimek(1), "vedere", zaimek(3, rodzaj="f"), "trapassato_remoto"), "Io l'ebbi vista.")


class StronaBierna(unittest.TestCase):
    def test_czasy(self):
        s, o = fraza("ragazzo"), fraza("mela")
        for czas, oczekiwane in [
            ("presente", "La mela è mangiata dal ragazzo."),
            ("passato", "La mela è stata mangiata dal ragazzo."),
            ("imperfetto", "La mela era mangiata dal ragazzo."),
            ("trapassato", "La mela era stata mangiata dal ragazzo."),
            ("remoto", "La mela fu mangiata dal ragazzo."),
            ("trapassato_remoto", "La mela fu stata mangiata dal ragazzo."),
            ("futuro", "La mela sarà mangiata dal ragazzo."),
            ("futuro_anteriore", "La mela sarà stata mangiata dal ragazzo."),
            ("condizionale", "La mela sarebbe mangiata dal ragazzo."),
            ("condizionale_passato", "La mela sarebbe stata mangiata dal ragazzo."),
            ("cong_presente", "Che la mela sia mangiata dal ragazzo!"),
            ("cong_passato", "Che la mela sia stata mangiata dal ragazzo!"),
            ("cong_imperfetto", "Magari la mela fosse mangiata dal ragazzo!"),
            ("cong_trapassato", "Magari la mela fosse stata mangiata dal ragazzo!"),
        ]:
            self.assertEqual(zdanie(s, "mangiare", o, czas, strona="bierna"), oczekiwane)

    def test_sprawca_i_zgoda(self):
        for s, v, o, czas, forma, oczekiwane in [
            (fraza("zio"), "vedere", fraza("libro", liczba="mn"), "presente", "twierdzaca", "I libri sono visti dallo zio."),
            (fraza("uomo"), "leggere", fraza("lettera"), "presente", "twierdzaca", "La lettera è letta dall'uomo."),
            (fraza("donna", liczba="mn"), "scrivere", fraza("lettera", liczba="mn"), "passato", "twierdzaca",
             "Le lettere sono state scritte dalle donne."),
            (fraza("amico", "nieokreslony"), "vedere", fraza("donna", "wskazujacy", wskazujacy="quello"),
             "remoto", "twierdzaca", "Quella donna fu vista da un amico."),
            (zaimek(1), "vedere", zaimek(3, "mn", "f"), "presente", "twierdzaca", "Loro sono viste da me."),
            (zaimek(2), "amare", fraza("madre", "dzierzawczy", wlasciciel="io"), "presente", "twierdzaca",
             "Mia madre è amata da te."),
            (fraza("uomo", liczba="mn"), "vedere", zaimek(2, rodzaj="f"), "passato", "przeczaca",
             "Tu non sei stata vista dagli uomini."),
            (zaimek(1, opusc=True), "leggere", fraza("lettera"), "futuro", "pytajaca", "La lettera sarà letta?"),
        ]:
            self.assertEqual(zdanie(s, v, o, czas, forma, strona="bierna"), oczekiwane)

    def test_rozkaz(self):
        self.assertEqual(zdanie(fraza("studente"), "amare", zaimek(2), forma="rozkazujaca", strona="bierna"),
                         "Sii amato dallo studente!")
        self.assertEqual(zdanie(zaimek(1), "amare", zaimek(2, "mn"), forma="rozkazujaca", przeczenie=True,
                                strona="bierna"), "Non siate amati da me!")
        self.assertEqual(zdanie(zaimek(1), "amare", zaimek(2), forma="rozkazujaca", przeczenie=True,
                                strona="bierna"), "Non essere amato da me!")
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "amare", fraza("mela"), forma="rozkazujaca", strona="bierna")

    def test_rozkaz_grzecznosciowy(self):
        prof = fraza("professore")
        self.assertEqual(zdanie(prof, "amare", zaimek(3), forma="rozkazujaca", strona="bierna"),
                         "Sia amato dal professore!")
        self.assertEqual(zdanie(prof, "amare", zaimek(3, rodzaj="f"), forma="rozkazujaca", strona="bierna"),
                         "Sia amata dal professore!")
        self.assertEqual(zdanie(prof, "amare", zaimek(3, "mn"), forma="rozkazujaca", strona="bierna"),
                         "Siano amati dal professore!")
        self.assertEqual(zdanie(zaimek(1), "vedere", zaimek(3, "mn", "f"), forma="rozkazujaca",
                                przeczenie=True, strona="bierna"), "Non siano viste da me!")
        self.assertEqual(zdanie(zaimek(1, opusc=True), "amare", zaimek(3), forma="rozkazujaca",
                                strona="bierna"), "Sia amato!")

    def test_tylko_przechodnie(self):
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "dormire", strona="bierna")
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "lavarsi", strona="bierna")

    def test_drzewo(self):
        w = generuj({
            "podmiot": fraza("ragazzo"), "dopelnienie": fraza("mela"),
            "orzeczenie": dict(czasownik="mangiare", czas="passato", strona="bierna"),
        })
        self.assertEqual([c["rola"] for c in w["czesci"]], ["O", "V", "V", "V", "S"])
        self.assertEqual(w["drzewo"]["dzieci"][1]["dzieci"][-1]["etykieta"], "PP")


class StronaBiernaVenire(unittest.TestCase):
    def test_czasy_proste(self):
        s, o = fraza("ragazzo"), fraza("mela")
        for czas, oczekiwane in [
            ("presente", "La mela viene mangiata dal ragazzo."),
            ("imperfetto", "La mela veniva mangiata dal ragazzo."),
            ("remoto", "La mela venne mangiata dal ragazzo."),
            ("futuro", "La mela verrà mangiata dal ragazzo."),
            ("condizionale", "La mela verrebbe mangiata dal ragazzo."),
            ("cong_presente", "Che la mela venga mangiata dal ragazzo!"),
            ("cong_imperfetto", "Magari la mela venisse mangiata dal ragazzo!"),
        ]:
            self.assertEqual(zdanie(s, "mangiare", o, czas, strona="bierna_venire"), oczekiwane)

    def test_zgoda_i_formy(self):
        for s, v, o, czas, forma, oczekiwane in [
            (fraza("zio"), "vedere", fraza("libro", liczba="mn"), "presente", "twierdzaca",
             "I libri vengono visti dallo zio."),
            (fraza("donna", liczba="mn"), "scrivere", fraza("lettera", liczba="mn"), "remoto", "twierdzaca",
             "Le lettere vennero scritte dalle donne."),
            (fraza("uomo"), "leggere", fraza("lettera"), "futuro", "przeczaca",
             "La lettera non verrà letta dall'uomo."),
            (zaimek(2), "vedere", zaimek(1, "mn", "f"), "presente", "twierdzaca", "Noi veniamo viste da te."),
            (zaimek(1, opusc=True), "leggere", fraza("lettera"), "presente", "pytajaca", "La lettera viene letta?"),
        ]:
            self.assertEqual(zdanie(s, v, o, czas, forma, strona="bierna_venire"), oczekiwane)

    def test_czasy_zlozone_to_blad(self):
        for czas in ("passato", "trapassato", "trapassato_remoto", "futuro_anteriore",
                     "condizionale_passato", "cong_passato", "cong_trapassato"):
            with self.assertRaises(ValueError) as blad:
                zdanie(fraza("ragazzo"), "mangiare", fraza("mela"), czas, strona="bierna_venire")
            self.assertIn("essere", str(blad.exception))

    def test_bez_rozkazu_i_tylko_przechodnie(self):
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "amare", zaimek(2), forma="rozkazujaca", strona="bierna_venire")
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "dormire", strona="bierna_venire")

    def test_strona_w_wyniku(self):
        w = generuj({
            "podmiot": fraza("ragazzo"), "dopelnienie": fraza("mela"),
            "orzeczenie": dict(czasownik="mangiare", czas="presente", strona="bierna_venire"),
        })
        self.assertEqual(w["strona"], "bierna_venire")
        self.assertEqual([c["rola"] for c in w["czesci"]], ["O", "V", "V", "S"])
        self.assertIn("bierna_venire", slownik()["strony"])
        with self.assertRaises(ValueError):
            zdanie(zaimek(1), "mangiare", fraza("mela"), strona="nieznana")


class Calosc(unittest.TestCase):
    def test_kazde_slowo_generuje_zdanie(self):
        d = slownik()
        tu = zaimek(2)
        for c in d["czasowniki"]:
            o = fraza("libro") if c["typ"] == "p" else None
            for czas in d["czasy"]:
                for forma in ("twierdzaca", "przeczaca", "pytajaca"):
                    self.assertTrue(zdanie(tu, c["slowo"], o, czas, forma))
                    if c["typ"] == "p":
                        self.assertTrue(zdanie(tu, c["slowo"], o, czas, forma, strona="bierna"))
                        if czas not in ZLOZONE:
                            self.assertTrue(zdanie(tu, c["slowo"], o, czas, forma, strona="bierna_venire"))
            for s in (tu, zaimek(1, "mn"), zaimek(2, "mn"), zaimek(3), zaimek(3, "mn")):
                for zakaz in (False, True):
                    self.assertTrue(zdanie(s, c["slowo"], o, forma="rozkazujaca", przeczenie=zakaz))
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
