#!/usr/bin/env python3
"""Schlussprüfung vor der Abgabe (review/todo-nils.md, Abschnitt „Schlussprüfung“, Probelauf 09.12.2026).

  python3 scripts/schluss.py                 alle Prüfungen (braucht einen aktuellen Build: scripts/build.py)
  python3 scripts/schluss.py floats          höchstens eine Abbildung/Tabelle je Seite (Betreuerin, 09.12.)
  python3 scripts/schluss.py rand            nichts über den Satzspiegel (Text, Bilder, Linien), ?? im PDF
  python3 scripts/schluss.py abstaende       Leerseiten, Weißraum am Seitenende, Kapitelanfänge, Überschrift am Seitenende
  python3 scripts/schluss.py gliederung      max. 3 Ebenen, „wer A sagt, muss B sagen“, Text vor dem ersten Unterkapitel
  python3 scripts/schluss.py abk             Abkürzungen: beim ersten Auftreten im PDF erklärt? im Verzeichnis? unbenutzt?
  python3 scripts/schluss.py begriffe        Wortabweichungen: Synonymgruppen, Bindestrich/Leerzeichen/Zusammenschreibung, Groß/klein
  python3 scripts/schluss.py quellen         zitierte Quellen: Map, Bib-Felder, PDF-Text, Titel auf S. 1, Sekundärzitate, Kommentare
  python3 scripts/schluss.py quellen --bereinigen   evidence/*.yaml: YAML-Kommentare und kommentar:-Felder entfernen
                                                      (erst ganz am Ende; prüft, dass alle übrigen Felder gleich bleiben)

Alles sind Fundlisten für das Modell bzw. Nils. Beurteilen und Umstellen bleibt Handarbeit (z. B. ob eine
Abkürzung im Satz schon erklärt ist oder ob zwei Wörter wirklich dasselbe meinen). Exit-Code immer 0.
Synonymgruppen: scripts/schluss-begriffe.txt, Ausnahmen für Abkürzungen: scripts/schluss-abk-ausnahmen.txt.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from balib import kennungen_aufloesen  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT.parent / "ba-build"
PDF = BUILD / "main.pdf"
SCRIPTS = ROOT / "scripts"
PT_CM = 72 / 2.54
# Satzspiegel aus main.tex (geometry): A4, twoside, inner 3 cm, outer 2 cm, top 2.5 cm, bottom 3 cm
W, H = 595.28, 841.89
INNER, OUTER, TOP, BOTTOM = 3 * PT_CM, 2 * PT_CM, 2.5 * PT_CM, 3 * PT_CM
ALLE = False
TOL = 1.0          # Buchstaben: Seitenrand der Glyphe bei großen Überschriften
TOL_PROTRUSION = 3.0  # microtype lässt Satzzeichen und Trennstriche bewusst in den Rand hängen (optischer Randausgleich)
SATZZEICHEN = set(".,;:!?-–—„“”‚‘’\"'()[]/")


# ---------------------------------------------------------------- PDF-Grundlagen
_cache = {}


def labels():
    if "labels" not in _cache:
        from pypdf import PdfReader
        _cache["labels"] = PdfReader(str(PDF)).page_labels
    return _cache["labels"]


def seiten_woerter():
    """-> Liste je PDF-Seite: Liste Zeilen (x0, y0, x1, y1, text)."""
    if "zeilen" in _cache:
        return _cache["zeilen"]
    xml = subprocess.run(["pdftotext", "-bbox-layout", str(PDF), "-"], capture_output=True, text=True).stdout
    pages = []
    for pg in re.finditer(r"<page [^>]*>(.*?)</page>", xml, re.S):
        lines = []
        for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>',
                             pg.group(1), re.S):
            words = re.findall(r">([^<]*)</word>", m.group(5))
            x0, y0, x1, y1 = map(float, m.groups()[:4])
            txt = " ".join(words).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
            lines.append((x0, y0, x1, y1, txt))
        pages.append(sorted(lines, key=lambda l: (round(l[1]), l[0])))
    _cache["zeilen"] = pages
    return pages


def toc():
    """Einträge aus main.toc: (ebene, nummer, titel, seitenlabel)."""
    t = (BUILD / "main.toc").read_text(encoding="utf-8", errors="replace")
    out = []
    for m in re.finditer(r"\\contentsline \{(\w+)\}\{(.*)\}\{([^{}]*)\}\{[^{}]*\}%", t):
        lvl, body, page = m.groups()
        n = re.match(r"\\numberline \{([^{}]*)\}(.*)", body)
        nr, titel = (n.group(1), n.group(2)) if n else ("", body)
        titel = re.sub(r"\\[a-zA-Z]+\s*|[{}]", "", titel).strip()
        out.append((lvl, nr, titel, page))
    return out


def bereiche():
    """PDF-Indizes: Hauptteil (Einleitung bis vor Literatur), Literatur, Anhang."""
    lab = labels()
    idx = {}
    for i, l in enumerate(lab):
        idx.setdefault(l, i)
    start = next(i for i in range(1, len(lab)) if lab[i] == "1" and re.match(r"^[ivxlcdm]+$", lab[i - 1], re.I))
    ents = toc()
    lit = next((e for e in ents if e[0] == "chapter" and e[2].startswith("Literaturverzeichnis")), None)
    lit_i = next(i for i in range(start, len(lab)) if lab[i] == lit[3]) if lit else len(lab)
    anh = next((e for e in ents if e[0] == "chapter" and re.match(r"^[A-Z]$", e[1])), None)
    anh_i = next((i for i in range(lit_i, len(lab)) if lab[i] == anh[3]), len(lab)) if anh else len(lab)
    return start, lit_i, anh_i


def satzspiegel(i):
    """Linke/rechte Kante des Textbereichs auf PDF-Seite i (twoside: ungerade Seitenzahl = rechte Seite)."""
    rechte_seite = (i % 2 == 0)        # PDF-Index 0 = Titelseite (rechts); Vorlage ohne Leerseite davor
    links = INNER if rechte_seite else OUTER
    return links, W - (OUTER if rechte_seite else INNER)


def body(lines):
    """Zeilen im Textbereich ohne Kopf- und Fußzeile."""
    return [l for l in lines if l[1] > TOP - 4 and l[3] < H - BOTTOM + 4]


def ist_leer(lines):
    return not body(lines)


CAP = re.compile(r"^(Abbildung|Tabelle|Anhang [A-Z]\S* *[–-] *(?:Abbildung|Tabelle))\s+([A-Z]?[\d.]*\d)\.?\s*:")


# ---------------------------------------------------------------- Prüfungen
def p_floats():
    print("== Gleitobjekte je Seite (Betreuerin 09.12.: höchstens eine Abbildung oder Tabelle) ==")
    lab = labels()
    start, lit, anh = bereiche()
    n = 0
    for i, lines in enumerate(seiten_woerter()):
        if i < start:
            continue
        caps = [l[4] for l in body(lines) if CAP.match(l[4])]
        if len(caps) > 1:
            n += 1
            teil = "Anhang" if i >= anh else ("Literatur" if i >= lit else "Hauptteil")
            print(f"  S. {lab[i]} ({teil}): {len(caps)} Objekte: " + " | ".join(c.split(':')[0] for c in caps))
    print(f"  -> {n} Seiten mit mehr als einem Objekt")


def p_rand():
    import pdfplumber
    print("== Rand: nichts über den Satzspiegel (Nils 08.12.) ==")
    lab = labels()
    start, _, _ = bereiche()
    n = 0
    with pdfplumber.open(str(PDF)) as pdf:
        for i, pg in enumerate(pdf.pages):
            if i == 0:
                continue                    # Titelseite mit eigenem Layout (textpos)
            links, rechts = satzspiegel(i)
            funde = []
            for c in pg.chars:
                if c["text"].isalnum():
                    a, b, tol = c["x0"], c["x1"], TOL
                else:
                    # Satzzeichen/Symbole: Glyphenmitte zählt (Schreibmaschinenschrift hat breite Leerräume um „.“, „+“)
                    a = b = (c["x0"] + c["x1"]) / 2
                    tol = TOL_PROTRUSION / 2
                if c["text"].strip() and (b > rechts + tol or a < links - tol) and TOP - 4 < c["top"] < H - BOTTOM:
                    funde.append(("Text", c["x0"], c["x1"], c["top"], c["text"]))
            for art in ("images", "rects", "lines", "curves"):
                for o in getattr(pg, art):
                    if o["x1"] - o["x0"] < 0.01 and o["bottom"] - o["top"] < 0.01:
                        continue
                    if (o["x1"] > rechts + TOL or o["x0"] < links - TOL) and o["bottom"] > TOP and o["top"] < H - BOTTOM:
                        funde.append((art, o["x0"], o["x1"], o["top"], ""))
            if funde:
                n += 1
                zeilen = defaultdict(list)
                for f in funde:
                    zeilen[(f[0], round(f[3]))].append(f)
                bsp = []
                for (art, y), fs in list(zeilen.items())[:4]:
                    ueber = max(max(f[2] - rechts, links - f[1]) for f in fs)
                    txt = "".join(f[4] for f in fs)[:30]
                    bsp.append(f"{art} y={y} um {ueber:.1f} pt {txt!r}")
                print(f"  S. {lab[i]}: " + "; ".join(bsp))
    print(f"  -> {n} Seiten mit Inhalt außerhalb des Satzspiegels (Toleranz {TOL} pt, Satzzeichen Glyphenmitte {TOL_PROTRUSION/2} pt, microtype-Randausgleich)")
    pdftxt = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True).stdout
    q = len(re.findall(r"\?\?", pdftxt))
    log = (BUILD / "main.log").read_text(encoding="latin-1")
    und = sorted(set(re.findall(r"Reference `([^']+)' on page \d+ undefined", log)))
    print(f"  ?? im PDF: {q}, undefinierte Verweise im Log: {', '.join(und) or 'keine'}")
    print(f"  Overfull im Log: {log.count('Overfull')}, Underfull: {log.count('Underfull')}")


def p_abstaende():
    print("== Abstände: Leerseiten, Weißraum, Kapitelanfänge (Nils 08.12.) ==")
    lab = labels()
    pages = seiten_woerter()
    start, lit, anh = bereiche()
    ents = toc()
    kap_start = {}
    for e in ents:
        if e[0] == "chapter":
            for i in range(start, len(lab)):
                if lab[i] == e[3]:
                    kap_start[i] = (e[1] + " " + e[2]).strip()
                    break
    hoehe = H - BOTTOM - TOP
    leer, weiss, kopf = [], [], []
    titel_pos = []
    for i in range(start, len(pages)):
        b = body(pages[i])
        if not b:
            leer.append(i)
            continue
        if i in kap_start:
            t = b[0]
            k = 1
            while k < len(b) and b[k][3] - b[k][1] > 16:     # mehrzeiliger Kapiteltitel (große Schrift)
                t = b[k]
                k += 1
            erste = next((l for l in b[k:] if l[1] > t[3] + 2), None)
            titel_pos.append((i, b[0][1], (erste[1] - t[3]) if erste else None))
        unten = max(l[3] for l in b)
        # Grafiken ohne Text unten auf der Seite: pdftotext sieht sie nicht, Bildunterschrift liegt darunter -> passt
        frei = (H - BOTTOM - unten) / hoehe
        naechste = i + 1
        while naechste < len(pages) and ist_leer(pages[naechste]):
            naechste += 1
        kapitelende = naechste in kap_start or naechste >= len(pages) or naechste == lit
        if frei > 0.25 and not kapitelende:
            weiss.append((i, frei))
        letzte = b[-1]
        if re.match(r"^(\d+|[A-Z])(\.\d+){1,2}\s+[A-ZÄÖÜ]", letzte[4]) and len(letzte[4]) < 90 and frei > 0.03:
            kopf.append((i, letzte[4]))
    print(f"  Leerseiten (twoside, Kapitel beginnen rechts): {len(leer)}: " + ", ".join(f"nach S. {lab[i-1]}" for i in leer))
    print(f"  Seiten mit mehr als 25 % Weißraum unten, nicht am Kapitelende: {len(weiss)}")
    for i, f in weiss:
        objekt = next((l[4].split(':')[0] for l in pages[i + 1][:6] if CAP.match(l[4])), "") if i + 1 < len(pages) else ""
        oben = [l for l in body(pages[i + 1])] if i + 1 < len(pages) else []
        hinweis = ""
        if oben:
            # Gleitobjekt oben auf der Folgeseite? (Bildunterschrift in der oberen Hälfte)
            cap = next((l for l in oben if CAP.match(l[4]) and l[1] < TOP + hoehe * 0.75), None)
            if cap:
                hinweis = f", Folgeseite beginnt mit {cap[4].split(':')[0]} (FloatBarrier)"
        print(f"    S. {lab[i]}: {f*100:.0f} % frei{hinweis}")
    if titel_pos:
        ys = Counter(round(t[1]) for t in titel_pos)
        gaps = Counter(round(t[2]) for t in titel_pos if t[2] is not None)
        print(f"  Kapiteltitel-Position (y in pt): {dict(ys)}; Abstand Titel -> erste Zeile (pt): {dict(gaps)}")
        import statistics
        gm = statistics.median([t[2] for t in titel_pos if t[2] is not None])
        for i, y, g in titel_pos:
            # Toleranz 3 pt: pdftotext-Zeilenbox hängt von Ober-/Unterlängen der ersten Zeile ab
            if abs(ys.most_common(1)[0][0] - y) > 3 or (g is not None and abs(g - gm) > 3):
                print(f"    abweichend: S. {lab[i]} {kap_start[i]} (y={y:.0f}, Abstand={g if g is None else round(g)})")
    print(f"  Überschrift als letzte Zeile einer Seite: {len(kopf)}" + "".join(f"\n    S. {lab[i]}: {t}" for i, t in kopf))


def p_gliederung():
    print("== Gliederung (Richtlinien §5.1) ==")
    ents = [e for e in toc()]
    probleme = 0
    lvl_ok = {"chapter", "section", "subsection"}
    for e in ents:
        if e[1] and e[0] not in lvl_ok:
            print(f"  4. Ebene nummeriert: {e[1]} {e[2]}")
            probleme += 1
    # Kinder zählen
    kinder = defaultdict(list)
    for e in ents:
        if e[1] and "." in e[1]:
            kinder[e[1].rsplit(".", 1)[0]].append(e[1])
    for e in ents:
        if not e[1]:
            continue
        k = kinder.get(e[1], [])
        if len(k) == 1:
            print(f"  Nur ein Unterpunkt (wer A sagt, muss B sagen): {e[1]} {e[2]} -> {k[0]}")
            probleme += 1
        if e[0] == "chapter" and re.match(r"^\d+$", e[1]) and 0 < len(k) < 3:
            print(f"  Kapitel mit weniger als 3 Unterkapiteln: {e[1]} {e[2]} ({len(k)})")
            probleme += 1
    for e in ents:
        if re.search(r"\(noch|TODO|\?\s*$|unsicher", e[2]):
            print(f"  Überschrift mit Arbeitsvermerk: {e[1]} {e[2]}")
            probleme += 1
    # Text zwischen \chapter und erstem \section
    for f in kapitel_dateien():
        t = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
        for m in re.finditer(r"\\chapter\*?(?:\[[^\]]*\])?\{", t):
            rest = t[m.end():]
            s = re.search(r"\\section", rest)
            zw = rest[:s.start()] if s else rest
            zw = re.sub(r"\\label\{[^}]*\}|\\[a-zA-Z]+|[{}\s]", "", zw.split("}", 1)[1] if "}" in zw else zw)
            if s and len(zw) < 40:
                print(f"  {f.name}: kein einleitender Text vor dem ersten Unterkapitel")
                probleme += 1
    print(f"  -> {probleme} Auffälligkeiten")


# ---------------------------------------------------------------- Abkürzungen
def acro_liste():
    t = (ROOT / "main.tex").read_text(encoding="utf-8")
    return {m.group(1): m.group(2) for m in re.finditer(r"^\s*\\acro\{([^}]+)\}\{(.+)\}\s*$", t, re.M)}


def ausnahmen(datei):
    p = SCRIPTS / datei
    if not p.exists():
        return set()
    return {l.split("|")[0].strip() for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}


ABK = re.compile(r"(?<![\w-])([A-ZÄÖÜ][A-Za-z0-9ÄÖÜäöü]{0,7}?)(?:s)?(?![\wäöü])")


ROEMISCH = re.compile(r"M{0,3}(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})")
MARKER = re.compile(r"\[(?:QUEL-? ?LE FEHLT|PRÜFEN|Anhang fehlt)[^\]]*\]", re.S)


def ist_abk(tok):
    letters = [c for c in tok if c.isalpha()]
    up = sum(1 for c in letters if c.isupper())
    return up >= 2 and up / max(1, len(letters)) >= 0.6 and len(tok) <= 8


def p_abk():
    print("== Abkürzungen (Nils 07.12.: jede beim ersten Auftreten ausgeschrieben/erklärt) ==")
    lab = labels()
    pages = seiten_woerter()
    start, lit, anh = bereiche()
    acro = acro_liste()
    aus = ausnahmen("schluss-abk-ausnahmen.txt")
    # Text Hauptteil + Anhang (ohne Literatur), Kopfzeilen raus, Trennungen zusammenfügen
    segs = []
    for i in list(range(start, lit)) + list(range(anh, len(pages))):
        for l in body(pages[i]):
            segs.append((i, l[4]))
    text, pos = "", []
    for i, s in segs:
        pos.append((len(text), i))
        text = (text[:-1] if text.endswith("-") and s[:1].islower() else text + " ") + s if text else s
    text = MARKER.sub(lambda m: " " * len(m.group(0)), text)   # [QUELLE FEHLT: …], [PRÜFEN: …] verschwinden bis zur Abgabe
    import bisect
    offs = [p[0] for p in pos]

    def seite(o):
        return pos[max(0, bisect.bisect_right(offs, o) - 1)][1]

    erste = {}
    anzahl = Counter()
    for m in re.finditer(r"(?<![\w])[A-ZÄÖÜ][A-Za-z0-9ÄÖÜäöü]*(?:-[A-Za-z0-9]+)*", text):
        ganz = m.group(0)
        for teil in ([ganz] if ganz in acro else ganz.split("-")):
            tok = re.sub(r"s$", "", teil) if teil.endswith("s") and teil[:-1] in acro else teil
            if not (ist_abk(tok) or tok in acro) or ROEMISCH.fullmatch(tok):
                continue
            anzahl[tok] += 1
            erste.setdefault(tok, m.start())
    ohne, fehlt = [], []
    for tok, o in sorted(erste.items(), key=lambda x: x[1]):
        if tok in aus:
            continue
        ctx = text[max(0, o - 250): o + 250]
        if tok in acro:
            lang = acro[tok]
            woerter = [w for w in re.findall(r"[A-Za-zÄÖÜäöüß]{4,}", lang)]
            erklaert = any(w.lower() in ctx.lower() for w in woerter[:2]) if woerter else False
            if not erklaert:
                ohne.append((tok, seite(o), text[max(0, o - 60): o + 60]))
        else:
            fehlt.append((tok, anzahl[tok], seite(o), text[max(0, o - 50): o + 50]))
    print(f"  Im Verzeichnis, beim ersten Auftreten ohne Langform in der Nähe (±250 Zeichen): {len(ohne)}")
    for tok, i, c in ohne:
        print(f"    {tok:8} S. {lab[i]:>4}: …{c}…  [Langform: {acro[tok]}]")
    print(f"  Nicht im Abkürzungsverzeichnis: {len(fehlt)}")
    for tok, n, i, c in fehlt:
        print(f"    {tok:8} {n:3}x  erste S. {lab[i]:>4}: …{c}…")
    unbenutzt = [k for k in acro if k not in anzahl]
    print(f"  Im Verzeichnis, im Text nicht gefunden: {len(unbenutzt)}: {', '.join(unbenutzt)}")


# ---------------------------------------------------------------- Begriffe
def kapitel_dateien():
    t = (ROOT / "main.tex").read_text(encoding="utf-8")
    t = re.sub(r"(?<!\\)%.*", "", t)
    out = []
    for m in re.finditer(r"\\input\{(Kapitel/[^}]+)\}", t):
        p = ROOT / (m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))
        if p.exists() and not p.name.startswith("00_"):
            out.append(p)
    return out


def fliesstext(f):
    from stil import prose
    raw = kennungen_aufloesen(f.read_text(encoding="utf-8")) if kennungen_aufloesen else f.read_text(encoding="utf-8")
    t = prose(raw)
    t = re.sub(r"\\(?:,|;|:|!|\s)", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?", " ", t)
    t = re.sub(r"[{}~]", " ", t).replace("\"-", "").replace("\\-", "")
    return t


WORT = re.compile(r"[0-9A-Za-zÄÖÜäöüß_]+(?:-[0-9A-Za-zÄÖÜäöüß_]+)*")
FUNKTIONSWOERTER = set("dem den der die das des ein eine einem einen einer im in an am auf aus bei mit nach von vor zu zum zur "
                       "wie so da als ob um für über unter außer seit bis durch gegen ohne".split())


def p_begriffe():
    print("== Wortabweichungen (Nils 08.12.) ==")
    dateien = kapitel_dateien()
    texte = {f.name: fliesstext(f) for f in dateien}
    # 1) Synonymgruppen aus schluss-begriffe.txt
    gruppen = []
    p = SCRIPTS / "schluss-begriffe.txt"
    for l in p.read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#"):
            gruppen.append([x.strip() for x in l.split("|") if x.strip()])
    print("  Synonymgruppen (nur Gruppen, in denen mehr als eine Variante vorkommt):")
    for g in gruppen:
        cnt = {}
        for v in g:
            rx = re.compile(r"(?<![\wäöüÄÖÜß-])" + v + r"(?![\wäöüÄÖÜß])")
            c = {n: len(rx.findall(t)) for n, t in texte.items()}
            s = sum(c.values())
            if s:
                cnt[v] = (s, [f"{n[:2]}:{k}" for n, k in c.items() if k])
        if len(cnt) > 1:
            print("    " + "  vs.  ".join(f"{v.replace(chr(92), '')} {s}x ({' '.join(d)})" for v, (s, d) in cnt.items()))
    # 2) Schreibvarianten: gleicher Schlüssel (klein, ohne Bindestrich/Leerzeichen), andere Form
    formen = defaultdict(Counter)
    wo = defaultdict(set)
    for n, t in texte.items():
        toks = [(m.group(0), m.start()) for m in WORT.finditer(t)]
        for k, (w, o) in enumerate(toks):
            satzanfang = re.search(r"(^|[.!?:]\s*|\n\s*\n\s*)$", t[max(0, o - 4):o]) is not None
            if "_" in w:
                continue                      # Paket-/Dateinamen (unitree_mujoco) zählen nicht
            if not satzanfang:
                formen[w.lower().replace("-", "")][w] += 1
                wo[w].add(n[:2])
            if k + 1 < len(toks):
                w2, o2 = toks[k + 1]
                if (re.fullmatch(r" ", t[o + len(w):o2]) and not satzanfang and "_" not in w2
                        and w.lower() not in FUNKTIONSWOERTER and w2.lower() not in FUNKTIONSWOERTER):
                    key = (w + w2).lower().replace("-", "")
                    formen[key][w + " " + w2] += 1
                    wo[w + " " + w2].add(n[:2])
    print("  Schreibvarianten (Bindestrich / Leerzeichen / zusammen / Groß-klein, nicht am Satzanfang):")
    zeilen = []
    for key, c in formen.items():
        einzel = [f for f in c if " " not in f]
        if not einzel or len(key) < 4:
            continue
        if len(c) < 2:
            continue
        # Bigramme nur melden, wenn es die zusammengesetzte Form als Einzelwort gibt
        nur_case = len({f.lower().replace("-", "").replace(" ", "") for f in c}) == 1
        varianten = sorted(c.items(), key=lambda x: -x[1])
        hat_bindestrich_oder_leer = len({re.sub(r"[^ -]", "", f) for f in c}) > 1
        if not hat_bindestrich_oder_leer:
            # reine Groß-/Kleinschreibung: „Gehen“/„gehen“ ist meist Grammatik (Substantivierung). Gemeldet werden nur
            # Formen mit Ziffer, Bindestrich oder Großbuchstaben im Wortinneren (SDK2/sdk2, CycloneDDS, Profil-Real),
            # mit --alle auch reine Großschreibung am Wortanfang.
            if not ALLE and not any(re.search(r"[-0-9]|.[A-ZÄÖÜ]", f) for f in c):
                continue
        zeilen.append((key, "  vs.  ".join(f"„{f}“ {k}x ({','.join(sorted(wo[f]))})" for f, k in varianten)))
    for _, z in sorted(zeilen):
        print("    " + z)
    print(f"  -> {len(zeilen)} Schreibvarianten")


# ---------------------------------------------------------------- Quellen
def p_quellen(bereinigen=False):
    import yaml
    from balib import load_map_keys, load_pages, norm
    print("== Quellen (Nils 08.12.) ==")
    zitiert = Counter()
    belege_im_text = set()
    for f in kapitel_dateien():
        t = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
        for m in re.finditer(r"\\[ia]?cite(?:\[[^\]]*\])?\{([^}]+)\}", t):
            for k in m.group(1).split(","):
                zitiert[k.strip()] += 1
        for m in re.finditer(r"\\ev\{([^}]+)\}", t):
            belege_im_text.update(x.strip() for x in m.group(1).split(","))
    mp = load_map_keys()
    bib = (ROOT / "zotero.bib").read_text(encoding="utf-8")
    eintraege = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", bib, re.S):
        felder = dict((k.lower(), v.strip()) for k, v in re.findall(r"^\s*(\w+)\s*=\s*\{(.*?)\},?\s*$", m.group(3), re.M))
        eintraege[m.group(2).strip()] = (m.group(1).lower(), felder)
    print(f"  {len(zitiert)} zitierte Quellen, {len(belege_im_text)} verwendete Belege")
    pflicht = {"article": ["author", "title", "journaltitle|journal", "date|year"],
               "inproceedings": ["author", "title", "booktitle", "date|year"],
               "incollection": ["author", "title", "booktitle", "editor", "publisher", "date|year"],
               "book": ["author|editor", "title", "publisher", "date|year"],
               "online": ["author|organization", "title", "url", "urldate"],
               "software": ["author|organization", "title", "url", "urldate", "version"],
               "report": ["author|institution", "title", "institution", "date|year"],
               "thesis": ["author", "title", "institution|school", "date|year"],
               "standard": ["title", "date|year"], "manual": ["title", "url|publisher", "date|year"],
               "misc": ["title", "date|year|urldate"]}
    probleme = []
    dois = defaultdict(list)
    for k in sorted(zitiert):
        if k not in mp:
            probleme.append(f"{k}: nicht in zotero-map.json (nicht freigegeben)")
        if k not in eintraege:
            probleme.append(f"{k}: fehlt in zotero.bib (Overleaf aktualisieren)")
            continue
        typ, fe = eintraege[k]
        for p in pflicht.get(typ, ["title"]):
            if not any(fe.get(x) for x in p.split("|")):
                probleme.append(f"{k} (@{typ}): Feld {p} fehlt")
        if fe.get("url") and not fe.get("urldate") and not fe.get("doi"):
            probleme.append(f"{k}: URL ohne Abrufdatum")
        if fe.get("doi"):
            dois[fe["doi"].lower()].append(k)
        pages = load_pages(k)
        if pages is None:
            probleme.append(f"{k}: kein PDF-Text (sources-text fehlt: PDF-Anhang fehlt oder nicht geladen)")
            continue
        titel = re.sub(r"[{}\\]", "", fe.get("title", ""))
        woerter = [w for w in re.findall(r"[A-Za-zÄÖÜäöüß0-9]{4,}", titel)]
        anfang = norm(" ".join(p[2] for p in pages[:3]))
        if woerter:
            treffer = sum(1 for w in woerter if norm(w) in anfang)
            if treffer / len(woerter) < 0.6:
                probleme.append(f"{k}: Titel kaum auf den ersten 3 PDF-Seiten ({treffer}/{len(woerter)} Wörter) – richtiges PDF?")
    for d, ks in dois.items():
        if len(ks) > 1:
            probleme.append(f"gleiche DOI {d}: {', '.join(ks)}")
    print(f"  (1) Existenz/Metadaten/PDF: {len(probleme)} Funde")
    for p in probleme:
        print("    " + p)
    print("  (2) Wortlaut der Belege: läuft in check.py (0 Fehler Pflicht). Satz gegen Beleg: Phase 4 (Verifier),")
    print("      Paare mit: python3 scripts/check.py --pairs review/pairs.jsonl")
    # (3) Sekundärzitate
    marker = re.compile(r"\[\d+(?:\s*[,–-]\s*\d+)*\]|\bet al\.|\(\s*[A-Z][a-z]+[^()]{0,40}(?:19|20)\d\d[a-z]?\s*\)|"
                        r"\b(?:according to|as reported|as shown|proposed by|introduced by)\s+[A-Z][a-z]+")
    sek = []
    kommentare = 0
    kommentar_felder = 0
    for f in sorted((ROOT / "evidence").glob("*.yaml")):
        raw = f.read_text(encoding="utf-8")
        kommentare += sum(1 for l in raw.splitlines() if l.lstrip().startswith("#"))
        d = yaml.safe_load(raw) or {}
        for b in d.get("belege", []) or []:
            if b.get("kommentar") is not None:
                kommentar_felder += 1
            if b.get("id") in belege_im_text and not b.get("verworfen"):
                z = str(b.get("zitat", ""))
                m = marker.search(z)
                if m:
                    sek.append((b["id"], m.group(0), z[:110]))
    print(f"  (3) Belege im Text, deren Zitat selbst auf eine andere Quelle verweist (Sekundärzitat?): {len(sek)}")
    for i, m, z in sek:
        print(f"    {i}: [{m}] {z}")
    print(f"  (4) evidence/: {kommentare} YAML-Kommentarzeilen, {kommentar_felder} kommentar:-Felder"
          + ("" if bereinigen else " (Bereinigen erst ganz am Ende: --bereinigen)"))
    if bereinigen:
        evidence_bereinigen()


def evidence_bereinigen():
    import yaml
    geaendert = 0
    for f in sorted((ROOT / "evidence").glob("*.yaml")):
        raw = f.read_text(encoding="utf-8")
        vorher = yaml.safe_load(raw)
        out, skip_indent = [], None
        for l in raw.splitlines():
            ind = len(l) - len(l.lstrip())
            if skip_indent is not None:
                if l.strip() == "" or ind > skip_indent:
                    continue
                skip_indent = None
            if l.lstrip().startswith("#"):
                continue
            m = re.match(r"^(\s*)(?:- )?kommentar:", l)
            if m:
                skip_indent = len(m.group(1))
                if l.lstrip().startswith("- "):
                    raise SystemExit(f"{f.name}: kommentar als erstes Feld eines Belegs, bitte von Hand")
                continue
            out.append(l)
        neu = "\n".join(out) + "\n"
        nachher = yaml.safe_load(neu)

        def ohne_kommentar(d):
            d = json.loads(json.dumps(d, default=str))
            for b in d.get("belege", []) or []:
                b.pop("kommentar", None)
            return d
        if ohne_kommentar(vorher) != ohne_kommentar(nachher):
            raise SystemExit(f"{f.name}: Bereinigen würde Inhalte ändern, abgebrochen (nichts geschrieben)")
        if neu != raw:
            f.write_text(neu, encoding="utf-8")
            geaendert += 1
    print(f"  bereinigt: {geaendert} Dateien (Zitate, Seiten, Kernaussagen, IDs unverändert geprüft)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pruefung", nargs="*", default=[])
    ap.add_argument("--bereinigen", action="store_true")
    ap.add_argument("--alle", action="store_true", help="begriffe: auch reine Groß-/Kleinschreibung am Wortanfang")
    a = ap.parse_args()
    global ALLE
    ALLE = a.alle
    alle = ["floats", "rand", "abstaende", "gliederung", "abk", "begriffe", "quellen"]
    wahl = a.pruefung or alle
    if any(w in ("floats", "rand", "abstaende", "abk", "gliederung") for w in wahl) and not PDF.exists():
        sys.exit("Kein Build: erst python3 scripts/build.py")
    for w in wahl:
        if w not in alle:
            sys.exit(f"unbekannte Prüfung {w}, möglich: {', '.join(alle)}")
        {"floats": p_floats, "rand": p_rand, "abstaende": p_abstaende, "gliederung": p_gliederung,
         "abk": p_abk, "begriffe": p_begriffe, "quellen": lambda: p_quellen(a.bereinigen)}[w]()
        print()


if __name__ == "__main__":
    main()
