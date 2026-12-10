# Capoeira Songbook

A personal Capoeira songbook: ladainhas, louvações and corridos in Portuguese with English translations, a print edition and a few practice recordings.

- Website: https://d80harri.github.io/capoeira-songbook/
- Print edition: [capoeira-songbook-print.pdf](capoeira-songbook-print.pdf)

## Lied hinzufügen

1. Auf GitHub den Ordner `songs/` öffnen, **Add file → Create new file**.
2. Dateiname: der Titel in Kleinbuchstaben mit Bindestrichen, z. B. `parana-e.md`.
3. Den Inhalt von [`songs/_vorlage.md`](songs/_vorlage.md) einfügen und ausfüllen.
4. **Commit changes**. Etwa eine Minute später ist das Lied online.

Regeln für die Datei:

- `type`: `ladainha`, `louvacao` oder `corrido` (Standard).
- Jede Strophe beginnt mit `## <Bezeichnung>`, z. B. `## Solo` oder `## Coro`. Strophen, deren Bezeichnung mit „Coro“ beginnt, werden als Chor hervorgehoben; mit `[chorus]` oder `[solo]` am Ende der Zeile lässt sich das umstellen.
- Eine Liedzeile: `Portugiesisch | English`. Ohne `|` erscheint die Zeile ohne Übersetzung.
- `## Notes` (oder `## Notes: Eigener Titel`) für Bedeutung und Hintergrund. Absätze durch eine Leerzeile trennen; Zeilen mit ` | ` werden als Liedzeilen dargestellt.
- Optional im Kopf: `youtube:`, `link: Text | URL` (mehrfach möglich), `audio:` und `video:` mit einer Datei aus `audio/`.
- Ein Lied ohne Text wird nicht veröffentlicht: Der Build bricht dann mit einer Fehlermeldung ab (zu sehen unter **Actions**).

## Technik

`build.py` erzeugt `index.html` aus `template.html` und allen Dateien in `songs/` (Dateien mit `_` am Anfang werden übersprungen). Die GitHub Action `.github/workflows/pages.yml` führt das bei jedem Push aus und veröffentlicht die Seite. Lokal: `python3 build.py`, dann `index.html` im Browser öffnen.
