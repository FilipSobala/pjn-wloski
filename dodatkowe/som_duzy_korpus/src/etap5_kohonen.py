"""Etap 5, krok 3: sieć Kohonena (SOM) grupująca rzeczowniki według par VO.

Wejście: dodatkowe/som_duzy_korpus/data/macierz_vo.tsv (1000 rzeczowników x 100 czasowników, liczba par VO).
Sieć: 50 neuronów na siatce 5 x 10, sąsiedztwo gaussowskie, uczenie online.

Przygotowanie wektorów: log(1 + liczba), potem normalizacja do długości 1. Bez tego
częste rzeczowniki (casa, mano) miałyby długie wektory i sieć grupowałaby je według
częstości, a nie według tego, z jakimi czasownikami występują.

Wynik: dodatkowe/som_duzy_korpus/report/klastry.md, przypisania.tsv, mapa.png, umatrix.png.

python dodatkowe/som_duzy_korpus/src/etap5_kohonen.py
"""
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

MACIERZ = Path("dodatkowe/som_duzy_korpus/data/macierz_vo.tsv")
RAPORT = Path("dodatkowe/som_duzy_korpus/report")
WIERSZE, KOLUMNY = 5, 10  # 50 neuronów
EPOKI = 200
ZIARNO = 2026


def wczytaj():
    linie = MACIERZ.read_text(encoding="utf-8").splitlines()
    czasowniki = linie[0].split("\t")[1:]
    rzeczowniki, liczby = [], []
    for linia in linie[1:]:
        pola = linia.split("\t")
        rzeczowniki.append(pola[0])
        liczby.append([int(x) for x in pola[1:]])
    return rzeczowniki, czasowniki, np.array(liczby, dtype=float)


def przygotuj(liczby):
    x = np.log1p(liczby)
    return x / np.linalg.norm(x, axis=1, keepdims=True)


class SiecKohonena:
    def __init__(self, wiersze, kolumny, wymiar, rng):
        self.rng = rng
        self.pozycje = np.array([(r, k) for r in range(wiersze) for k in range(kolumny)], dtype=float)
        self.wagi = rng.normal(size=(wiersze * kolumny, wymiar))
        self.wagi /= np.linalg.norm(self.wagi, axis=1, keepdims=True)

    def zwyciezca(self, x):
        # Neuron najbliższy wektorowi wejściowemu (BMU).
        return int(np.argmin(np.sum((self.wagi - x) ** 2, axis=1)))

    def ucz(self, dane, epoki, eta0=0.5, eta1=0.01, sigma0=4.0, sigma1=0.5):
        kroki = epoki * len(dane)
        t = 0
        for _ in range(epoki):
            for i in self.rng.permutation(len(dane)):
                postep = t / kroki
                eta = eta0 * (eta1 / eta0) ** postep
                sigma = sigma0 * (sigma1 / sigma0) ** postep
                x = dane[i]
                bmu = self.zwyciezca(x)
                odl2 = np.sum((self.pozycje - self.pozycje[bmu]) ** 2, axis=1)
                h = np.exp(-odl2 / (2 * sigma ** 2))
                self.wagi += eta * h[:, None] * (x - self.wagi)
                t += 1

    def blad_kwantyzacji(self, dane):
        return float(np.mean([np.linalg.norm(x - self.wagi[self.zwyciezca(x)]) for x in dane]))

    def blad_topograficzny(self, dane):
        # Odsetek wektorów, dla których dwa najbliższe neurony nie sąsiadują na siatce.
        bledy = 0
        for x in dane:
            dwa = np.argsort(np.sum((self.wagi - x) ** 2, axis=1))[:2]
            if np.max(np.abs(self.pozycje[dwa[0]] - self.pozycje[dwa[1]])) > 1:
                bledy += 1
        return bledy / len(dane)

    def umacierz(self, wiersze, kolumny):
        # Średnia odległość wag neuronu od wag sąsiadów: wysoka = granica klastrów.
        u = np.zeros((wiersze, kolumny))
        for n, (r, k) in enumerate(self.pozycje.astype(int)):
            sasiedzi = [m for m, (r2, k2) in enumerate(self.pozycje.astype(int))
                        if abs(r - r2) + abs(k - k2) == 1]
            u[r, k] = np.mean([np.linalg.norm(self.wagi[n] - self.wagi[m]) for m in sasiedzi])
        return u


def rysuj_mape(przypisane, wiersze, kolumny, plik):
    fig, ax = plt.subplots(figsize=(18, 9))
    liczby = np.array([len(przypisane[n]) for n in range(wiersze * kolumny)]).reshape(wiersze, kolumny)
    ax.imshow(liczby, cmap="Blues", vmin=0, vmax=max(1, liczby.max()) * 1.6)
    for n in range(wiersze * kolumny):
        r, k = divmod(n, kolumny)
        slowa = [w for w, _ in przypisane[n][:4]]
        opis = f"#{n} ({len(przypisane[n])})\n" + ("\n".join(slowa) if slowa else "— pusty —")
        ax.text(k, r, opis, ha="center", va="center", fontsize=8)
    ax.set_xticks(range(kolumny))
    ax.set_yticks(range(wiersze))
    ax.set_title("Sieć Kohonena 5 x 10: liczba rzeczowników w neuronie i najbliższe rzeczowniki")
    fig.savefig(plik, dpi=110, bbox_inches="tight")
    plt.close(fig)


