#!/usr/bin/env python3
"""Baut den Podcast „Kopf auf Umwegen“ aus podcast/kopf-auf-umwegen.json.

Aufruf (im Ablauf pages.yml):
    python3 .github/scripts/podcast.py _site          → Feed + Seiten nach _site/kopf-auf-umwegen/
    python3 .github/scripts/podcast.py --faellig      → gibt nur die Zahl der erschienenen Folgen aus
    PODCAST_JETZT=2026-12-20T09:00 python3 …          → so tun, als wäre es diese (Wiener) Zeit (zum Testen)
    PODCAST_DATEIEN_PRUEFEN=1 python3 … _site         → vorher prüfen, ob MP3s und Cover auf audio.pastfive.app liegen

Es erscheinen nur Folgen, deren „erscheint“-Zeit (Wiener Zeit) erreicht ist. Solange noch keine Folge
erschienen ist, entsteht nichts – auch keine Karte auf der Startseite.
Bei jedem Fehler bricht das Programm ab; dann wird die Website NICHT veröffentlicht.
Keine Fremd-Pakete: läuft mit dem normalen Python 3.
"""
import html
import json
import os
import re
import sys
import uuid
from datetime import datetime
from email.utils import format_datetime
from zoneinfo import ZoneInfo

WIEN = ZoneInfo("Europe/Vienna")
SEITE = "https://pastfive.app"
AUDIO = "https://audio.pastfive.app"
DATEN = os.path.join(os.path.dirname(__file__), "..", "..", "podcast", "kopf-auf-umwegen.json")
MONATE = ["Jänner", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]


def fehler(text):
    print(f"::error::Podcast: {text}")
    sys.exit(1)


def e(text):
    """Text sicher für HTML/XML machen."""
    return html.escape(str(text), quote=True)


def jetzt():
    j = os.environ.get("PODCAST_JETZT")
    return datetime.fromisoformat(j).replace(tzinfo=WIEN) if j else datetime.now(WIEN)


def laden():
    with open(DATEN, encoding="utf-8") as f:
        d = json.load(f)
    show, folgen = d["show"], d["folgen"]
    gesehen = set()
    for f in folgen:
        n = f.get("nummer")
        for feld in ("titel", "erscheint", "guid", "audio", "dateigroesse_bytes", "dauer_sekunden",
                     "cover", "beschreibung", "shownotes_html", "kapitel"):
            if not f.get(feld):
                fehler(f"Folge {n}: Feld „{feld}“ fehlt oder ist leer.")
        for wert in (n, f["guid"], f["audio"]):
            if wert in gesehen:
                fehler(f"Folge {n}: „{wert}“ kommt doppelt vor (Nummer, GUID und Datei müssen eindeutig sein).")
            gesehen.add(wert)
        if not re.fullmatch(r"[a-z0-9/._-]+", f["audio"] + f["cover"]):
            fehler(f"Folge {n}: Dateinamen nur mit a–z, 0–9, - _ . / (ohne Leerzeichen und Umlaute).")
        if "]]>" in f["shownotes_html"]:
            fehler(f"Folge {n}: Shownotes enthalten „]]>“.")
        if len(f["shownotes_html"]) >= 4000:
            fehler(f"Folge {n}: Shownotes sind länger als 4.000 Zeichen.")
        if re.search(r"""href=["'](?!https://)""", f["shownotes_html"]):
            fehler(f"Folge {n}: Jeder Link in den Shownotes muss mit https:// beginnen.")
        f["_zeit"] = datetime.fromisoformat(f["erscheint"]).replace(tzinfo=WIEN)
        f["_sek"] = [int(k["zeit"][:2]) * 60 + int(k["zeit"][3:5]) for k in f["kapitel"]]
        if f["_sek"] != sorted(f["_sek"]) or f["_sek"][-1] >= f["dauer_sekunden"]:
            fehler(f"Folge {n}: Kapitel-Zeiten passen nicht (aufsteigend und kürzer als die Folge).")
    erschienen = sorted((f for f in folgen if f["_zeit"] <= jetzt()), key=lambda f: f["_zeit"])
    return show, erschienen


