# Plan: Capoeira Songbook veröffentlichen (2026-12-10)

- [x] Repo lokal aufbauen (index.html, audio/, Druck-PDF, README)
- [x] Seite lokal im Browser prüfen (34 Lieder, 4 Aufnahmen laden ohne Fehler)
- [x] Freigabe für öffentliches Repo einholen (Harald, 2026-12-10)
- [x] Repo auf GitHub anlegen, pushen, Pages aktivieren
- [x] Live-Seite prüfen, Vault verlinken

## Review
- Öffentliches Repo d80harri/capoeira-songbook angelegt, `main` gepusht, Pages aus `main` / root.
- Die GitHub-API lieferte beim Aktivieren von Pages zunächst mehrfach HTTP 500, ein späterer Versuch hat funktioniert (201).
- Geprüft: Build-Status `built`, https://d80harri.github.io/capoeira-songbook/ liefert 200, 34 Lieder, alle 4 Aufnahmen laden im Browser ohne Fehler.
- Im Vault verlinkt aus `2) Areas/!health-and-movement/archive/20261210 (Project) Capoeira Songbook.md`.

# Plan: Liedverzeichnis (2026-12-10)

- [x] Vault nach weiteren Liedern durchsuchen (2 eigene Notizen, 5 Liedsammlungen als PDF)
- [x] Titel nach Typ zählen, Dubletten und vorhandene Songbook-Lieder abziehen
- [x] Seite `songs.html` (nur Titel, Typ, Quelle, Link zur Suche auf lalaue.com), verlinkt aus `index.html`
- [x] Lokal geprüft: 610 Titel, Suche und Typfilter funktionieren
- [x] Pushen und live prüfen

## Review
- Liedtexte aus den Sammlungen werden nicht übernommen (nur Titel). 610 Titel: 113 Ladainhas, 472 Corridos und Quadras, 19 Maculelê, 6 Samba de roda.
- Dubletten-Erkennung über die ersten 3 Wörter ohne Ausrufe (ê, iê, ai …); Schreibvarianten können vereinzelt doppelt bleiben oder ein Songbook-Lied noch einmal auftauchen (z. B. „Apanha a Laranja“).

# Plan: Lieder einfach hinzufügen (2026-12-10, zur Abstimmung)

Ziel: Die Seite zeigt nur Lieder mit Text. Ein neues Lied = eine neue Datei, sonst nichts.

- [ ] Liedverzeichnis `songs.html` und den Link „Song index“ wieder entfernen (Seite = die 34 Lieder)
- [ ] Ordner `songs/` mit einer Datei pro Lied (Format siehe unten)
- [ ] Die 34 vorhandenen Lieder per Skript aus `index.html` in `songs/*.md` umwandeln (mechanisch, nichts von Hand)
- [ ] `build.py` erzeugt `index.html` aus `songs/` (gleiches Aussehen, Inhaltsverzeichnis, Suche, Filter, alphabetisch je Typ)
- [ ] Prüfen: neu erzeugte Seite enthält denselben Text wie die alte (Textvergleich), Aufnahmen laufen
- [ ] GitHub Action: bei jedem Push `build.py` ausführen und die Seite veröffentlichen (Pages auf „GitHub Actions“ umstellen)
- [ ] `songs/_vorlage.md` und Anleitung im README
- [ ] Testlied über die GitHub-Weboberfläche anlegen, live prüfen, wieder löschen

Dateiformat `songs/<name>.md`:

    ---
    title: Titel des Lieds
    type: corrido            # ladainha | louvacao | corrido
    youtube: https://…       # optional
    audio: audio/datei.m4a   # optional
    ---

    ## Solo
    Portugiesische Zeile | English line
    Zeile ohne Übersetzung

    ## Coro
    …

    ## Notes
    Freitext zur Bedeutung (optional)
