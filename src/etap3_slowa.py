"""Etap 3: częstość słów, prawo Zipfa, słowa na 90% tekstu i rdzeń języka.

Korpusy z etapu 2, dwa warianty apostrofu:
- apostrof_usuniety: l' -> l,
- bez_slow_z_apostrofem: słowa z apostrofem usunięte.

Rdzeń: graf, w którym dwa słowa są połączone, jeśli choć raz stoją obok siebie
w tekście. Rdzeń to 100 słów z największą liczbą różnych sąsiadów.
"""
import math
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

WARIANTY = ("apostrof_usuniety", "bez_slow_z_apostrofem")
ROZMIAR_RDZENIA = 100
PROG_POKRYCIA = 0.9


def dopasuj_zipfa(czestosci):
    # Prosta w skali log-log: log f = log C - s * log r.
    x = [math.log(r) for r in range(1, len(czestosci) + 1)]
    y = [math.log(f) for f in czestosci]
    sx, sy = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - sx) * (b - sy) for a, b in zip(x, y))
    sxx = sum((a - sx) ** 2 for a in x)
    nachylenie = sxy / sxx
    wyraz_wolny = sy - nachylenie * sx
    reszty = sum((b - (wyraz_wolny + nachylenie * a)) ** 2 for a, b in zip(x, y))
    r2 = 1 - reszty / sum((b - sy) ** 2 for b in y)
    return -nachylenie, math.exp(wyraz_wolny), r2


def ile_na_pokrycie(czestosci, prog):
    # Ile najczęstszych słów daje prog (np. 90%) wszystkich wystąpień.
    wszystkie = sum(czestosci)
    suma = 0
    for i, f in enumerate(czestosci, 1):
        suma += f
        if suma >= prog * wszystkie:
            return i


def zapisz_liste(ranking, n, wszystkie, plik):
    # Pełna lista słów, które razem dają PROG_POKRYCIA tekstu (ranga, słowo, liczba, pokrycie).
    linie = ["ranga\tslowo\tliczba\tpokrycie_narastajaco"]
    suma = 0
    for i, (w, f) in enumerate(ranking[:n], 1):
        suma += f
        linie.append(f"{i}\t{w}\t{f}\t{100 * suma / wszystkie:.2f}%")
    plik.write_text("\n".join(linie) + "\n", encoding="utf-8")


def sasiedzi(slowa):
    graf = defaultdict(set)
    for a, b in zip(slowa, slowa[1:]):
        if a != b:
            graf[a].add(b)
            graf[b].add(a)
    return graf


def wykres(czestosci, s, c, plik):
    rangi = range(1, len(czestosci) + 1)
    plt.figure(figsize=(7, 5))
    plt.loglog(rangi, czestosci, ".", markersize=2, label="korpus")
    plt.loglog(rangi, [c / r ** s for r in rangi], "r-", label=f"Zipf, s = {s:.2f}")
    plt.xlabel("ranga słowa")
    plt.ylabel("liczba wystąpień")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.savefig(plik, dpi=120, bbox_inches="tight")
    plt.close()


