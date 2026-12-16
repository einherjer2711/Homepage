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
  Stunden) – bis der eigene Zeitgeber steht, wird der Lauf zum Termin von Hand angestoßen.
- **Produktion (geplant, wird gerade eingerichtet):** Folgen entstehen gemeinsam mit Claude im Chat (Skript, Vertonung),
  Claude legt Dateien ab (R2), trägt sie in die JSON ein und veröffentlicht über GitHub. Mehrere Folgen auf einmal werden
  auf die folgenden Sonntage verteilt; ein eigener, pünktlicher Zeitgeber stößt die Veröffentlichung an.
