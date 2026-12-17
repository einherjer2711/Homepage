#!/usr/bin/env python3
"""Schreibt <ziel>/sitemap.xml: eine Liste aller normalen Seiten der fertig gebauten Website.

Aufruf (im Ablauf pages.yml, nach dem Podcast-Bau): python3 .github/scripts/sitemap.py _site
Aufgenommen wird jede index.html – außer den Spielen selbst (…/spielen/) und Seiten mit „noindex“.
Neue Podcast-Folgen kommen so automatisch dazu. Keine Fremd-Pakete.
"""
import os
import re
import sys
from xml.sax.saxutils import escape

SEITE = "https://pastfive.app"


def main():
    if len(sys.argv) != 2:
        sys.exit("Aufruf: sitemap.py <ordner>")
    ziel = sys.argv[1]
    adressen = []
    for ordner, unter, dateien in os.walk(ziel):
        unter[:] = sorted(u for u in unter if u != "spielen" and not u.startswith("."))
        if "index.html" not in dateien:
            continue
        with open(os.path.join(ordner, "index.html"), encoding="utf-8") as f:
            kopf = f.read().split("</head>", 1)[0]
        if re.search(r'<meta\s+name="robots"\s+content="[^"]*noindex', kopf, re.I):
            continue
        pfad = os.path.relpath(ordner, ziel).replace(os.sep, "/")
        adressen.append(SEITE + "/" + ("" if pfad == "." else pfad + "/"))
    zeilen = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    zeilen += [f"  <url><loc>{escape(a)}</loc></url>" for a in adressen]
    zeilen.append("</urlset>")
    with open(os.path.join(ziel, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(zeilen) + "\n")
    print(f"sitemap.xml: {len(adressen)} Seiten")


if __name__ == "__main__":
    main()