# ---------------------------------------------------------------- Hilfen
def adresse(show):
    return f"{SEITE}/{show['kurz']}/"


def dauer_text(sek):
    return f"{round(sek / 60)} Min"


def datum_text(zeit):
    return f"{zeit.day}. {MONATE[zeit.month - 1]} {zeit.year}"


def mb(b):
    return f"{b / 1_000_000:.0f} MB"


def ohne_hinweise(text):
    """Für kurze Vorschauen: den KI- und Marken-Hinweis am Ende weglassen (steht auf der Folgenseite)."""
    return re.split(r"\s*(Text, Stimme und Musik|Kein offizielles)", text)[0]


def kopf(titel, beschreibung, tiefe, bild="", extra=""):
    r = "../" * tiefe
    og = ""
    if bild:
        og = (f'\n<meta property="og:title" content="{e(titel)}">'
              f'\n<meta property="og:description" content="{e(beschreibung)}">'
              f'\n<meta property="og:image" content="{SEITE}/kopf-auf-umwegen/bilder/{bild}">'
              '\n<meta property="og:type" content="website">')
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(beschreibung)}">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/style.css">
<link rel="alternate" type="application/rss+xml" title="Kopf auf Umwegen" href="{SEITE}/kopf-auf-umwegen/feed.xml">{og}{extra}
</head>
<body class="pod">
<header class="top"><div class="wrap">
  <a class="brand" href="{r}"><img src="{r}assets/logo.svg" alt="">pastfive</a>
  <nav>
    <a href="{r}#spiele"><span class="lg">Werbefreie </span>Spiele</a>
    <a href="{r}kopf-auf-umwegen/" aria-current="page">Podcast</a>
    <a class="opt" href="{r}kopf-auf-umwegen/#folgen">Alle Folgen</a>
    <a class="opt" href="#abo">Abonnieren</a>
  </nav>
</div></header>
"""


def fuss(tiefe):
    r = "../" * tiefe
    return f"""
<footer><div class="wrap">
  <span class="grow"><img src="{r}assets/favicon.svg" alt="">© 2026 pastfive</span>
  <a href="{r}datenschutz/">Datenschutz</a>
  <a href="{r}impressum/">Impressum</a>
</div></footer>
<script src="{r}assets/podcast.js"></script>
</body>
</html>
"""


def abo_kasten(show):
    feed = f"{SEITE}/{show['kurz']}/feed.xml"
    antenna = ("https://antennapod.org/deeplink/subscribe?url=" + feed.replace(":", "%3A").replace("/", "%2F")
               + "&title=" + show["titel"].replace(" ", "%20"))
    knoepfe = []
    for schluessel, name in (("apple", "Apple Podcasts"), ("spotify", "Spotify"), ("amazon", "Amazon Music")):
        link = show["abo"].get(schluessel)
        if link:
            knoepfe.append(f'<a class="abo-knopf" href="{e(link)}">{name}</a>')
    knoepfe.append(f'<a class="abo-knopf" href="{e(antenna)}">In AntennaPod öffnen</a>')
    return f"""
<section class="abo" id="abo">
  <div class="abo-text">
    <p class="eyebrow">Kostenlos abonnieren</p>
    <h2>Keine Folge verpassen.</h2>
    <p>Mit einem Abo kommt jede neue Folge von selbst in deine Podcast-App. Ohne Anmeldung bei uns, ohne Werbung.</p>
  </div>
  <div class="abo-wege">
    <div class="abo-knoepfe">{''.join(knoepfe)}</div>
    <p class="feed-titel">Feed-Adresse für jede andere Podcast-App</p>
    <div class="feed-zeile">
      <code id="feed-adresse">{e(feed)}</code>
      <button class="feed-kopieren" type="button" data-kopieren="feed-adresse">Kopieren</button>
    </div>
  </div>
