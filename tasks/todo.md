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
