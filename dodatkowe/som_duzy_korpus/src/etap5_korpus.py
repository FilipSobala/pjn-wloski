"""Etap 5 (analiza semantyczna), krok 1: większy korpus włoskiej prozy z Project Gutenberg.

Sieć Kohonena potrzebuje liczby wystąpień par czasownik-dopełnienie dla 1000 rzeczowników,
a jedna książka (etap 1) daje ich za mało. Lista książek pochodzi z oficjalnego katalogu Project Gutenberg. Pobieramy prozę XIX i początku XX wieku
wybranych autorów. Lista pobranych książek trafia do dodatkowe/som_duzy_korpus/data/zrodla.tsv.

python dodatkowe/som_duzy_korpus/src/etap5_korpus.py
"""
import csv
import re
import time
import urllib.request
from pathlib import Path

FOLDER = Path("dodatkowe/som_duzy_korpus/data/raw")
ZRODLA = Path("dodatkowe/som_duzy_korpus/data/zrodla.tsv")
CEL_SLOW = 15_000_000

AUTORZY = [
    "Verga", "Pirandello", "Svevo", "Deledda", "De Amicis", "Collodi", "Fogazzaro", "Serao",
    "Capuana", "De Roberto", "Salgari", "Neera", "Tarchetti", "Nievo", "Barrili", "Farina",
    "Rovetta", "De Marchi", "Manzoni", "Dumas", "Verne", "Dickens", "Tolstoy", "Bersezio",
    "Carcano", "Albertazzi", "Vertua Gentile", "Panzini", "Oriani", "Castelnuovo",
]
# Poezja i dramat mają inny szyk i mało dopełnień, pomijamy je.
BEZ = re.compile(r"poesi|vers[io]\b|rime|canti|liriche|commedia|tragedi|dramma|atti\b|sonett|ode\b|"
                 r"poema|teatro|divina|inni|libretto|epistolario|lettere", re.I)
START = re.compile(r"\*\*\* ?START OF (THE|THIS) PROJECT GUTENBERG.*?\*\*\*", re.S)
END = re.compile(r"\*\*\* ?END OF (THE|THIS) PROJECT GUTENBERG")


def pobierz(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pjn-wloski"}), timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def katalog():
    # Oficjalny katalog Project Gutenberg (CSV): bierzemy teksty po włosku.
    plik = FOLDER / "pg_catalog.csv"
    if not plik.exists():
        plik.write_text(pobierz("https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv"), encoding="utf-8")
    with open(plik, encoding="utf-8") as f:
        wynik = [
            {"id": int(w["Text#"]), "title": w["Title"], "authors": w["Authors"],
             "proza": "fiction" in (w["Subjects"] + w["Bookshelves"]).lower()
             or "short stories" in w["Subjects"].lower()}
            for w in csv.DictReader(f) if w["Language"] == "it" and w["Type"] == "Text"
        ]
    print(f"Książek po włosku w katalogu: {len(wynik)}")
    return wynik


def main():
    FOLDER.mkdir(parents=True, exist_ok=True)
    wiersze, razem, widziane = ["id\tautor\ttytul\tslow"], 0, set()
    wszystkie = katalog()
    # Najpierw wybrani autorzy, potem cała reszta włoskiej prozy (powieści, opowiadania).
    kolejnosc = [k for autor in AUTORZY for k in wszystkie if autor.lower() in k["authors"].lower()]
    kolejnosc += [k for k in wszystkie if k["proza"]]
    for k in kolejnosc:
        if razem >= CEL_SLOW:
            break
        if k["id"] in widziane or BEZ.search(k["title"]):
            continue
        widziane.add(k["id"])
        plik = FOLDER / f"pg{k['id']}.txt"
        if not plik.exists():
            try:
                tekst = pobierz(f"https://www.gutenberg.org/cache/epub/{k['id']}/pg{k['id']}.txt")
            except Exception as blad:
                print(f"pomijam {k['id']}: {blad}")
                continue
            poczatek, koniec = START.search(tekst), END.search(tekst)
            if poczatek and koniec:
                tekst = tekst[poczatek.end():koniec.start()]
            plik.write_text(tekst, encoding="utf-8")
            time.sleep(1)
        slow = len(plik.read_text(encoding="utf-8").split())
        razem += slow
        tytul = k["title"].replace("\t", " ").replace("\n", " ")[:80]
        autorzy = k["authors"].split(";")[0].strip()
        wiersze.append(f"{k['id']}\t{autorzy}\t{tytul}\t{slow}")
        print(f"{razem:>9} {k['id']} {tytul[:50]}")
    ZRODLA.write_text("\n".join(wiersze) + "\n", encoding="utf-8")
    print(f"Książek: {len(wiersze) - 1}, słów: {razem}")


if __name__ == "__main__":
    main()
