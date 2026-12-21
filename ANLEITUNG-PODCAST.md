# Neue Podcast-Folge veröffentlichen – „Kopf auf Umwegen“

So kommt eine neue Folge (oder mehrere auf einmal) auf pastfive.app und zu Apple, Spotify, Amazon und Co.
Vier Schritte – zwei davon machst du, zwei laufen über Claude bzw. automatisch.

---

## 1. Im Chat-Projekt (du mit Claude im Chat)

Wie bei den ersten 11 Folgen entsteht dort alles:

- Skript, Prüfung, **Vertonung (MP3)**
- **Cover** als JPG, 3000 × 3000 Pixel, unter 500 KB
- **Beschreibung**, **Shownotes** (mit KI-Hinweis), **Kapitel** (Zeit + Titel), **Quellen** (Titel + https-Link)
- **Dauer in Sekunden** und **Dateigröße in Bytes** der MP3

**Dateinamen** – bitte gleich so benennen lassen (nur Kleinbuchstaben, keine Leerzeichen, zweistellige Nummer):

| Was | Name |
|---|---|
| Ton | `folge-12.mp3` |
| Cover | `folge-12.jpg` |

Am Ende die **Folgenliste** (JSON-Datei, gleicher Aufbau wie bisher) in Google Drive in den Ordner **`Potcast`** legen.

## 2. Hochladen zu Cloudflare (du, ein paar Minuten)

1. dash.cloudflare.com → **R2** → Bucket **`pastfive-podcast`** → Ordner **`kopf-auf-umwegen`**
2. MP3s und Cover der neuen Folgen hineinziehen (**Upload**).
3. Fertig – nichts weiter einstellen. Die Dateien sind dann unter
   `https://audio.pastfive.app/kopf-auf-umwegen/folge-12.mp3` erreichbar.

> Warum nicht über Drive? Claude kann aus Google Drive nur Dateien bis 10 MB holen, die MP3s haben rund 27 MB.
> Und der Chat selbst kann nicht zu Cloudflare hochladen (kein Zugang, kein sicherer Platz für den Schlüssel).

## 3. Hier im Code-Bereich: „Neue Folgen sind da“ (Claude)

In einer Claude-Code-Sitzung mit dem Projekt **Homepage** einfach schreiben: **„Neue Folgen sind da“**. Claude

1. liest die Folgenliste aus Drive und prüft sie (Pflichtfelder, Links nur https, Kapitel, Länge der Shownotes),
2. prüft die Dateien auf audio.pastfive.app (vorhanden, genaue Größe, Dauer passt, Cover in Ordnung),
3. macht die kleinen Web-Cover (`kopf-auf-umwegen/bilder/folge-NN.webp`),
4. trägt die Folgen in `podcast/kopf-auf-umwegen.json` ein – verteilt auf die **nächsten freien Sonntage, 07:00 Uhr**
   (4 neue Folgen = die nächsten 4 Sonntage),
5. zeigt dir eine **Vorschau** und stellt sie nach deinem OK auf GitHub (main).

Beschreibungen und Shownotes werden **unverändert** übernommen. Titel im Feed ohne „Folge NN:“.

## 4. Erscheinen (automatisch)

- Jeden **Sonntag um 07:01** stößt der **Wecker bei Cloudflare** (Worker `pastfive-sonntag`) „Website veröffentlichen“ an.
  Die fällige Folge erscheint dann auf pastfive.app und im Feed – vorher prüft der Ablauf noch einmal, ob die MP3
  vollständig auf R2 liegt (sonst geht nichts online).
- Apple Podcasts, Spotify, Amazon Music und AntennaPod holen neue Folgen selbst aus dem Feed (Minuten bis Stunden).
- **Notfall:** Ist eine Folge nicht erschienen → github.com → Repo **Homepage** → **Actions** →
  **„Website veröffentlichen“** → **Run workflow**.

> Der Wecker läuft seit 21.12.2026 (erster echter Einsatz 27.12.). Er startet sonntags zweimal, um 05:01 und 06:01 UTC –
> einer davon ist immer 07:01 bei uns (Sommer- bzw. Winterzeit); ein Lauf ohne fällige Folge ändert nichts.
> Das Programm steht zum Nachlesen in `podcast/cloudflare-sonntags-zeitgeber.js`.

---

## Einmalig eingerichtet (21.12.2026)

- [x] **GitHub-Schlüssel** „Sonntags-Zeitgeber (Cloudflare)“: Fine-grained Token, nur Repo Homepage,
      „Actions: Read and write“, gültig etwa ein Jahr (**rechtzeitig erneuern**, Erinnerung ist gesetzt).
- [x] **Sonntags-Wecker** bei Cloudflare: Workers & Pages → `pastfive-sonntag`; Schlüssel als Geheimnis `GITHUB_TOKEN`,
      Cron-Trigger `1 5 * * SUN` und `1 6 * * SUN`.

**Schlüssel erneuern:** GitHub → Profilbild → Settings → Developer settings → Personal access tokens →
Fine-grained tokens → „Sonntags-Zeitgeber (Cloudflare)“ → **Regenerate token** → neuen Schlüssel kopieren →
Cloudflare → Workers & Pages → `pastfive-sonntag` → Settings → Variables and Secrets → `GITHUB_TOKEN` → bearbeiten,
einfügen, speichern.

## Wichtige Adressen (nie ändern)

- Feed: `https://pastfive.app/kopf-auf-umwegen/feed.xml`
- Seite: `https://pastfive.app/kopf-auf-umwegen/` · Folgen: `…/folge-NN/`
- Dateien: `https://audio.pastfive.app/kopf-auf-umwegen/folge-NN.mp3` und `.jpg`, Show-Cover `show.jpg`
- GUID jeder Folge: `kopf-auf-umwegen-folge-NN` (nie ändern, sonst erscheint die Folge in den Apps doppelt)

## Später (Wunschliste)

- **Transkripte** – am besten gleich im Chat-Projekt aus dem Skript mit erstellen (mit Zeitmarken, VTT).
- Weitere Dienste (Deezer, YouTube Music) · DMARC-Eintrag für die E-Mail.