</section>
"""


HINWEIS_INHALT = ("<b>Hinweis zu den Inhalten:</b> „Kopf auf Umwegen“ erzählt Wissen unterhaltsam und manchmal vereinfacht. "
                  "Wir recherchieren sorgfältig und lassen die Fakten von Menschen prüfen. Trotzdem können sich Fehler "
                  "einschleichen, und manches Wissen ändert sich mit der Zeit. Die Folgen sind keine Beratung, etwa zu "
                  "Gesundheit oder Recht. Wenn dir ein Fehler auffällt, schreib uns an "
                  '<a href="mailto:hello@pastfive.app">hello@pastfive.app</a>, dann korrigieren wir ihn.')

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.6-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>'


def folgen_karte(f, tiefe_bild="", neu=False):
    n = f["nummer"]
    return f"""
    <a class="folge" href="folge-{n:02d}/">
      <img src="{tiefe_bild}bilder/folge-{n:02d}.webp" alt="" width="600" height="600" loading="lazy">
      <span class="folge-text">
        <span class="folge-meta">{'<span class="neu">Neu</span>' if neu else ''}Folge {n} · {dauer_text(f['dauer_sekunden'])}</span>
        <span class="folge-titel">{e(f['titel'])}</span>
        <span class="folge-kurz">{e(ohne_hinweise(f['beschreibung']))}</span>
      </span>
    </a>"""


# ---------------------------------------------------------------- Seiten
def uebersicht(show, folgen):
    neu = folgen[-1]
    n_neu = neu["nummer"]
    karten = "".join(folgen_karte(f, neu=(f is neu)) for f in reversed(folgen))
    minuten = round(sum(f["dauer_sekunden"] for f in folgen) / len(folgen) / 60)
    return kopf("Kopf auf Umwegen – der Wissens-Podcast von pastfive",
                show["untertitel"] + ". Kostenlos, ohne Werbung, ohne Tracking.", 1, bild="show.webp") + f"""
<main>
<section class="pod-hero">
  <div class="wrap pod-hero-innen">
    <img class="pod-cover" src="bilder/show.webp" alt="Cover von Kopf auf Umwegen" width="600" height="600">
    <div class="pod-hero-text">
      <p class="eyebrow">Der Podcast von pastfive</p>
      <h1>{e(show['titel'])}</h1>
      <p class="pod-unter">{e(show['untertitel'])}.</p>
      <ul class="frei dunkel" aria-label="Unser Versprechen"><li><b>✓</b> Kostenlos</li><li><b>✓</b> Ohne Werbung</li><li><b>✓</b> Kein Tracking</li></ul>
      <div class="pod-aktionen">
        <a class="btn" href="folge-{n_neu:02d}/">{PLAY} Neueste Folge hören</a>
        <a class="btn rand" href="#abo">Abonnieren</a>
      </div>
    </div>
  </div>
</section>

<section class="wrap pod-teil">
  <div class="pod-worum">
    <div>
      <p class="eyebrow">Worum es geht</p>
      <p class="lead">{e(ohne_hinweise(show['beschreibung']))}</p>
    </div>
    <ul class="fakten">
      <li><b>{len(folgen)}</b><span>{'Folge' if len(folgen) == 1 else 'Folgen'}</span></li>
      <li><b>≈ {minuten}</b><span>Minuten pro Folge</span></li>
      <li><b>So.</b><span>neue Folgen am Sonntag</span></li>
    </ul>
  </div>
</section>

<section class="wrap pod-teil" id="folgen">
  <p class="eyebrow">Alle Folgen</p>
  <h2>Hör rein, wo du willst.</h2>
  <p class="pod-tipp">Jede Folge steht für sich – du kannst mit jeder anfangen.</p>
  <div class="folgen">{karten}
  </div>
</section>

<div class="wrap pod-teil">{abo_kasten(show)}
  <aside class="gut-zu-wissen">
    <h2>Gut zu wissen</h2>
    <p>{e(show['ki_hinweis'])}</p>
    <p>{HINWEIS_INHALT}</p>
  </aside>
