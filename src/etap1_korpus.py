"""Etap 1: czyści książkę do korpusu (same słowa, małe litery)."""
import re
from collections import Counter
from pathlib import Path

RAW = Path("data/raw/promessi_sposi.txt")
OUT = Path("data/clean/korpus.txt")

START = "*** START OF THE PROJECT GUTENBERG EBOOK"
END = "*** END OF THE PROJECT GUTENBERG EBOOK"
# Tekst zaczyna się od pierwszego rozdziału. Wszystko przed nim to strona tytułowa,
# studium M. Scherilla (inny autor), spis rozdziałów i archaizowana Introduzione.
POCZATEK_TEKSTU = "CAPITOLO PRIMO."
# Po słowie FINE jest już tylko reklama wydawnictwa Hoepli.
KONIEC_TEKSTU = "FINE."

# Nagłówki rozdziałów i powtarzany tytuł nad rozdziałem (cała linia, wielkie litery).
NAGLOWEK = re.compile(r"^\s*(CAPITOLO\s+(PRIMO|[IVXL]+)\.?|I PROMESSI SPOSI)\s*$", re.MULTILINE)
# Podpisy ilustracji: [Illustrazione: ...], czasem na kilka linii.
ILUSTRACJA = re.compile(r"\[Illustrazione:.*?\]", re.DOTALL)
# Przypisy Manzoniego to same odnośniki bibliograficzne po łacinie: [19] Josephi Ripamontii...
# Usuwamy cały akapit przypisu i znaczniki [19] w tekście.
PRZYPIS = re.compile(r"^\[\d+\] .*?(?=\n\s*\n|\Z)", re.MULTILINE | re.DOTALL)
ZNACZNIK_PRZYPISU = re.compile(r"\[\d+\]")
# Błąd OCR: rodzajnik "Il" zapisany jako "II" ("II padre", "«II Signore"). Prawdziwe "II"
# (Filippo II, Ferdinando II) stoi przed przecinkiem, a nie przed słowem.
OCR_IL = re.compile(r"\bII(?= [^\W\d_])")

# Słowo = ciąg liter (także włoskich z akcentami). Apostrof zostaje przy skróconym
# słowie: l'uomo -> l' uomo, de' signori -> de' signori.
SLOWO = re.compile(r"[^\W\d_]+'?")

# Poprawna liczba rzymska (1-3999). Prosty regex ^[ivxlcdm]+$ złapałby też "dimmi" czy "mille",
# a ten przepuszcza tylko poprawne liczby. Mimo to "di", "mi", "vi", "ci", "li" i "i" są
# poprawnymi liczbami (501, 1001, 6, 101, 51, 1), a we włoskim to bardzo częste słowa,
# więc zostają.
RZYMSKA = re.compile(r"^m{0,3}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$")
PRAWDZIWE_SLOWA = {"i", "di", "mi", "vi", "ci", "li", "dì"}


def czy_rzymska(slowo):
    return bool(slowo) and slowo not in PRAWDZIWE_SLOWA and bool(RZYMSKA.match(slowo))


def main():
    tekst = RAW.read_text(encoding="utf-8")

    # Wycinamy nagłówek i stopkę Gutenberga, potem wszystko przed pierwszym rozdziałem
    # i po słowie FINE.
    tekst = tekst.split(START, 1)[1].split(END, 1)[0]
    tekst = tekst[tekst.index(POCZATEK_TEKSTU):tekst.rindex(KONIEC_TEKSTU)]

    tekst = ILUSTRACJA.sub(" ", tekst)
    tekst = PRZYPIS.sub(" ", tekst)
    tekst = ZNACZNIK_PRZYPISU.sub(" ", tekst)
    tekst = NAGLOWEK.sub(" ", tekst)
    tekst = OCR_IL.sub("Il", tekst)

    # "º" (np. 1º) regex uznaje za literę, więc usuwamy go osobno.
    tekst = tekst.lower().replace("’", "'").replace("º", " ")
    wszystkie = SLOWO.findall(tekst)
    slowa = [s for s in wszystkie if not czy_rzymska(s)]
    wyciete = Counter(s for s in wszystkie if czy_rzymska(s))

    OUT.write_text(" ".join(slowa) + "\n", encoding="utf-8")
    print(f"Liczba słów: {len(slowa)}")
    print(f"Unikalnych słów: {len(set(slowa))}")
    print(f"Wycięte liczby rzymskie ({sum(wyciete.values())}): "
          + ", ".join(f"{s} {n}" for s, n in wyciete.most_common()))


if __name__ == "__main__":
    main()
