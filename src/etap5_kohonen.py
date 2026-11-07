"""Etap 5, krok 2: sieć Kohonena klasyfikująca rzeczowniki według kolokacji VO.

Zgodnie z wytycznymi:
- 50 neuronów liniowych: sygnał neuronu to iloczyn skalarny wag i wektora wejściowego,
- neuron zwycięski to ten z największym sygnałem i tylko jego uczymy (zwycięzca bierze wszystko),
- wagi losujemy z przedziału [0, 1] i normalizujemy (długość wektora wag = 1),
- wektory wejściowe (liczby wystąpień kolokacji VO) też normalizujemy do długości 1,
- uczymy przez 10 000 epok (epoka = jedno przejście przez 1000 rzeczowników w losowej kolejności).

Reguła uczenia zwycięzcy: w <- w + eta * (x - w), potem ponowna normalizacja w.
Współczynnik uczenia eta maleje wykładniczo od 0,1 do 0,001.

Wynik: report/etap5/klastry.md, przypisania.tsv, neurony.png.

python src/etap5_kohonen.py
"""
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

MACIERZ = Path("data/etap5/macierz_vo.tsv")
RAPORT = Path("report/etap5")
NEURONOW = 50
EPOKI = 10_000
ETA_START, ETA_KONIEC = 0.1, 0.001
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


def normalizuj(m):
    return m / np.linalg.norm(m, axis=-1, keepdims=True)


class SiecKohonena:
    def __init__(self, neuronow, wymiar, rng):
        self.rng = rng
        self.wagi = normalizuj(rng.uniform(0, 1, size=(neuronow, wymiar)))
        self.wagi_poczatkowe = self.wagi.copy()
        self.wygrane = np.zeros(neuronow, dtype=int)

    def sygnaly(self, x):
        # Neurony liniowe: sygnał = suma wag razy wejścia.
        return self.wagi @ x

    def zwyciezca(self, x):
        return int(np.argmax(self.sygnaly(x)))

    def ucz(self, dane, epoki):
        kroki = epoki * len(dane)
        t = 0
        for epoka in range(epoki):
            for i in self.rng.permutation(len(dane)):
                eta = ETA_START * (ETA_KONIEC / ETA_START) ** (t / kroki)
                x = dane[i]
                z = self.zwyciezca(x)
                self.wagi[z] += eta * (x - self.wagi[z])
                self.wagi[z] /= np.linalg.norm(self.wagi[z])
                self.wygrane[z] += 1
                t += 1
            if (epoka + 1) % 1000 == 0:
                print(f"epoka {epoka + 1}, średni sygnał zwycięzcy: {self.sredni_sygnal(dane):.4f}")

    def sredni_sygnal(self, dane):
        return float(np.mean(np.max(dane @ self.wagi.T, axis=1)))


def rysuj(rozmiary, wygrane, plik):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(14, 7), sharex=True)
    n = np.arange(len(rozmiary))
    a1.bar(n, rozmiary, color="tab:blue")
    a1.set_ylabel("rzeczowników w klastrze")
    a1.set_title("Sieć Kohonena (50 neuronów liniowych, uczony tylko zwycięzca)")
    a2.bar(n, wygrane, color="tab:orange")
    a2.set_yscale("symlog")
    a2.set_ylabel("wygrane w czasie uczenia")
    a2.set_xlabel("neuron")
    a2.set_xticks(n)
    a2.tick_params(axis="x", labelsize=7)
    fig.savefig(plik, dpi=110, bbox_inches="tight")
    plt.close(fig)


def main():
    rzeczowniki, czasowniki, liczby = wczytaj()
    dane = normalizuj(liczby)
    rng = np.random.default_rng(ZIARNO)
    siec = SiecKohonena(NEURONOW, dane.shape[1], rng)
    sygnal_przed = siec.sredni_sygnal(dane)
    siec.ucz(dane, EPOKI)

    przypisane = {n: [] for n in range(NEURONOW)}
    for slowo, x in zip(rzeczowniki, dane):
        s = siec.sygnaly(x)
        z = int(np.argmax(s))
        przypisane[z].append((slowo, float(s[z])))
    for n in przypisane:
        przypisane[n].sort(key=lambda p: -p[1])
    rozmiary = [len(przypisane[n]) for n in range(NEURONOW)]
    nigdy = [n for n in range(NEURONOW) if siec.wygrane[n] == 0]
    puste = [n for n in range(NEURONOW) if rozmiary[n] == 0]

    RAPORT.mkdir(parents=True, exist_ok=True)
    rysuj(rozmiary, siec.wygrane, RAPORT / "neurony.png")
    with open(RAPORT / "przypisania.tsv", "w", encoding="utf-8") as f:
        f.write("rzeczownik\tneuron\tsygnal\n")
        for n in range(NEURONOW):
            for slowo, s in przypisane[n]:
                f.write(f"{slowo}\t{n}\t{s:.4f}\n")

    linie = [
        "# Etap 5: klastry sieci Kohonena",
        "",
        "Plik generuje `src/etap5_kohonen.py`, nie edytować ręcznie. Analiza: `analiza.md`.",
        "",
        f"- Rzeczowników: {len(rzeczowniki)}, czasowników (składowych wektora): {len(czasowniki)}",
        f"- Neuronów liniowych: {NEURONOW}, epok: {EPOKI}, kroków uczenia: {EPOKI * len(rzeczowniki)}, ziarno: {ZIARNO}",
        f"- Współczynnik uczenia: od {ETA_START} do {ETA_KONIEC}",
        f"- Średni sygnał zwycięzcy (podobieństwo rzeczownika do wag): przed uczeniem {sygnal_przed:.3f}, "
        f"po uczeniu {siec.sredni_sygnal(dane):.3f}",
        f"- Neurony, które ani razu nie wygrały (wagi bez zmian od losowania): {len(nigdy)}"
        + (f" ({', '.join(f'#{n}' for n in nigdy)})" if nigdy else ""),
        f"- Neurony bez rzeczownika po uczeniu: {len(puste)}",
        f"- Neurony z rzeczownikami: {NEURONOW - len(puste)}",
        "",
        "Dla każdego neuronu: czasowniki o największej wadze i rzeczowniki, dla których jest"
        " zwycięzcą (od największego sygnału).",
        "",
    ]
    for n in sorted(range(NEURONOW), key=lambda n: -rozmiary[n]):
        if not przypisane[n]:
            continue
        top = np.argsort(-siec.wagi[n])[:6]
        linie += [
            f"## Neuron #{n}: {rozmiary[n]} rzeczowników (wygrane w uczeniu: {siec.wygrane[n]})",
            "",
            "Czasowniki: " + ", ".join(f"{czasowniki[i]} ({siec.wagi[n][i]:.2f})" for i in top),
            "",
            "Rzeczowniki: " + ", ".join(w for w, _ in przypisane[n]),
            "",
        ]
    linie += ["## Neurony bez rzeczowników", "",
              ", ".join(f"#{n} (wygrane: {siec.wygrane[n]})" for n in puste) or "brak", ""]
    (RAPORT / "klastry.md").write_text("\n".join(linie), encoding="utf-8")
    print(f"Puste: {len(puste)}, nigdy nie wygrały: {len(nigdy)}, rozmiary: {sorted(rozmiary, reverse=True)}")


if __name__ == "__main__":
    main()
