"""Etap 1: czyści książkę do korpusu (same słowa, małe litery)."""
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("data/clean/korpus.txt")


def main():
    # TODO: wczytać plik z RAW, wyciąć nagłówek/stopkę Gutenberga,
    # zostawić same słowa, zapisać do OUT, wypisać liczbę słów.
    pass


if __name__ == "__main__":
    main()
