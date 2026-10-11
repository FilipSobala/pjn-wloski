"""Etap 1: czyści książkę do korpusu (same słowa, małe litery)."""
import re
from pathlib import Path

RAW = Path("data/raw/promessi_sposi.txt")
OUT = Path("data/clean/korpus.txt")

START = "*** START OF THE PROJECT GUTENBERG EBOOK"
END = "*** END OF THE PROJECT GUTENBERG EBOOK"
POCZATEK_TEKSTU = "OPERE DI ALESSANDRO MANZONI"

# Słowo = ciąg liter (także włoskich z akcentami). Apostrof zostaje przy skróconym
# słowie: l'uomo -> l' uomo, de' signori -> de' signori.
SLOWO = re.compile(r"[^\W\d_]+'?")


def main():
    tekst = RAW.read_text(encoding="utf-8")

    # Wycinamy nagłówek i stopkę Gutenberga oraz notę transkrybenta.
    tekst = tekst.split(START, 1)[1].split(END, 1)[0]
    tekst = tekst[tekst.index(POCZATEK_TEKSTU):]

    # "º" (np. 1º) regex uznaje za literę, więc usuwamy go osobno.
    tekst = tekst.lower().replace("’", "'").replace("º", " ")
    slowa = SLOWO.findall(tekst)

    OUT.write_text(" ".join(slowa) + "\n", encoding="utf-8")
    print(f"Liczba słów: {len(slowa)}")
    print(f"Unikalnych słów: {len(set(slowa))}")


if __name__ == "__main__":
    main()
