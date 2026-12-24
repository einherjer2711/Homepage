# pastfive – Website (Notizen für Claude)

Der Besitzer ist kein Programmierer: immer **Deutsch**, einfach erklären, vor größeren Umbauten erst besprechen
(nicht vorpreschen). Offene Ideen kommen in `WUNSCHLISTE.md`.

## Festgelegt
- **Label:** pastfive (immer klein, zusammen) – ohne Gesicht/Namen. **Slogan:** „just play“ (auch auf der deutschen Seite).
- **Domain:** pastfive.app (Domain + E-Mail bei OVHcloud inkl. „Starter E-Mail“, Auto-Verlängerung AN; Website auf GitHub Pages).
- **Leitgedanke:** Spiele, die einfach Spiele sind – keine Werbung, keine Käufe im Spiel, keine Daten, offline.
  Gefühl: Pause, kein Druck, keine Pflicht. **Keine Kinderspiel-Seite** – ruhig, modern, erwachsen.
- **Logo:** „Abendsonne“ Variante A (`assets/logo.svg`), Farben Orange #f2762e / #ffa24a, Dunkel #1f1b2e.
- **Schriften:** Outfit (Überschriften), Manrope (Text), lokal in `assets/fonts/` (kein Google-Server).
- **Pro Spiel:** Entstehungsnotiz, **Ehrlich-Etikett** (muss immer stimmen!), Screenshots, Download, Anleitung.
- **Spiele:** Tierpark Sonnenhügel (`zoo-game`, ab 6, DE/EN, Update-Check) und Tribora (`epochen-game`, ab 12,
  DE/EN, Update-Check seit 1.19) und Minispiele (`Minispiele`, 22 Minispiele, ab 8, DE/EN, Hochformat) und
  Durchblick (`durchblick-game`, Rätselabenteuer-Reihe, Fall 1 „Die Eule von Glockenbrunn“, Fall 2 „Die Spur unter Hollenau“ (ab 1.5), ab 12, **nur Deutsch** – keine EN-Seite, Hochformat).
  Alle Android 7+, alle Internet nur für die Update-Prüfung. Alle zusätzlich fürs iPhone (iOS 16+, im Browser).
- **Automatik:** `.github/workflows/pages.yml` wird von den Spiele-Releases angestoßen (Secret `HOMEPAGE_TOKEN` in
  den Spiele-Repos; Stunden-Uhr nur Reserve, springt nicht zuverlässig an) und holt die neuesten APKs (Secret `GAMES_TOKEN`,
  nur Lesen), prüft die Signatur, veröffentlicht unter `download/tierpark/` und `download/tribora/`;
  Bildschirmfotos kommen ebenfalls aus den Releases (`screens/…`, als WebP verkleinert).
  Diese Adressen nie ändern – die Tierpark-App nutzt `download/tierpark/version.json` für den Update-Check.
- **Spiele-Liste:** `spiele.json` (ein Eintrag pro Spiel) – der Ablauf liest daraus Repo, APK, Fingerabdruck, Bilder.
- **iPhone:** Spiele mit `"webapp": true` laufen zusätzlich im Browser unter `pastfive.app/<kurz>/spielen/`
  (Paket `Web-App.zip` aus dem Spiel-Release; Spielerinnen und Spieler legen es am iPhone auf den Home-Bildschirm).
  Kein App Store. Derzeit: Minispiele, Tierpark, Tribora, Durchblick. Adresse nie ändern (Spielstand und Offline-Speicher hängen daran).
- **Neues Spiel:** entsteht aus dem Repo `spiel-vorlage` (Anleitung dort: `ANLEITUNG-NEUES-SPIEL.md`, Teil „Website“).
- **Tagebuch/Neuigkeiten-Seite:** vorerst bewusst weggelassen.

## Podcast „Kopf auf Umwegen“ (seit 16.12.2026)
- **Was:** Wissens-Podcast von pastfive, nur Deutsch, ~20 Min pro Folge, „für Jugendliche und alle, die neugierig
  geblieben sind“. Autor/Owner „pastfive“, hello@pastfive.app, © 2026 pastfive, Kategorie Science (Spotify: Educational),
  explicit false, episodic. Text, Stimme und Musik mit KI, Fakten von Menschen geprüft (Hinweis steht in jeder Folge).
  **Beschreibungen und Shownotes werden unverändert übernommen.** Titel im Feed ohne „Folge NN:“ (Nummer in itunes:episode).
- **Adressen (nie ändern):** Seite `pastfive.app/kopf-auf-umwegen/`, Folgen `…/folge-NN/`,
  **Feed `https://pastfive.app/kopf-auf-umwegen/feed.xml`** (bei Apple, Spotify, Amazon, Podcast Index eingereicht),
  GUIDs `kopf-auf-umwegen-folge-NN`, Dateien `https://audio.pastfive.app/kopf-auf-umwegen/folge-NN.mp3|.jpg` und `show.jpg`.
