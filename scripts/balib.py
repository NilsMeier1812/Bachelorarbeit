"""Gemeinsame Funktionen für zot.py und check.py."""
import re
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MAIN_TEX = ROOT / "main.tex"
CHAPTER_DIR = ROOT / "Kapitel"
# zotero.bib verknüpft Overleaf aus Zotero online und pusht sie ins Repo – nie von Hand/per Skript ändern.
BIB_PATH = ROOT / "zotero.bib"
MAP_PATH = ROOT / "zotero-map.json"
TEXT_DIR = ROOT / "sources-text"
PDF_CACHE = ROOT / ".zotero-cache"
EVID_DIR = ROOT / "evidence"

PAGE_MARKER = re.compile(r"^=== PDF-Seite (\d+) \| Seite (.+?) ===$", re.M)

_QUOTES = "\"'„“”‚‘’«»‹›`´"
_DASH_RE = re.compile(r"\s*[-\u2010\u2011\u2012\u2013\u2014\u2212]\s*")


def norm(s: str) -> str:
    """Normalisierung für den Zitatvergleich (symmetrisch auf Zitat und Quelltext anwenden).

    Ligaturen auflösen (NFKC), weiche Trennstriche entfernen, Bindestriche/Trennungen samt
    umgebendem Leerraum entfernen (so matcht 'Dauer-\\nfestigkeit' auf 'Dauerfestigkeit'),
    Anführungszeichen entfernen, casefold, Leerraum zusammenfassen.
    """
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u00ad", "")
    s = _DASH_RE.sub("", s)
    s = s.translate({ord(c): None for c in _QUOTES})
    s = s.casefold()
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def load_pages(citekey: str):
    """Liest sources-text/<key>.txt -> Liste von (pdf_index, label, text). None, wenn nicht vorhanden."""
    p = TEXT_DIR / f"{citekey}.txt"
    if not p.exists():
        return None
    raw = p.read_text(encoding="utf-8")
    marks = list(PAGE_MARKER.finditer(raw))
    pages = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(raw)
        pages.append((int(m.group(1)), m.group(2).strip(), raw[m.end():end]))
    return pages


def load_map_keys():
    """Citekeys der freigegebenen Quellen (BA-Sammlung in Zotero) laut zotero-map.json."""
    import json
    if not MAP_PATH.exists():
        return set()
    return set(json.loads(MAP_PATH.read_text(encoding="utf-8")))


def load_bib_keys():
    if not BIB_PATH.exists():
        return set()
    txt = BIB_PATH.read_text(encoding="utf-8")
    return set(re.findall(r"^@\w+\s*\{\s*([^,\s]+)\s*,", txt, re.M))


def bib_key_counts():
    """Wie oft jeder Key in zotero.bib vorkommt (doppelte Keys = zwei Zotero-Einträge mit gleichem Key)."""
    from collections import Counter
    if not BIB_PATH.exists():
        return Counter()
    txt = BIB_PATH.read_text(encoding="utf-8")
    return Counter(re.findall(r"^@\w+\s*\{\s*([^,\s]+)\s*,", txt, re.M))


def load_evidence_file(path: Path):
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    data.setdefault("belege", [])
    return data


def dump_evidence_file(path: Path, data):
    path.write_text(
        yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000),
        encoding="utf-8",
    )


def evidence_files():
    if not EVID_DIR.exists():
        return []
    return sorted(p for p in EVID_DIR.glob("*.yaml") if not p.name.startswith("_"))


# --- Kennungen A/V/F mit Stichwort (ba-makros.tex, Nils 08.12.2026) ---------------------------
def kennungen():
    """{(Art, Schlüssel): (Nummer, Stichwort)} in der Reihenfolge der \\baKennDef-Zeilen."""
    nr, out = {}, {}
    src = (ROOT / "ba-makros.tex").read_text(encoding="utf-8")
    for m in re.finditer(r"^\\baKennDef\{([AVF])\}\{(\w+)\}\{([^}]*)\}", src, re.M):
        art = m.group(1)
        nr[art] = nr.get(art, 0) + 1
        out[(art, m.group(2))] = (nr[art], m.group(3))
    return out


_KENN_RX = re.compile(r"\\(anf|vers|frage)(sw)?(\*|\+)?(?:\[(k)\])?\{(\w+)\}|\\kz\{(\w+)\}\{(\d+)\}|\\(chapter|section)\*?(?=[\[{])")
_KENN_ART = {"anf": "A", "vers": "V", "frage": "F"}


def kennungen_aufloesen(text, stichworte=True):
    """Ersetzt \\anf, \\vers, \\frage, \\kz und die sw-Formen durch den Text, den LaTeX setzt
    (Stichwort nur beim ersten Vorkommen je Abschnitt). Für Lesefassung, Stil- und Belegprüfung."""
    kenn = kennungen()
    gesehen = set()

    def rep(m):
        if m.group(8):
            gesehen.clear()
            return m.group(0)
        if m.group(6):
            n = kenn.get(("A", m.group(6)), ("?", ""))[0]
            return f"K{n}.{m.group(7)}"
        art = _KENN_ART[m.group(1)]
        n, sw = kenn.get((art, m.group(5)), ("??", m.group(5)))
        if m.group(2):
            return sw
        nummer = f"{art}{n}"
        form = m.group(3)
        if not stichworte or form == "*":
            return nummer
        if form == "+":
            return f"{nummer} ({sw})"
        if (art, m.group(5)) in gesehen:
            return nummer
        gesehen.add((art, m.group(5)))
        return f"{nummer}: {sw}" if m.group(4) else f"{nummer} ({sw})"
    text = _KENN_RX.sub(rep, text)
    # \anh{x} / \anh*{x} wie LaTeX: Verweis auf \label{anh:x} (fehlt der Anhang, setzt LaTeX einen Platzhalter)
    return re.sub(r"\\anh(\*)?\{(\w+)\}",
                  lambda m: ("" if m.group(1) else "Anhang~") + "\\ref{anh:" + m.group(2) + "}", text)