def rysuj_umacierz(u, plik):
    fig, ax = plt.subplots(figsize=(10, 5))
    obraz = ax.imshow(u, cmap="viridis")
    fig.colorbar(obraz, ax=ax, label="średnia odległość od sąsiadów")
    ax.set_title("U-macierz: jasne pola to granice między klastrami")
    fig.savefig(plik, dpi=110, bbox_inches="tight")
    plt.close(fig)


def stabilnosc(dane, ziarna=(1, 2, 3, 4, 5)):
    # Te same dane, inne losowanie wag początkowych i kolejności: ile neuronów zostaje pustych.
    wyniki = []
    for z in ziarna:
        s = SiecKohonena(WIERSZE, KOLUMNY, dane.shape[1], np.random.default_rng(z))
        s.ucz(dane, EPOKI)
        zwyciezcy = {s.zwyciezca(x) for x in dane}
        wyniki.append((z, WIERSZE * KOLUMNY - len(zwyciezcy), s.blad_kwantyzacji(dane)))
    return wyniki


def main():
    rzeczowniki, czasowniki, liczby = wczytaj()
    dane = przygotuj(liczby)
    rng = np.random.default_rng(ZIARNO)
    siec = SiecKohonena(WIERSZE, KOLUMNY, dane.shape[1], rng)
    blad_przed = siec.blad_kwantyzacji(dane)
    siec.ucz(dane, EPOKI)

    przypisane = {n: [] for n in range(WIERSZE * KOLUMNY)}
    for slowo, x in zip(rzeczowniki, dane):
        bmu = siec.zwyciezca(x)
        przypisane[bmu].append((slowo, float(np.linalg.norm(x - siec.wagi[bmu]))))
    for n in przypisane:
        przypisane[n].sort(key=lambda p: p[1])
    puste = [n for n in przypisane if not przypisane[n]]

    RAPORT.mkdir(parents=True, exist_ok=True)
    rysuj_mape(przypisane, WIERSZE, KOLUMNY, RAPORT / "mapa.png")
    rysuj_umacierz(siec.umacierz(WIERSZE, KOLUMNY), RAPORT / "umatrix.png")
    with open(RAPORT / "przypisania.tsv", "w", encoding="utf-8") as f:
        f.write("rzeczownik\tneuron\twiersz\tkolumna\todleglosc\n")
        for n in przypisane:
            for slowo, d in przypisane[n]:
                f.write(f"{slowo}\t{n}\t{n // KOLUMNY}\t{n % KOLUMNY}\t{d:.4f}\n")

    linie = [
        "# Etap 5: klastry sieci Kohonena",
        "",
        "Plik generuje `dodatkowe/som_duzy_korpus/src/etap5_kohonen.py`, nie edytować ręcznie. Analiza: `analiza.md`.",
        "",
        f"- Rzeczowników: {len(rzeczowniki)}, czasowników (wymiar wektora): {len(czasowniki)}",
        f"- Neuronów: {WIERSZE * KOLUMNY} (siatka {WIERSZE} x {KOLUMNY}), epok: {EPOKI}, ziarno: {ZIARNO}",
        f"- Błąd kwantyzacji przed uczeniem: {blad_przed:.3f}, po uczeniu: {siec.blad_kwantyzacji(dane):.3f}",
        f"- Błąd topograficzny: {100 * siec.blad_topograficzny(dane):.1f}%",
        f"- Neurony bez żadnego rzeczownika: {len(puste)}" + (f" ({', '.join(f'#{n}' for n in puste)})" if puste else ""),
        "",
        "Dla każdego neuronu: czasowniki o największej wadze (co „lubi” neuron) i rzeczowniki,"
        " dla których jest zwycięzcą, od najbliższego.",
        "",
    ]
    linie += ["## Inne ziarna losowania", "",
              "| Ziarno | Puste neurony | Błąd kwantyzacji |", "|---|---|---|"]
    for z, puste_z, bq in stabilnosc(dane):
        linie.append(f"| {z} | {puste_z} | {bq:.3f} |")
    linie.append("")
    for n in range(WIERSZE * KOLUMNY):
        top = np.argsort(-siec.wagi[n])[:6]
        linie += [
            f"## Neuron #{n} (wiersz {n // KOLUMNY}, kolumna {n % KOLUMNY}): {len(przypisane[n])} rzeczowników",
            "",
            "Czasowniki: " + ", ".join(f"{czasowniki[i]} ({siec.wagi[n][i]:.2f})" for i in top),
            "",
            "Rzeczowniki: " + (", ".join(w for w, _ in przypisane[n]) if przypisane[n] else "brak"),
            "",
        ]
    (RAPORT / "klastry.md").write_text("\n".join(linie), encoding="utf-8")
    print(f"Pustych neuronów: {len(puste)}, rozmiary: {sorted(len(v) for v in przypisane.values())}")


if __name__ == "__main__":
    main()
