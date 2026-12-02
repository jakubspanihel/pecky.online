#!/usr/bin/env python3
"""Pomocný lokální příjem MP3 z prohlížeče (usneseni.cz je za Cloudflare, curl nejde).

Spuštění:  python3 jednani/scripts/prijmi-mp3.py        (port 8765)
V prohlížeči (na stránce mesto-pecky.usneseni.cz, kde už je ověření):
  fetch(mp3Url).then(r=>r.blob()).then(b=>fetch('http://localhost:8765/<datum>', {method:'POST', body:b}))
Soubor se uloží do jednani/Data/audio-sync/<datum>-mp3.mp3 (složka je v .gitignore).
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer as HTTPServer

CIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Data', 'audio-sync')


class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_POST(self):
        nazev = os.path.basename(self.path.strip('/')) or 'x'
        n = int(self.headers.get('Content-Length', 0))
        os.makedirs(CIL, exist_ok=True)
        cesta = os.path.join(CIL, nazev + '-mp3.mp3')
        with open(cesta, 'wb') as f:
            zbyva = n
            while zbyva:
                blok = self.rfile.read(min(1 << 20, zbyva))
                if not blok:
                    break
                f.write(blok)
                zbyva -= len(blok)
        self.send_response(200)
        self._cors()
        self.end_headers()
        self.wfile.write(b'ok')
        print('uloženo', cesta, n)


if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 8765), H).serve_forever()
