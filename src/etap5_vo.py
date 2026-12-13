"""Etap 5, krok 1: kolokacje VO (czasownik + dopełnienie bliższe) i wektory rzeczowników.

Korpus: ten sam tekst co w etapie 1 („I promessi sposi” od pierwszego rozdziału do FINE,
bez podpisów ilustracji i przypisów). Bierzemy go z data/raw i tniemy tymi samymi regułami
co etap 1, bo parser potrzebuje interpunkcji i wielkich liter, których czysty korpus nie ma.

Kolokacja VO to czasownik i rzeczownik będący jego dopełnieniem bliższym (relacja `obj`
parsera zależnościowego spaCy, model it_core_news_md), np. „mangiare il pane”
-> (mangiare, pane). Liczymy formy podstawowe (lematy), więc „mangiò il pane”
i „mangiavano pane” to ta sama kolokacja.

Wybór:
- 100 popularnych czasowników przechodnich: najczęściej mające dopełnienie bliższe,
- 1000 popularnych rzeczowników: najczęstsze w korpusie spośród tych, które choć raz
  są dopełnieniem któregoś ze 100 czasowników (inaczej wektor byłby samymi zerami).

Wynik (data/etap5/): czasowniki.tsv, rzeczowniki.tsv, kolokacje.tsv, macierz_vo.tsv
(1000 wektorów po 100 liczb wystąpień), statystyki.txt.

python src/etap5_vo.py
"""
import re
from collections import Counter
from pathlib import Path

import spacy

from etap1_korpus import (ILUSTRACJA, KONIEC_TEKSTU, OCR_IL, POCZATEK_TEKSTU, PRZYPIS,
                          ZNACZNIK_PRZYPISU)

RAW = Path("data/raw/promessi_sposi.txt")
DANE = Path("data/etap5")
LICZBA_CZASOWNIKOW = 100
LICZBA_RZECZOWNIKOW = 1000

START = "*** START OF THE PROJECT GUTENBERG EBOOK"
END = "*** END OF THE PROJECT GUTENBERG EBOOK"

# Posiłkowe i modalne: nie są czasownikami przechodnimi w sensie „jeść chleb”.
POMIJANE = {"essere", "stare", "potere", "dovere", "volere"}
# Nieprzechodnie, które parser czasem łączy z rzeczownikiem relacją `obj` (błąd analizy).
NIEPRZECHODNIE = {
    "parere", "sembrare", "andare", "venire", "tornare", "correre", "cadere", "mancare",
    "parlare", "rispondere", "uscire", "entrare", "restare", "rimanere", "arrivare",
    "partire", "nascere", "morire", "piacere", "bastare", "diventare", "divenire", "trasparire",
}
# Błędne lematy z parsera (formy staroświeckie Manzoniego): „dere”, „strinsere”, „alzarre”.
BLEDNE_LEMATY = {"dere", "strinsere", "alzarre"}
CZASOWNIK = re.compile(r"^[a-zàèéìòù]+(are|ere|ire|rre)$")
RZECZOWNIK = re.compile(r"^[a-zàèéìòù]{2,}$")


def akapity():
    tekst = RAW.read_text(encoding="utf-8")
    tekst = tekst.split(START, 1)[1].split(END, 1)[0]
    tekst = tekst[tekst.index(POCZATEK_TEKSTU):tekst.rindex(KONIEC_TEKSTU)]
    tekst = ILUSTRACJA.sub(" ", tekst)
    tekst = PRZYPIS.sub(" ", tekst)
    tekst = ZNACZNIK_PRZYPISU.sub("", tekst)
    tekst = OCR_IL.sub("Il", tekst).replace("’", "'").replace("\r", "")
    for akapit in re.split(r"\n\s*\n", tekst):
        akapit = " ".join(akapit.split())
        if len(akapit) > 40 and not akapit.isupper():
            yield akapit