</div>
</main>
""" + fuss(1)


def folgenseite(show, folgen, i):
    f = folgen[i]
    n = f["nummer"]
    kapitel = "".join(
        f'<li data-sek="{s}"><button type="button" class="zeit" data-sek="{s}">'
        f'<span class="zeit-wert">{e(k["zeit"])}</span><span class="zeit-titel">{e(k["titel"])}</span></button></li>'
        for k, s in zip(f["kapitel"], f["_sek"]))
    quellen = "".join(f'<li><a href="{e(q["url"])}" rel="noopener">{e(q["titel"])}</a></li>'
                      for q in f.get("quellen", []))
    absaetze = "".join(f"<p>{e(t)}</p>" for t in re.split(r"(?<=[.!?])\s+(?=Text, Stimme und Musik|Kein offizielles)",
                                                          f["beschreibung"]))
    nav = []
    if i > 0:
        v = folgen[i - 1]
        nav.append(f"""<a class="blatt" href="../folge-{v['nummer']:02d}/">
      <img src="../bilder/folge-{v['nummer']:02d}.webp" alt="" width="600" height="600" loading="lazy">
      <span><small>← Vorige Folge</small>{e(v['titel'])}</span></a>""")
    if i < len(folgen) - 1:
        w = folgen[i + 1]
        nav.append(f"""<a class="blatt weiter" href="../folge-{w['nummer']:02d}/">
      <span><small>Nächste Folge →</small>{e(w['titel'])}</span>
      <img src="../bilder/folge-{w['nummer']:02d}.webp" alt="" width="600" height="600" loading="lazy"></a>""")
    kapitel_daten = e(json.dumps([[s, k["titel"]] for k, s in zip(f["kapitel"], f["_sek"])], ensure_ascii=False))
    return kopf(f"{f['titel']} – Kopf auf Umwegen, Folge {n} | pastfive", ohne_hinweise(f["beschreibung"]), 2,
                bild=f"folge-{n:02d}.webp") + f"""
<main>
<section class="pod-hero folge-hero">
  <div class="wrap pod-hero-innen">
    <img class="pod-cover" src="../bilder/folge-{n:02d}.webp" alt="Cover von Folge {n}: {e(f['titel'])}" width="600" height="600">
    <div class="pod-hero-text">
      <p class="eyebrow"><a href="../">Kopf auf Umwegen</a> · Folge {n}</p>
      <h1>{e(f['titel'])}</h1>
      <p class="folge-daten">{dauer_text(f['dauer_sekunden'])} · {datum_text(f['_zeit'])}</p>
      <div class="spieler" data-dauer="{int(f['dauer_sekunden'])}" data-titel="{e(f['titel'])}"
           data-bild="../bilder/folge-{n:02d}.webp" data-kapitel="{kapitel_daten}">
        <audio id="spieler" controls preload="none" src="{AUDIO}/{e(f['audio'])}"></audio>
      </div>
      <a class="mp3" href="{AUDIO}/{e(f['audio'])}" download>MP3 herunterladen ({mb(f['dateigroesse_bytes'])})</a>
    </div>
  </div>
</section>

<div class="wrap narrow pod-teil folge-inhalt">
  <div class="lead">{absaetze}</div>

  <h2>Kapitel</h2>
  <ol class="kapitel">{kapitel}</ol>
""" + (f"""
  <h2>Quellen (Auswahl)</h2>
  <ul class="quellen">{quellen}</ul>
""" if quellen else "") + f"""
  <aside class="gut-zu-wissen"><p>{HINWEIS_INHALT}</p></aside>
</div>