def analizuj(wariant):
    slowa = Path(f"data/etap2/{wariant}/korpus.txt").read_text(encoding="utf-8").split()
    licznik = Counter(slowa)
    ranking = licznik.most_common()
    czestosci = [f for _, f in ranking]

    s, c, r2 = dopasuj_zipfa(czestosci)
    n90 = ile_na_pokrycie(czestosci, PROG_POKRYCIA)

    graf = sasiedzi(slowa)
    rdzen = sorted(graf, key=lambda w: (-len(graf[w]), w))[:ROZMIAR_RDZENIA]
    zbior_rdzenia = set(rdzen)
    w_rdzeniu = sum(licznik[w] for w in rdzen)
    krawedzie = sum(len(v) for v in graf.values()) // 2

    folder = Path("report/etap3") / wariant
    folder.mkdir(parents=True, exist_ok=True)
    wykres(czestosci, s, c, folder / "zipf.png")
    zapisz_liste(ranking, n90, len(slowa), folder / "lista_90.tsv")

    linie = [
        f"# Etap 3: wyniki ({wariant})",
        "",
        f"- Słów w tekście: {len(slowa)}",
        f"- Różnych słów: {len(licznik)}",
        f"- Słowa występujące raz: {sum(1 for f in czestosci if f == 1)}",
        "",
        "## Najczęstsze słowa",
        "",
        "| Ranga | Słowo | Liczba | Procent | Ranga * liczba |",
        "|---|---|---|---|---|",
    ]
    for i, (w, f) in enumerate(ranking[:30], 1):
        linie.append(f"| {i} | {w} | {f} | {100 * f / len(slowa):.2f}% | {i * f} |")
    linie += [
        "",
        "## Prawo Zipfa",
        "",
        "Zipf: liczba wystąpień f słowa o randze r to ok. C / r^s, gdzie s jest bliskie 1. "
        "Na wykresie log-log punkty powinny leżeć na prostej.",
        "",
        f"- Dopasowane s: {s:.3f}",
        f"- C: {c:.0f}",
        f"- R^2 dopasowania w skali log-log: {r2:.3f}",
        "- Wykres: `zipf.png`",
        "",
        "| Ranga | Liczba | Z prawa Zipfa (C / r^s) |",
        "|---|---|---|",
    ]
    for r in (1, 2, 5, 10, 50, 100, 500, 1000, 5000, 10000):
        if r <= len(czestosci):
            linie.append(f"| {r} | {czestosci[r - 1]} | {c / r ** s:.0f} |")
    linie += [
        "",
        "## Słowa na 90% tekstu",
        "",
        f"- {n90} najczęstszych słów ({100 * n90 / len(licznik):.1f}% słownika) "
        f"daje 90% wszystkich wystąpień.",
        f"- Pełna lista tych słów (ranga, słowo, liczba, pokrycie narastająco): `lista_90.tsv`.",
    ]
    for prog in (0.5, 0.75, 0.95):
        k = ile_na_pokrycie(czestosci, prog)
        linie.append(f"- Dla porównania {100 * prog:.0f}%: {k} słów.")
    linie += [
        "",
        "## Rdzeń języka",
        "",
        "Graf: wierzchołek to słowo, krawędź łączy dwa słowa, jeśli choć raz stoją obok siebie w tekście. "
        f"Rdzeń to {ROZMIAR_RDZENIA} słów z największą liczbą różnych sąsiadów (stopień wierzchołka).",
        "",
        f"- Wierzchołków: {len(graf)}, krawędzi: {krawedzie}",
        f"- Rdzeń pokrywa {100 * w_rdzeniu / len(slowa):.1f}% wszystkich wystąpień słów.",
        f"- Wspólnych słów z top {ROZMIAR_RDZENIA} częstości: "
        f"{len(zbior_rdzenia & {w for w, _ in ranking[:ROZMIAR_RDZENIA]})}",
        "",
        "| Nr | Słowo | Sąsiadów | Liczba wystąpień |",
        "|---|---|---|---|",
    ]
    for i, w in enumerate(rdzen, 1):
        linie.append(f"| {i} | {w} | {len(graf[w])} | {licznik[w]} |")
    linie += [
        "",
        "## Wnioski",
        "",
        f"- Włoski w tym korpusie spełnia prawo Zipfa w przybliżeniu: s = {s:.2f} (bliskie 1), "
        "punkty na wykresie log-log układają się prawie w prostą. "
        "Odchylenia są na początku (kilka najczęstszych słów) i na końcu (dużo słów występujących raz).",
        f"- Mało słów robi większość tekstu: {n90} słów daje 90% wystąpień.",
        "- Rdzeń to głównie słowa funkcyjne (rodzajniki, przyimki, spójniki, zaimki). "
        "Stoją obok prawie każdego innego słowa, więc mają najwięcej połączeń. "
        "Rdzeń prawie pokrywa się z listą najczęstszych słów.",
        "",
    ]
    (folder / "wyniki.md").write_text("\n".join(linie), encoding="utf-8")
    print(f"[{wariant}] s = {s:.3f}, R^2 = {r2:.3f}, 90%: {n90} słów, "
          f"rdzeń: {100 * w_rdzeniu / len(slowa):.1f}% tekstu")


def main():
    for wariant in WARIANTY:
        analizuj(wariant)


if __name__ == "__main__":
    main()
