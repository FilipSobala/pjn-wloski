"""Etap 2: częstość liter, entropia i kod Huffmana dla korpusu.

Dwa warianty obsługi apostrofu (główny: apostrof_usuniety, drugi do porównania):
- apostrof_usuniety: l' -> l (słowo zostaje, znika tylko apostrof),
- bez_slow_z_apostrofem: słowa z apostrofem wypadają w całości.
"""
import heapq
import math
import unicodedata
from collections import Counter
from pathlib import Path

KORPUS = Path("data/clean/korpus.txt")

# Alfabet włoski: 21 liter (j, k, w, x, y są obce).
ALFABET = "abcdefghilmnopqrstuvz"
SPACJA = " "


def bez_akcentu(slowo):
    # è -> e, à -> a itd.
    rozlozone = unicodedata.normalize("NFD", slowo)
    return "".join(z for z in rozlozone if unicodedata.category(z) != "Mn")


def oczysc(slowa, wariant):
    wynik = []
    usuniete = Counter()
    for slowo in slowa:
        if "'" in slowo:
            if wariant == "bez_slow_z_apostrofem":
                usuniete["apostrof"] += 1
                continue
            slowo = slowo.replace("'", "")
        slowo = bez_akcentu(slowo)
        # Słowo ze znakiem spoza alfabetu (np. j, k, æ) usuwamy w całości.
        if slowo and all(z in ALFABET for z in slowo):
            wynik.append(slowo)
        else:
            usuniete["obcy znak"] += 1
    return wynik, usuniete


def huffman(czestosci):
    # Element kopca: (liczność, licznik do rozstrzygania remisów, {symbol: kod}).
    kopiec = [(n, i, {s: ""}) for i, (s, n) in enumerate(czestosci.items())]
    heapq.heapify(kopiec)
    licznik = len(kopiec)
    while len(kopiec) > 1:
        n1, _, kody1 = heapq.heappop(kopiec)
        n2, _, kody2 = heapq.heappop(kopiec)
        polaczone = {s: "0" + k for s, k in kody1.items()}
        polaczone.update({s: "1" + k for s, k in kody2.items()})
        heapq.heappush(kopiec, (n1 + n2, licznik, polaczone))
        licznik += 1
    return kopiec[0][2]


def kod_prefiksowy(kody):
    # Żaden kod nie może być początkiem innego, inaczej nie da się odkodować tekstu.
    posortowane = sorted(kody.values())
    return all(not b.startswith(a) for a, b in zip(posortowane, posortowane[1:]))


def nazwa(symbol):
    return "spacja" if symbol == SPACJA else symbol


def analizuj(slowa_korpusu, wariant):
    slowa, usuniete = oczysc(slowa_korpusu, wariant)
    tekst = SPACJA.join(slowa)

    folder_danych = Path("data/etap2") / wariant
    folder_danych.mkdir(parents=True, exist_ok=True)
    (folder_danych / "korpus.txt").write_text(tekst + "\n", encoding="utf-8")

    czestosci = Counter(tekst)
    wszystkie = sum(czestosci.values())
    p = {s: n / wszystkie for s, n in czestosci.items()}

    entropia_nat = -sum(pi * math.log(pi) for pi in p.values())
    entropia_bit = -sum(pi * math.log2(pi) for pi in p.values())

    kody = huffman(czestosci)
    srednia_dlugosc = sum(p[s] * len(kody[s]) for s in kody)
    assert kod_prefiksowy(kody)
    assert entropia_bit <= srednia_dlugosc < entropia_bit + 1
    staly = math.ceil(math.log2(len(czestosci)))

    linie = [
        f"# Etap 2: wyniki ({wariant})",
        "",
        f"- Słów przed czyszczeniem: {len(slowa_korpusu)}",
        f"- Usunięte słowa z apostrofem: {usuniete['apostrof']}",
        f"- Usunięte słowa ze znakiem spoza alfabetu (j, k, w, x, y, æ...): {usuniete['obcy znak']}",
        f"- Słów po czyszczeniu: {len(slowa)}",
        f"- Znaków (litery i spacje): {wszystkie}",
        f"- Liczba symboli: {len(czestosci)} (21 liter + spacja)",
        "",
        "## Częstość symboli i kod Huffmana",
        "",
        "| Symbol | Liczba | Procent | Kod Huffmana | Długość |",
        "|---|---|---|---|---|",
    ]
    for s, n in czestosci.most_common():
        linie.append(
            f"| {nazwa(s)} | {n} | {100 * p[s]:.3f}% | `{kody[s]}` | {len(kody[s])} |"
        )
    linie += [
        "",
        "## Entropia a kod Huffmana",
        "",
        f"- Entropia (ln): {entropia_nat:.4f} nat/symbol",
        f"- Entropia (log2): {entropia_bit:.4f} bit/symbol",
        f"- Średnia długość kodu Huffmana: {srednia_dlugosc:.4f} bit/symbol",
        f"- Różnica (Huffman - entropia): {srednia_dlugosc - entropia_bit:.4f} bit/symbol",
        f"- Efektywność kodu (entropia / średnia długość): {100 * entropia_bit / srednia_dlugosc:.2f}%",
        f"- Dla porównania kod o stałej długości: {staly} bit/symbol",
        "",
        "## Wnioski",
        "",
        f"- Najczęstszy symbol to spacja ({100 * p[SPACJA]:.1f}%), z liter: "
        + ", ".join(nazwa(s) for s, _ in czestosci.most_common(6) if s != SPACJA)
        + ". Włoski ma dużo samogłosek, bo prawie każde słowo kończy się samogłoską.",
        "- Najrzadsze litery: "
        + ", ".join(nazwa(s) for s, _ in czestosci.most_common()[-4:])
        + ". Dostają najdłuższe kody.",
        "- Huffman daje częstym symbolom krótkie kody, a rzadkim długie. "
        "Kod jest prefiksowy (żaden kod nie jest początkiem innego), więc tekst da się jednoznacznie odkodować.",
        f"- Średnia długość kodu ({srednia_dlugosc:.4f} bit) jest większa od entropii ({entropia_bit:.4f} bit) "
        "o mniej niż 1 bit, zgodnie z teorią (H <= L < H + 1). "
        "Entropia to dolna granica: żaden kod znak po znaku nie może być krótszy.",
        f"- Huffman jest ok. {100 * (1 - srednia_dlugosc / staly):.0f}% krótszy niż kod o stałej długości {staly} bitów.",
        "- Entropię liczymy w natach (ln, jak w zadaniu) i w bitach (log2). "
        "Kod Huffmana jest binarny, więc porównujemy go z entropią w bitach.",
        "",
    ]

    folder_raportu = Path("report/etap2") / wariant
    folder_raportu.mkdir(parents=True, exist_ok=True)
    (folder_raportu / "wyniki.md").write_text("\n".join(linie), encoding="utf-8")

    print(f"[{wariant}] słów: {len(slowa)}, H = {entropia_bit:.4f} bit, "
          f"Huffman = {srednia_dlugosc:.4f} bit")


def main():
    slowa_korpusu = KORPUS.read_text(encoding="utf-8").split()
    for wariant in ("apostrof_usuniety", "bez_slow_z_apostrofem"):
        analizuj(slowa_korpusu, wariant)


if __name__ == "__main__":
    main()
