"""Etap 5, krok 2: pary VO (czasownik + dopełnienie bliższe) i macierz 1000 x 100.

Korpus z etapu 5 (dodatkowe/som_duzy_korpus/data/raw) analizujemy parserem zależnościowym spaCy
(model it_core_news_md). Para VO to czasownik i rzeczownik, który jest jego
dopełnieniem bliższym (relacja `obj`), np. „mangiò la mela” -> (mangiare, mela).
Rzeczowniki połączone spójnikiem z dopełnieniem też liczymy („pane e vino”).

Wynik:
- dodatkowe/som_duzy_korpus/data/pary_vo.tsv: wszystkie pary występujące co najmniej 2 razy,
- dodatkowe/som_duzy_korpus/data/czasowniki.tsv: 100 czasowników przechodnich z największą liczbą dopełnień,
- dodatkowe/som_duzy_korpus/data/rzeczowniki.tsv: 1000 rzeczowników najczęściej będących ich dopełnieniem,
- dodatkowe/som_duzy_korpus/data/macierz_vo.tsv: wektory 1000 rzeczowników x 100 czasowników (liczba par VO).

python dodatkowe/som_duzy_korpus/src/etap5_vo.py
"""
import re
from collections import Counter
from pathlib import Path

import spacy

RAW = Path("dodatkowe/som_duzy_korpus/data/raw")
DANE = Path("dodatkowe/som_duzy_korpus/data")
LICZBA_CZASOWNIKOW = 100
LICZBA_RZECZOWNIKOW = 1000

# Posiłkowe, modalne i „lekkie” czasowniki: ich dopełnienie mówi mało o znaczeniu
# rzeczownika (avere paura, fare visita), więc nie bierzemy ich do wektorów.
POMIJANE = {"essere", "avere", "stare", "potere", "dovere", "volere", "fare"}
# Czasowniki nieprzechodnie, które parser czasem łączy z rzeczownikiem relacją `obj`
# (zwykle błąd analizy, np. „parve un sogno”). Do wektorów bierzemy tylko przechodnie.
NIEPRZECHODNIE = {
    "parere", "sembrare", "andare", "venire", "tornare", "correre", "cadere", "mancare",
    "parlare", "rispondere", "uscire", "entrare", "restare", "rimanere", "arrivare",
    "partire", "nascere", "morire", "piacere", "bastare", "diventare", "divenire",
}
CZASOWNIK = re.compile(r"^[a-zàèéìòù]+(are|ere|ire|rre)$")
RZECZOWNIK = re.compile(r"^[a-zàèéìòù]{3,}$")


def akapity(tekst):
    # Akapit = tekst między pustymi liniami, bez łamania wierszy.
    tekst = tekst.replace("’", "'").replace("\r", "")
    for akapit in re.split(r"\n\s*\n", tekst):
        akapit = " ".join(akapit.split())
        # Pomijamy krótkie nagłówki pisane wielkimi literami (CAPITOLO I).
        if len(akapit) > 40 and not akapit.isupper():
            yield akapit


def pary(doc):
    for t in doc:
        if t.dep_ == "obj" and t.pos_ == "NOUN" and t.head.pos_ == "VERB":
            czasownik = t.head.lemma_.lower()
            rzeczowniki = [t] + [c for c in t.conjuncts if c.pos_ == "NOUN"]
            for r in rzeczowniki:
                yield czasownik, r.lemma_.lower()


def main():
    nlp = spacy.load("it_core_news_md", disable=["ner"])
    nlp.max_length = 2_000_000
    teksty = []
    for plik in sorted(RAW.glob("*.txt")):
        teksty += akapity(plik.read_text(encoding="utf-8"))
    print(f"Akapitów: {len(teksty)}")

    licznik = Counter()
    tokenow = 0
    for i, doc in enumerate(nlp.pipe(teksty, batch_size=200, n_process=4), 1):
        tokenow += len(doc)
        licznik.update(pary(doc))
        if i % 20000 == 0:
            print(f"{i} akapitów, {tokenow} tokenów, {sum(licznik.values())} par VO")

    licznik = Counter({(v, n): c for (v, n), c in licznik.items()
                       if CZASOWNIK.match(v) and RZECZOWNIK.match(n)})
    with open(DANE / "pary_vo.tsv", "w", encoding="utf-8") as f:
        f.write("czasownik\trzeczownik\tliczba\n")
        for (v, n), c in licznik.most_common():
            if c >= 2:
                f.write(f"{v}\t{n}\t{c}\n")

    dopelnien = Counter()
    for (v, n), c in licznik.items():
        if v not in POMIJANE and v not in NIEPRZECHODNIE:
            dopelnien[v] += c
    czasowniki = [v for v, _ in dopelnien.most_common(LICZBA_CZASOWNIKOW)]

    w_parach = Counter()
    for (v, n), c in licznik.items():
        if v in czasowniki:
            w_parach[n] += c
    rzeczowniki = [n for n, _ in w_parach.most_common(LICZBA_RZECZOWNIKOW)]

    (DANE / "czasowniki.tsv").write_text(
        "czasownik\tliczba_dopelnien\n" + "".join(f"{v}\t{dopelnien[v]}\n" for v in czasowniki),
        encoding="utf-8")
    (DANE / "rzeczowniki.tsv").write_text(
        "rzeczownik\tliczba_par_vo\n" + "".join(f"{n}\t{w_parach[n]}\n" for n in rzeczowniki),
        encoding="utf-8")
    with open(DANE / "macierz_vo.tsv", "w", encoding="utf-8") as f:
        f.write("rzeczownik\t" + "\t".join(czasowniki) + "\n")
        for n in rzeczowniki:
            f.write(n + "\t" + "\t".join(str(licznik[(v, n)]) for v in czasowniki) + "\n")

    print(f"Tokenów: {tokenow}, par VO: {sum(licznik.values())}, różnych par: {len(licznik)}")
    print(f"Najrzadszy z 1000 rzeczowników: {rzeczowniki[-1]} ({w_parach[rzeczowniki[-1]]} par)")
    with open(DANE / "statystyki.txt", "w", encoding="utf-8") as f:
        f.write(f"akapitow\t{len(teksty)}\ntokenow\t{tokenow}\npar_vo\t{sum(licznik.values())}\n"
                f"roznych_par\t{len(licznik)}\n"
                f"par_w_macierzy\t{sum(w_parach[n] for n in rzeczowniki)}\n"
                f"najrzadszy_rzeczownik\t{rzeczowniki[-1]}\t{w_parach[rzeczowniki[-1]]}\n")


if __name__ == "__main__":
    main()
