"""Etap 4: uruchamia generator struktur syntaktycznych w przeglądarce.

python src/etap4_generator.py [port]
"""
import json
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from etap4_gramatyka import generuj, slownik

STRONA = Path(__file__).with_name("etap4_ui.html")
PORT = 8004


class Obsluga(BaseHTTPRequestHandler):
    def _wyslij(self, status, tresc, typ):
        self.send_response(status)
        self.send_header("Content-Type", f"{typ}; charset=utf-8")
        self.send_header("Content-Length", str(len(tresc)))
        self.end_headers()
        self.wfile.write(tresc)

    def _json(self, status, dane):
        self._wyslij(status, json.dumps(dane, ensure_ascii=False).encode("utf-8"), "application/json")

    def do_GET(self):
        if self.path == "/":
            self._wyslij(200, STRONA.read_bytes(), "text/html")
        elif self.path == "/api/slownik":
            self._json(200, slownik())
        else:
            self._json(404, {"blad": "Nie ma takiej strony."})

    def do_POST(self):
        if self.path != "/api/zdanie":
            self._json(404, {"blad": "Nie ma takiej strony."})
            return
        dlugosc = int(self.headers.get("Content-Length", 0))
        try:
            self._json(200, generuj(json.loads(self.rfile.read(dlugosc))))
        except (ValueError, KeyError, TypeError) as blad:
            self._json(400, {"blad": str(blad)})

    def log_message(self, *argumenty):
        pass


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    serwer = ThreadingHTTPServer(("127.0.0.1", port), Obsluga)
    adres = f"http://127.0.0.1:{port}"
    print(f"Generator działa: {adres} (Ctrl+C kończy)")
    threading.Timer(0.3, webbrowser.open, [adres]).start()
    try:
        serwer.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
