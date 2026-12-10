#!/usr/bin/env python3
"""Baut index.html aus template.html und den Liedern in songs/*.md.

Aufruf: python3 build.py
Format einer Lied-Datei: siehe songs/_vorlage.md und README.md.
"""
import html
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent
SONGS = ROOT / "songs"

# type in der Datei -> (Gruppe auf der Seite, Kopfzeile, Anker)
TYPES = {
    "ladainha": ("Ladainhas", "SONG FAMILY", "category-ladainhas"),
    "louvacao": ("Louvações / chulas", "SONG FAMILY", "category-louvacoes-chulas"),
    "corrido": ("Songs", "ALL OTHER SONGS", "category-songs"),
}
AUDIO_TYPES = {".m4a": "audio/mp4", ".mp4": "audio/mp4", ".ogg": "audio/ogg", ".mp3": "audio/mpeg", ".wav": "audio/wav"}


def fold(text):
    return unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()


def esc(text):
    return html.escape(text, quote=False)


def attr(text):
    return html.escape(text, quote=True)


class SongError(Exception):
    pass


def parse(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        raise SongError("Die Datei muss mit einem Block zwischen zwei Zeilen '---' beginnen.")
    meta = {"link": []}
    for line in m.group(1).splitlines():
        line = re.sub(r"\s+#.*$", "", line).strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise SongError(f"Zeile im Kopf ohne ':': {line}")
        key, value = (x.strip() for x in line.split(":", 1))
        if key == "link":
            if "|" not in value:
                raise SongError(f"link braucht 'Text | URL': {value}")
            label, url = (x.strip() for x in value.split("|", 1))
            meta["link"].append((label, url))
        elif key == "youtube":
            meta["link"].append(("YouTube", value))
        else:
            meta[key] = value
    if not meta.get("title"):
        raise SongError("title fehlt.")
    song_type = meta.get("type", "corrido").lower()
    if song_type not in TYPES:
        raise SongError(f"type muss ladainha, louvacao oder corrido sein, nicht '{song_type}'.")
    meta["type"] = song_type

    blocks, current = [], None
    for raw in m.group(2).splitlines():
        line = raw.rstrip()
        h = re.match(r"^##\s+(.*)$", line)
        if h:
            label = h.group(1).strip()
            notes = re.match(r"^notes?\s*(?::\s*(.*))?$", label, re.I)
            if notes:
                current = {"kind": "notes", "title": notes.group(1) or "Meaning / song notes", "items": [], "para": []}
            else:
                chorus = label.lower().startswith("coro")
                if label.endswith("[chorus]"):
                    label, chorus = label[: -len("[chorus]")].strip(), True
                if label.endswith("[solo]"):
                    label, chorus = label[: -len("[solo]")].strip(), False
                current = {"kind": "stanza", "label": label, "chorus": chorus, "lines": []}
            blocks.append(current)
            continue
        if current is None:
            if line.strip():
                raise SongError("Text vor der ersten Überschrift (z. B. '## Solo').")
            continue
        if current["kind"] == "notes":
            # In Notizen: Zeilen mit " | " sind Liedzeilen (z. B. Varianten), sonst Absätze
            if " | " in line:
                if current["para"]:
                    current["items"].append(("p", " ".join(current["para"])))
                    current["para"] = []
                pt, _, en = line.partition("|")
                current["items"].append(("line", pt.strip(), en.strip()))
            elif line.strip():
                current["para"].append(line.strip())
            elif current["para"]:
                current["items"].append(("p", " ".join(current["para"])))
                current["para"] = []
        elif line.strip():
            pt, _, en = line.partition("|")
            current["lines"].append((pt.strip(), en.strip()))
    for b in blocks:
        if b["kind"] == "notes" and b["para"]:
            b["items"].append(("p", " ".join(b["para"])))
    if not any(b["kind"] == "stanza" and b["lines"] for b in blocks):
        raise SongError("Das Lied hat keinen Text (mindestens eine Überschrift wie '## Solo' mit Zeilen).")
    meta["blocks"] = blocks
    meta["slug"] = path.stem
    return meta


def lyric_line(pt, en, search):
    search += [pt, en]
    tr = f'\n                <div class="translation" lang="en">{esc(en)}</div>' if en else ""
    return (
        '              <div class="lyric-line">\n'
        f'                <div class="portuguese" lang="pt-BR">{esc(pt)}</div>{tr}\n'
        "              </div>"
    )


def render_notes(b, search):
    out = []
    for item in b["items"]:
        if item[0] == "p":
            search.append(item[1])
            out.append(f"            <p>{item[1]}</p>")  # Absätze dürfen einfaches HTML enthalten (<em>, <a>)
        else:
            out.append(lyric_line(item[1], item[2], search))
    return f'          <div class="annotation"><strong>{esc(b["title"])}</strong>\n' + "\n".join(out) + "\n          </div>"


def render(song):
    group = TYPES[song["type"]][0]
    parts, search, extra = [], [song["title"], group], []
    last_stanza = max(i for i, b in enumerate(song["blocks"]) if b["kind"] == "stanza")
    for i, b in enumerate(song["blocks"]):
        if b["kind"] == "notes":
            (parts if i < last_stanza else extra).append(render_notes(b, search))
        if b["kind"] == "stanza":
            cls = "stanza chorus" if b["chorus"] else "stanza"
            lines = [lyric_line(pt, en, search) for pt, en in b["lines"]]
            parts.append(
                f'            <section class="{cls}">\n'
                f'              <div class="stanza-label">{esc(b["label"])}</div>\n' + "\n".join(lines) + "\n"
                "            </section>"
            )
    body = '          <div class="song-content">\n' + "\n".join(parts) + "\n          </div>"
    media = []
    if song["link"]:
        links = "".join(
            f'<a class="link" href="{attr(url)}" rel="noopener noreferrer" target="_blank">{esc(label)}</a>'
            for label, url in song["link"]
        )
        media.append(f'            <div class="links">{links}</div>')
    if song.get("audio"):
        mime = AUDIO_TYPES.get(pathlib.Path(song["audio"]).suffix.lower(), "audio/mpeg")
        media.append(
            '            <audio controls="" preload="none" style="width:100%; margin-top:10px;">'
            f'<source src="{attr(song["audio"])}" type="{mime}" />Your browser does not support audio playback.</audio>'
        )
    if song.get("video"):
        media.append(
            '            <video controls="" preload="metadata" style="width:100%; max-width:500px; margin-top:10px;">'
            f'<source src="{attr(song["video"])}" type="video/mp4" />Your browser does not support video playback.</video>'
        )
    if media:
        title = esc(song.get("media_title") or ("Watch & practise" if song.get("video") else "Listen & practise"))
        extra.append(f'          <div class="recordings"><strong>{title}</strong>\n' + "\n".join(media) + "\n          </div>")
    data_search = re.sub(r"<[^>]+>", " ", " ".join(search)).lower()
    data_search = " ".join(data_search.split())
    return (
        f'        <article class="song" data-genre="{attr(group)}"\n'
        f'          data-search="{attr(data_search)}"\n'
        f'          id="{attr(song["slug"])}">\n'
        '          <header class="song-heading">\n'
        f'            <div>\n              <div class="eyebrow">{esc(group)}</div>\n'
        f'              <h2>{esc(song["title"])}</h2>\n            </div>\n'
        "          </header>\n" + body + "\n" + "\n".join(extra) + ("\n" if extra else "") + "        </article>"
    )


def build():
    songs, errors = [], []
    for path in sorted(SONGS.glob("*.md")):
        if path.name.startswith("_"):
            continue
        try:
            songs.append(parse(path))
        except SongError as e:
            errors.append(f"{path.relative_to(ROOT)}: {e}")
    if errors:
        print("Fehler in Lied-Dateien:\n  " + "\n  ".join(errors), file=sys.stderr)
        sys.exit(1)
    nav, cats = [], []
    for key, (group, kicker, anchor) in TYPES.items():
        items = sorted((s for s in songs if s["type"] == key), key=lambda s: fold(s["title"]))
        nav.append(
            f"        <section>\n          <h3>{esc(group)} <span>{len(items)}</span></h3>\n          <ul>\n"
            + "".join(f'            <li><a href="#{attr(s["slug"])}">{esc(s["title"])}</a></li>\n' for s in items)
            + "          </ul>\n        </section>"
        )
        entries = "entry" if len(items) == 1 else "entries"  # Einzahl/Mehrzahl
        cats.append(
            f'      <section class="category" data-genre="{attr(group)}" id="{anchor}">\n'
            f'        <div class="category-header">\n          <p>{kicker}</p>\n'
            f"          <h2>{esc(group)}</h2><span>{len(items)} {entries}</span>\n        </div>\n"
            + "\n".join(render(s) for s in items)
            + "\n      </section>"
        )
    page = (ROOT / "template.html").read_text(encoding="utf-8")
    page = page.replace("{{NAV}}", "\n".join(nav)).replace("{{CATEGORIES}}", "\n".join(cats))
    page = page.replace("{{COUNT}}", str(len(songs)))
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html gebaut: {len(songs)} Lieder")


if __name__ == "__main__":
    build()