<div class="wrap pod-teil">
  <nav class="blaettern" aria-label="Weitere Folgen">{''.join(nav)}</nav>
{abo_kasten(show)}
</div>
</main>
""" + fuss(2)


def startseiten_karte(show, folgen):
    neu = folgen[-1]
    return f"""<section class="section" id="podcast" style="padding-top:0">
    <div class="wrap">
      <p class="eyebrow">Unser werbefreier Podcast</p>
      <h2 style="margin-top:0">Zum Hören statt Spielen.</h2>
      <div class="pod-karte">
        <a class="pod-karte-bild" href="kopf-auf-umwegen/"><img src="kopf-auf-umwegen/bilder/show.webp" alt="Cover von Kopf auf Umwegen" width="600" height="600"></a>
        <div class="pod-karte-text">
          <span class="chips"><span class="chip ok">✓ Werbefrei</span><span class="chip">Podcast</span><span class="chip">{len(folgen)} {'Folge' if len(folgen) == 1 else 'Folgen'}</span><span class="chip">Deutsch</span></span>
          <h3><a href="kopf-auf-umwegen/">{e(show['titel'])}</a></h3>
          <p>{e(show['untertitel'])}. Rund zwanzig Minuten pro Folge, zum Staunen und Lachen – für Jugendliche und alle, die neugierig geblieben sind.</p>
          <a class="pod-karte-neu" href="kopf-auf-umwegen/folge-{neu['nummer']:02d}/">
            <img src="kopf-auf-umwegen/bilder/folge-{neu['nummer']:02d}.webp" alt="" width="600" height="600" loading="lazy">
            <span><small>Neueste Folge · {neu['nummer']}</small>{e(neu['titel'])}</span>
            <span class="pod-karte-play" aria-hidden="true">{PLAY}</span>
          </a>
          <a class="more" href="kopf-auf-umwegen/">Alle Folgen und Abo →</a>
        </div>
      </div>
    </div>
  </section>"""


# ---------------------------------------------------------------- Feed
def feed(show, folgen):
    feed_url = f"{SEITE}/{show['kurz']}/feed.xml"
    podcast_guid = uuid.uuid5(uuid.UUID("ead4c236-bf58-58c6-a2c6-a6b28d128cb6"),
                              feed_url.split("://", 1)[1])
    items = []
    for f in reversed(folgen):
        n = f["nummer"]
        seite = f"{adresse(show)}folge-{n:02d}/"
        items.append(f"""    <item>
      <title>{e(f['titel'])}</title>
      <link>{seite}</link>
      <guid isPermaLink="false">{e(f['guid'])}</guid>
      <pubDate>{format_datetime(f['_zeit'])}</pubDate>
      <description><![CDATA[{f['shownotes_html']}]]></description>
      <enclosure url="{AUDIO}/{e(f['audio'])}" length="{int(f['dateigroesse_bytes'])}" type="audio/mpeg"/>
      <itunes:duration>{int(f['dauer_sekunden'])}</itunes:duration>
      <itunes:episode>{n}</itunes:episode>
      <itunes:episodeType>full</itunes:episodeType>
      <itunes:image href="{AUDIO}/{e(f['cover'])}"/>
      <itunes:explicit>false</itunes:explicit>
      <podcast:chapters url="{seite}kapitel.json" type="application/json+chapters"/>
    </item>""")
    zuletzt = format_datetime(folgen[-1]["_zeit"])
    cover = f"{AUDIO}/{show['cover']}"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"
  xmlns:podcast="https://podcastindex.org/namespace/1.0"
  xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{e(show['titel'])}</title>
    <link>{adresse(show)}</link>
    <atom:link href="{feed_url}" rel="self" type="application/rss+xml"/>
    <description>{e(show['beschreibung'])}</description>
    <language>{show['sprache']}</language>
    <copyright>{e(show['copyright'])}</copyright>
    <lastBuildDate>{zuletzt}</lastBuildDate>
    <pubDate>{zuletzt}</pubDate>
    <image>
      <url>{cover}</url>
      <title>{e(show['titel'])}</title>
      <link>{adresse(show)}</link>
    </image>
    <itunes:author>{e(show['autor'])}</itunes:author>
    <itunes:owner>
      <itunes:name>{e(show['autor'])}</itunes:name>
      <itunes:email>{e(show['email'])}</itunes:email>
    </itunes:owner>
    <itunes:image href="{cover}"/>
    <itunes:category text="{e(show['kategorie'])}"/>
    <itunes:explicit>{'true' if show['explicit'] else 'false'}</itunes:explicit>
    <itunes:type>{show['typ']}</itunes:type>
    <podcast:locked owner="{e(show['email'])}">yes</podcast:locked>
    <podcast:guid>{podcast_guid}</podcast:guid>
{chr(10).join(items)}
  </channel>
</rss>
"""