def main():
    nlp = spacy.load("it_core_news_md", disable=["ner"])
    kolokacje = Counter()
    rzeczowniki_w_tekscie = Counter()
    tokenow = 0
    teksty = list(akapity())
    for doc in nlp.pipe(teksty, batch_size=100):
        tokenow += len(doc)
        for t in doc:
            if t.pos_ == "NOUN":
                rzeczowniki_w_tekscie[t.lemma_.lower()] += 1
            if t.dep_ == "obj" and t.pos_ == "NOUN" and t.head.pos_ == "VERB":
                # Rzeczowniki połączone spójnikiem z dopełnieniem też są dopełnieniem (pane e vino).
                for r in [t] + [c for c in t.conjuncts if c.pos_ == "NOUN"]:
                    kolokacje[(t.head.lemma_.lower(), r.lemma_.lower())] += 1

    kolokacje = Counter({(v, n): c for (v, n), c in kolokacje.items()
                         if CZASOWNIK.match(v) and RZECZOWNIK.match(n)
                         and v not in POMIJANE and v not in NIEPRZECHODNIE
                         and v not in BLEDNE_LEMATY})

    dopelnien = Counter()
    for (v, _), c in kolokacje.items():
        dopelnien[v] += c
    czasowniki = [v for v, _ in dopelnien.most_common(LICZBA_CZASOWNIKOW)]
    zbior_czasownikow = set(czasowniki)

    kandydaci = {n for (v, n) in kolokacje if v in zbior_czasownikow}
    rzeczowniki = sorted(kandydaci, key=lambda n: (-rzeczowniki_w_tekscie[n], n))[:LICZBA_RZECZOWNIKOW]

    DANE.mkdir(parents=True, exist_ok=True)
    (DANE / "czasowniki.tsv").write_text(
        "czasownik\tliczba_dopelnien\n" + "".join(f"{v}\t{dopelnien[v]}\n" for v in czasowniki),
        encoding="utf-8")
    w_kolokacjach = {n: sum(kolokacje[(v, n)] for v in czasowniki) for n in rzeczowniki}
    (DANE / "rzeczowniki.tsv").write_text(
        "rzeczownik\twystapien_w_korpusie\tkolokacji_vo\n"
        + "".join(f"{n}\t{rzeczowniki_w_tekscie[n]}\t{w_kolokacjach[n]}\n" for n in rzeczowniki),
        encoding="utf-8")
    with open(DANE / "kolokacje.tsv", "w", encoding="utf-8") as f:
        f.write("czasownik\trzeczownik\tliczba\n")
        for (v, n), c in kolokacje.most_common():
            if v in zbior_czasownikow and n in w_kolokacjach:
                f.write(f"{v}\t{n}\t{c}\n")
    with open(DANE / "macierz_vo.tsv", "w", encoding="utf-8") as f:
        f.write("rzeczownik\t" + "\t".join(czasowniki) + "\n")
        for n in rzeczowniki:
            f.write(n + "\t" + "\t".join(str(kolokacje[(v, n)]) for v in czasowniki) + "\n")

    w_macierzy = sum(w_kolokacjach.values())
    jedna = sum(1 for n in rzeczowniki if w_kolokacjach[n] == 1)
    staty = (f"akapitow\t{len(teksty)}\ntokenow\t{tokenow}\nkolokacji_vo\t{sum(kolokacje.values())}\n"
             f"roznych_kolokacji\t{len(kolokacje)}\nrzeczownikow_kandydatow\t{len(kandydaci)}\n"
             f"kolokacji_w_macierzy\t{w_macierzy}\nniezerowych_pol\t"
             f"{sum(1 for n in rzeczowniki for v in czasowniki if kolokacje[(v, n)])}\n"
             f"rzeczownikow_z_jedna_kolokacja\t{jedna}\n")
    (DANE / "statystyki.txt").write_text(staty, encoding="utf-8")
    print(staty)


if __name__ == "__main__":
    main()
