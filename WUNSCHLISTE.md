# Wunschliste – Website

Ideen und Aufgaben, die vorgemerkt sind, aber noch warten können.

## Offen

1. **⏰ Schlüssel `GAMES_TOKEN` und `HOMEPAGE_TOKEN` erneuern bis ca. 20.02.2027** (90 Tage ab 22.11.2026) – Anleitung: ANLEITUNG-WEBSITE.md → Wartung.
2. **Entstehungsnotiz beim Tierpark** – Vorschlag steht, bei Bedarf selbst anpassen.
3. **Neuigkeiten-Seite („Tagebuch“)** – kurze Einträge, was sich bei den Spielen tut. Erst später, wenn es mehr zu erzählen gibt.
4. **Google-Play-Eintrag** vorbereiten: Store-Texte, Feature-Grafik (1024×500), Screenshots, Altersfreigabe-Fragebogen,
    „Datensicherheit“-Formular (Antwort: keine Daten erhoben/geteilt). Für neue private Entwicklerkonten verlangt
    Google einen geschlossenen Test mit mehreren Testern über 14 Tage. Play-Store-Symbol liegt in `assets/brand/`.
5. **Geld für die Kosten** (optional): kleiner einmaliger Kaufpreis im Play Store oder freiwilliger „Unterstützen“-Knopf.
    Achtung: Dann ändern sich Impressum-Pflichten und ggf. Steuerthemen.
6. **Teilen-Vorschau** (Bild + Text, wenn der Link z. B. in WhatsApp geteilt wird) – Open-Graph-Bild 1200×630.
7. **QR-Code** zur Download-Seite (praktisch zum Weitergeben an Familie und Freunde).
8. **Podcast: Sonntags-Wecker einrichten** (Vorrang, nach dem 20.12.) – Cloudflare-Worker mit Zeitplan Sonntag 07:00 Wien,
    stößt „Website veröffentlichen“ an; dazu GitHub-Schlüssel nur „Actions: Read and write“ für Homepage.
    Der Ablauf für neue Folgen ist festgelegt: siehe ANLEITUNG-PODCAST.md.
9. **Podcast: Transkripte** – am besten im Chat-Projekt aus dem Skript mit erstellen (mit Zeitmarken, VTT);
    dann als `podcast:transcript` im Feed und als Text auf der Folgenseite. Die ersten 11 Folgen nachziehen.
10. **Podcast: weitere Dienste** – z. B. Deezer, YouTube Music (nur Feed-Adresse einreichen). Niedrige Priorität.
11. **DMARC-Eintrag** für pastfive.app (DNS bei Cloudflare), damit Mails von hello@pastfive.app seltener im Spam landen.

## Erledigt

- Podcast „Kopf auf Umwegen“ (16.12.2026): eigener Bereich mit Player, Feed, Impressum/Datenschutz ergänzt,
  eingereicht bei Podcast Index, Spotify, Amazon Music und Apple Podcasts; DNS zu Cloudflare, Dateien auf R2.
  Startseite und alle Seiten mit einheitlichen Schriftgrößen (Stufen in style.css unter :root).

- Sofort-Anstoß: Spiele-Releases starten „Website veröffentlichen“ selbst (Schlüssel HOMEPAGE_TOKEN), die Stunden-Uhr bleibt als Reserve.

- Tierpark-App sucht Updates fest unter https://pastfive.app/download/tierpark/version.json (seit 1.1.14).

- Bildschirmfotos beider Spiele (DE/EN) kommen automatisch aus den Releases; Tribora ist zweisprachig.

- Website online unter https://pastfive.app (OVH-DNS, GitHub Pages, HTTPS); Downloads beider Spiele laufen.
- Englische Neuerungen (notes_en/title_en) werden auf der englischen Seite angezeigt.

- Impressum und Datenschutz ausgefüllt (Name, Wohnort, hello@pastfive.app; E-Mail bei OVH).

- Automatik: neue Versionen von Tierpark und Tribora kommen stündlich auf die Website, mit Signaturprüfung.
- Tribora-Seite (DE/EN) mit echtem App-Symbol, Beschreibung, Entstehungsnotiz, Etikett (ab 12), Download.
- Name **pastfive**, Slogan **just play** (DE + EN), Domain **pastfive.app**, Logo „Abendsonne“ (Variante A).
- Website im neuen Stil: ruhig, modern, erwachsen; Startseite mit „Warum pastfive?“ und Versprechen;
  Tierpark-Seite mit Entstehungsnotiz, Ehrlich-Etikett, Download und Installationsanleitung;
  Datenschutz und Impressum – jeweils Deutsch und Englisch; automatische Veröffentlichung über GitHub Pages.