def kapitel_json(f):
    return json.dumps({"version": "1.2.0", "chapters": [
        {"startTime": s, "title": k["titel"]} for k, s in zip(f["kapitel"], f["_sek"])]},
        ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- Ablauf
def main():
    show, folgen = laden()
    if sys.argv[1:] == ["--faellig"]:
        print(len(folgen))
        return
    if len(sys.argv) != 2:
        fehler("Aufruf: podcast.py <Zielordner>  oder  podcast.py --faellig")
    ziel = sys.argv[1]
    if not folgen:
        print("Podcast: noch keine Folge erschienen – es wird nichts gebaut.")
        return
    if os.environ.get("PODCAST_DATEIEN_PRUEFEN") == "1":
        dateien_pruefen(show, folgen)
    basis = os.path.join(ziel, show["kurz"])
    os.makedirs(basis, exist_ok=True)

    import xml.etree.ElementTree as ET
    xml = feed(show, folgen)
    ET.fromstring(xml.encode("utf-8"))  # wirft einen Fehler, wenn der Feed kaputt ist
    schreiben(os.path.join(basis, "feed.xml"), xml)
    schreiben(os.path.join(basis, "index.html"), uebersicht(show, folgen))
    for i, f in enumerate(folgen):
        ordner = os.path.join(basis, f"folge-{f['nummer']:02d}")
        os.makedirs(ordner, exist_ok=True)
        schreiben(os.path.join(ordner, "index.html"), folgenseite(show, folgen, i))
        schreiben(os.path.join(ordner, "kapitel.json"), kapitel_json(f))

    start = os.path.join(ziel, "index.html")
    with open(start, encoding="utf-8") as fh:
        s = fh.read()
    if "<!-- PODCAST-KARTE -->" not in s:
        fehler("Startseite: Platzhalter <!-- PODCAST-KARTE --> fehlt.")
    s = s.replace("<!-- PODCAST-KARTE -->", startseiten_karte(show, folgen))
    s = s.replace("<!-- PODCAST-NAV -->", '<a href="kopf-auf-umwegen/">Podcast</a>')
    schreiben(start, s)
    print(f"Podcast: {len(folgen)} Folge(n) gebaut, neueste: Folge {folgen[-1]['nummer']} „{folgen[-1]['titel']}“.")


def dateien_pruefen(show, folgen):
    """Fragt bei audio.pastfive.app nach, ob jede erschienene Datei da ist (MP3: auch die genaue Größe)."""
    import time
    import urllib.request

    def groesse(pfad):
        url = f"{AUDIO}/{pfad}"
        for versuch in range(4):
            try:
                req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "pastfive-pruefung"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    return int(r.headers.get("Content-Length", "-1"))
            except Exception as e:  # noqa: BLE001
                letzter = e
                time.sleep(5 * (versuch + 1))
        fehler(f"{url} ist nicht erreichbar ({letzter}). Ist die Datei auf R2 hochgeladen?")

    if groesse(show["cover"]) <= 0:
        fehler(f"Show-Cover {show['cover']} ist leer.")
    for f in folgen:
        g = groesse(f["audio"])
        if g != f["dateigroesse_bytes"]:
            fehler(f"Folge {f['nummer']}: MP3 auf R2 hat {g} Bytes, in der Liste stehen {f['dateigroesse_bytes']}.")
        if groesse(f["cover"]) <= 0:
            fehler(f"Folge {f['nummer']}: Cover {f['cover']} ist leer.")
    print(f"Podcast: alle {len(folgen)} MP3s und Cover auf audio.pastfive.app gefunden, Größen stimmen.")


def schreiben(pfad, text):
    with open(pfad, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