- **Speicher:** MP3s und große Cover (3000×3000 JPG) liegen NICHT im Repo, sondern in Cloudflare R2
  (Bucket `pastfive-podcast`, EU, eigene Domain audio.pastfive.app, öffentliche r2.dev-Adresse aus).
  Im Repo nur kleine Web-Cover (`kopf-auf-umwegen/bilder/*.webp`, 600 px).
- **DNS:** seit 15.12.2026 bei Cloudflare (Domain + E-Mail bleiben bei OVH). GitHub-Pages-Einträge „DNS only“ (graue Wolke),
  audio.pastfive.app über Cloudflare (orange). DNSSEC derzeit aus.
- **Daten:** `podcast/kopf-auf-umwegen.json` (Show + eine Zeile pro Folge, `erscheint` = Wiener Zeit).
  `.github/scripts/podcast.py` baut beim Veröffentlichen Feed, Übersicht, Folgenseiten, `kapitel.json` und die
  Startseiten-Karte (Platzhalter `<!-- PODCAST-KARTE -->`/`<!-- PODCAST-NAV -->` in index.html). Nur fällige Folgen erscheinen;
  vorher prüft es, ob MP3 (genaue Bytezahl) und Cover auf audio.pastfive.app liegen – sonst geht nichts online.
  Player/Kapitel/Kopieren: `assets/podcast.js` (lädt die MP3 erst beim Abspielen). Stil: Block „Podcast“ in `assets/style.css`.
- **Abo-Knöpfe:** `show.abo` (apple/spotify/amazon) in der JSON; leere Links = kein Knopf. AntennaPod + Feed kopieren immer.
- **Recht:** Impressum (Grundlegende Richtung + Hinweis zu den Inhalten) und Datenschutz (Abschnitt 3: R2/Cloudflare,
  Fehlerberichte/NEL, Player, Plattformen, Abo-Knöpfe) sind auf den Podcast angepasst (DE + EN).
- **Erscheinen:** neue Folgen sonntags 07:00 (Wien). Die GitHub-Stunden-Uhr ist unzuverlässig (läuft teils nur alle paar
  Stunden) – darum stößt seit 21.12.2026 der Cloudflare-Worker `pastfive-sonntag` den Lauf an (siehe Punkt 4 unten).
- **Neue Folgen (festgelegt 16.12.2026, Anleitung: `ANLEITUNG-PODCAST.md`):**
  1. Im **Chat-Projekt** (claude.ai) entstehen Skript, MP3, Cover, Beschreibung, Shownotes, Kapitel, Quellen;
     Dateien heißen `folge-NN.mp3`/`folge-NN.jpg`; die **Folgenliste (JSON)** kommt in Google Drive, Ordner `Potcast`.
  2. Der Besitzer lädt MP3s + Cover selbst in R2 hoch (Bucket `pastfive-podcast`, Ordner `kopf-auf-umwegen`) –
     Claude kann aus Drive nur ≤ 10 MB holen, der Chat kann nicht zu R2.
  3. „Neue Folgen sind da“ → Claude (Code): Folgenliste aus Drive lesen und prüfen, Dateien auf audio.pastfive.app prüfen
     (Größe, Dauer mit ffprobe, Cover), WebP-Cover bauen, Folgen in die JSON eintragen und auf die **nächsten freien
     Sonntage 07:00** verteilen, Vorschau zeigen, nach Freigabe auf main.
  4. Der **Cloudflare-Worker `pastfive-sonntag`** (seit 21.12.2026) stößt „Website veröffentlichen“ an:
     Cron `1 5 * * SUN` und `1 6 * * SUN` (UTC, eins davon ist immer 07:01 Wien), GitHub-Token „Sonntags-Zeitgeber
     (Cloudflare)“ nur Repo Homepage + Actions write, als Worker-Geheimnis `GITHUB_TOKEN` (läuft ca. 20.12.2027 ab).
     Kopie des Codes: `podcast/cloudflare-sonntags-zeitgeber.js`. Folgen daher immer auf Sonntag 07:00 terminieren.
  Transkripte sollen später im Chat-Projekt mit entstehen (Wunschliste).

## Sicherungen
- **Geburtstagskarte „Candlelight“ (Nov. 2026):** private, versteckte Geburtstagsseite mit Kerze, Spieluhr-Musik, Brief,
  Kuvert und Countdown; war 26.11.–23.12.2026 online, dann entfernt. Wiederherstellen aus dem Verlauf:
  `git show abc9315 --stat` bzw. `git checkout abc9315 -- fuer-dich-brwzkk` (Ordner nie wieder unter diesem Namen veröffentlichen,
  für einen neuen Anlass neuen zufälligen Namen wählen). Druckvorlagen mit QR-Code (A6, A4, Faltkarten) nur in der
  ZIP-Sicherung des Besitzers („Sicherung-Geburtstagskarte-2026.zip“) und in der privaten Vorschau auf claude.ai.
