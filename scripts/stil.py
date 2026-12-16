#!/usr/bin/env python3
"""Stil-Linter für die mechanisch prüfbaren Schreibregeln (W2, Nils 27.11.2026).

  python3 scripts/stil.py                         alle Kapitel, jede Fundstelle einzeln
  python3 scripts/stil.py --file Kapitel/03_Simulation_Infrastruktur.tex
  python3 scripts/stil.py --summe                 nur Anzahl je Datei und Regel

Regeln (Richtlinien-BA.md §4.3, §12, CLAUDE.md):
  semikolon        ; im Fließtext
  gedankenstrich   ---, —, gespaltener Halbgeviertstrich ( -- / – ) als Einschub; Bis-Strich 3--5 bleibt
  ich-wir          ich, wir, uns, unser…, mein…
  begriff          Begriffsliste scripts/stil-begriffe.txt (z. B. Demo, Gamepad)
  gleitobjekt      figure/table ohne [H] (seit 16.12.)
  floatbarrier     figure/table ohne \\FloatBarrier direkt nach \\end{…} (Nils, 01.12.2026)
  textbezug        Abbildung/Tabelle ohne \\ref davor im Text
  et-al            „Name et al.“ im Satz (nur Hinweis: an einzelnen Stellen erlaubt, §12)
  schachtelsatz    Satz mit mehr als 35 Wörtern, ab 3 Nebensätzen, 2 Nebensätzen bei über 28 Wörtern,
                   2 Nebensätzen vor dem Hauptsatz oder einem Nebensatz mitten im Hauptsatz bei langem Satz (Richtlinien-BA.md §4.7, Nils 30.11.2026)
  erster-satz      erster Satz eines Kapitels/Abschnitts mit mehr als 25 Wörtern, 2 Nebensätzen bei über 20 Wörtern
                   oder Einschub
Geprüft wird Fließtext inkl. Captions und Tabellenzellen. Ausgenommen: Kommentare, Formeln, TikZ,
\\texttt/\\url/\\href/\\lstinline/verbatim, Labels, Verweise, Zitate. Alles sind Hinweise an das Modell,
das Umformulieren bleibt Textarbeit. Exit-Code ist immer 0.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from balib import kennungen_aufloesen  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_DIR = ROOT / "Kapitel"
BEGRIFFE = Path(__file__).resolve().parent / "stil-begriffe.txt"

ENV_SKIP = r"(?:tikzpicture|equation\*?|align\*?|gather\*?|multline\*?|displaymath|math|verbatim|lstlisting|minted|axis)"
CMD_ARG_SKIP = r"(?:qf|pruefen|texttt|url|href|lstinline|label|ref|autoref|cref|Cref|eqref|pageref|nameref|input|include|" \
               r"includegraphics|cite|icite|acite|parencite|textcite|ev|begin|end|usetikzlibrary|tikzset|pgfplotsset|" \
               r"addbibresource|newcommand|renewcommand|setlength|hypersetup|SI|si|num|qty|unit|ang|" \
               r"definecolor|colorlet|path|draw|node|tabkopf|hline|cline|multicolumn|column\w*|" \
               r"captionsetup|setcounter|addtocounter|vspace|hspace|rule)"


def blank(text, start, end):
    """Bereich durch Leerzeichen ersetzen, Zeilenumbrüche erhalten (Zeilennummern bleiben gültig)."""
    seg = text[start:end]
    return text[:start] + re.sub(r"[^\n]", " ", seg) + text[end:]


def blank_all(text, pattern, flags=0, group=0):
    for m in reversed(list(re.finditer(pattern, text, flags))):
        text = blank(text, m.start(group), m.end(group))
    return text


def balanced_end(text, i):
    """i zeigt auf '{' -> Index nach der passenden '}'."""
    depth = 0
    for j in range(i, len(text)):
        c = text[j]
        if c == "\\":
            continue
        if c == "{" and (j == 0 or text[j - 1] != "\\"):
            depth += 1
        elif c == "}" and text[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(text)


def prose(text):
    text = blank_all(text, r"(?<!\\)%.*")                                   # Kommentare
    text = blank_all(text, r"\\begin\{" + ENV_SKIP + r"\}.*?\\end\{" + ENV_SKIP + r"\}", re.S)
    text = blank_all(text, r"\\\[.*?\\\]", re.S)
    text = blank_all(text, r"(?<!\\)\$\$.*?(?<!\\)\$\$", re.S)
    text = blank_all(text, r"(?<!\\)\$.*?(?<!\\)\$", re.S)
    text = blank_all(text, r"\\verb(.).*?\1")
    # Befehle mit Argumenten, deren Inhalt kein Fließtext ist (inkl. optionaler Argumente)
    for m in reversed(list(re.finditer(r"\\" + CMD_ARG_SKIP + r"\*?(?![a-zA-Z])", text))):
        j = m.end()
        while True:
            k = j
            while k < len(text) and text[k] in " \t":
                k += 1
            if k < len(text) and text[k] == "[":
                e = text.find("]", k)
                j = e + 1 if e > 0 else k + 1
            elif k < len(text) and text[k] == "{":
                j = balanced_end(text, k)
            else:
                break
        text = blank(text, m.start(), j)
    return text


def load_begriffe():
    rules = []
    if BEGRIFFE.exists():
        for line in BEGRIFFE.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = [p.strip() for p in line.split(" | ")]
            rules.append((re.compile(parts[0], re.I), parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""))
    return rules


def lineno(text, pos):
    return text.count("\n", 0, pos) + 1


def snippet(raw, pos, n=50):
    a = max(0, pos - n)
    s = raw[a:pos + n].replace("\n", " ")
    return re.sub(r"\s+", " ", s).strip()


def check_file(f, begriffe):
    raw = kennungen_aufloesen(f.read_text(encoding="utf-8"))  # \anf{…} usw. wie im PDF
    p = prose(raw)
    out = []   # (zeile, regel, meldung, pos)

    def add(pos, regel, msg):
        out.append((lineno(raw, pos), regel, msg, pos))

    for m in re.finditer(r";", p):
        add(m.start(), "semikolon", "Semikolon")
    for m in re.finditer(r"---|—|(?<=\s)(?:--|–)(?=\s)", p):
        before, after = p[max(0, m.start() - 3):m.start()], p[m.end():m.end() + 3]
        if (re.search(r"\d\s*$", before) and re.match(r"\s*\d", after)) or \
                (re.search(r"&\s*$", before) and re.match(r"\s*(&|\\\\)", after)):
            continue                                    # 3 -- 5: Bereich
        add(m.start(), "gedankenstrich", "Gedankenstrich als Einschub")
    for m in re.finditer(r"(?<![\w\\])(ich|wir|uns|unser\w*|mein\w*|mir|mich)(?![\w\-])", p, re.I):
        add(m.start(), "ich-wir", f"„{m.group(0)}“")
    for rx, ersatz, quelle in begriffe:
        for m in rx.finditer(p):
            add(m.start(), "begriff", f"„{m.group(0)}“ -> {ersatz} ({quelle})")
    for m in re.finditer(r"[A-ZÄÖÜ][\w\-]+(?:\s+(?:und|and|&)\s+[A-ZÄÖÜ][\w\-]+)?\s+et\s+al\.", p):
        add(m.start(), "et-al", f"„{m.group(0)}“ im Satz, wenn möglich als eigene Aussage mit \\cite dahinter")

    satzbau(raw, p, add)

    # Gleitobjekte und Textbezug arbeiten auf dem Rohtext ohne Kommentare
    nc = blank_all(raw, r"(?<!\\)%.*")
    refs = [(m.start(), m.group(1)) for m in re.finditer(r"\\(?:ref|autoref|cref|Cref|nameref)\{([^}]+)\}", nc)]
    for m in re.finditer(r"\\begin\{(figure|table|xltabular|longtable)\*?\}(\[[^\]]*\])?", nc):
        env, opt = m.group(1), m.group(2)
        if env in ("figure", "table"):
            o = (opt or "")[1:-1]
            if o != "H" and sorted(o.replace("!", "")) != sorted("htbp"):  # 16.12. Nils: [H] ist Standard
                add(m.start(), "gleitobjekt", f"\\begin{{{env}}}{opt or ''} statt [htbp]")
        end = nc.find(f"\\end{{{env}", m.end())
        if env in ("figure", "table") and end > 0:
            rest = nc[nc.find("}", end) + 1:]
            if False and not re.match(r"\s*\\FloatBarrier\b", rest):   # abgeschaltet 16.12.2026 (Nils: Weißraum, Verweisregel per abbildungen.py --reihenfolge)
                add(end, "floatbarrier", f"\\end{{{env}}} ohne \\FloatBarrier direkt danach (Objekt kann hinter den erläuternden Text rutschen)")
        body = nc[m.start():end if end > 0 else len(nc)]
        for lab in re.findall(r"\\label\{([^}]+)\}", body):
            if not re.match(r"(fig|tab|abb)", lab):
                continue
            before = [r for r in refs if lab in [x.strip() for x in r[1].split(",")] and r[0] < m.start()]
            after = [r for r in refs if lab in [x.strip() for x in r[1].split(",")] and r[0] > m.start()]
            if not before and not after:
                add(m.start(), "textbezug", f"{lab}: kein \\ref im Kapitel")
            elif not before:
                add(m.start(), "textbezug", f"{lab}: erster \\ref erst nach dem Objekt (Zeile {lineno(raw, after[0][0])})")
    out.sort()
    return raw, out


# ---- Satzbau: Schachtelsätze und erster Satz (Nils, 30.11.2026) ----
# Schwellen nach Schreibratgebern (Richtlinien-BA.md §4.7) und gemessen an den Kapiteln vom 30.11.2026
# (Median 16-19 Wörter, 90 % bis 28, 95 % bis 32 Wörter).
SATZ_MAX_WOERTER = 35            # ca. drei Zeilen im 12-pt-Satzspiegel (Mannheim: > 3 Zeilen = Schachtelsatz)
SATZ_MAX_NEBENSAETZE = 3         # ab drei Nebensätzen in einem Satz
ERSTER_MAX_WOERTER = 25          # erster Satz eines Kapitels/Abschnitts
ERSTER_MAX_NEBENSAETZE = 2          # ab 2 Nebensätzen, wenn der Satz zugleich über 20 Wörter hat

ABK = {"z", "b", "d", "h", "u", "a", "bzw", "ca", "vgl", "abb", "kap", "tab", "s", "nr", "bspw", "ggf", "etc", "usw",
       "al", "sog", "inkl", "max", "min", "evtl", "i", "o", "e", "v", "dr", "prof", "bzgl", "engl", "hrsg", "gem",
       "zzgl", "mind", "ff", "f", "abs", "bd", "aufl", "jh", "mio", "mrd", "rd", "sek", "std", "allg", "insb"}
HEAD = r"\\(?:chapter|section|subsection|subsubsection|paragraph)\*?(?:\[[^\]]*\])?\{"
_PRAEP = r"(?:an|auf|aus|bei|durch|für|gegen|in|mit|nach|über|unter|von|vor|zu|zwischen|um|ohne|neben|hinter|gemäß|wegen)"
_REL = r"(?:de[mnr]|die|das|deren|dessen|denen|welche[mnrs]?)"
SUBJ = r"(?:dass|weil|wenn|da|ob|sodass|damit|während|indem|obwohl|nachdem|bevor|sobald|solange|wobei|wodurch|womit|" \
       r"worauf|wozu|wofür|worin|woraus|wovon|falls|sofern|soweit|wie|was|wo|welche[rsmn]?|ohne\s+dass|so\s+dass)"
NEBEN = re.compile(r",\s*(?:(?:und|oder|aber|doch|sondern)\s+)?(?:(?i:" + SUBJ + r")|(?i:" + _PRAEP + r")\s+" + _REL + r"|" + _REL + r"(?=\s+[a-zäöüß]))(?=\s)")
# Satz beginnt mit Nebensatz. „Damit ist …“, „Da …“, „Wie …“ als Adverb zählen nicht: es muss ein Artikel,
# Pronomen oder Nomen folgen.
VORSUB = re.compile(r"^(?i:" + SUBJ + r")\s+(?:[A-ZÄÖÜ0-9]|(?:der|die|das|den|dem|des|ein|eine[mnrs]?|sie|er|es|man|"
                    r"diese[mnrs]?|jede[mnrs]?|alle|kein|keine[mnrs]?|sich|ihr|sein|seine[mnrs]?|ihre[mnrs]?)\b)")
# Wörter, mit denen nach einem Nebensatz eine Aufzählung oder Apposition weiterläuft (kein Einschub)
KEIN_VERB = re.compile(r"^(?:der|die|das|den|dem|des|ein|eine[mnrs]?|im|am|zum|zur|beim|vom|ins|" + _PRAEP +
                       r"|etwa|also|jeweils|sowohl|weder|nicht|nur|auch|noch|spätestens|mindestens|höchstens|"
                       r"bis|seit|als|je|ohne|statt|um|sondern)\b")
KONJ = re.compile(r"^(?:und|oder|aber|doch|sondern|sowie|bzw|denn|also|jedoch)\b", re.I)


def saetze(raw, p):
    """Sätze aus dem Fließtext-Maske p -> Liste (pos, text, erster_satz)."""
    bounds, first = {0, len(p)}, set()
    for m in re.finditer(HEAD, p):
        e = balanced_end(p, m.end() - 1)
        p = blank(p, m.start(), e)
        bounds.add(e)
        first.add(e)
    for m in re.finditer(r"\\item\b|\\caption\*?(?:\[[^\]]*\])?\{|\n[ \t]*\n|&|\\\\|\\(?:begin|end)\b", p):
        bounds.update((m.start(), m.end()))
        if m.group(0).startswith("\\caption"):
            bounds.add(balanced_end(p, m.end() - 1) - 1)
    p = blank_all(p, r"\\[a-zA-Z@]+\*?")
    p = re.sub(r"[{}~]", " ", p)
    for m in re.finditer(r"[.!?](?=\s+[\"„(]?[A-ZÄÖÜ0-9])", p):
        w = re.search(r"(\w+)\s*$", p[:m.start()])
        if w and (w.group(1).lower() in ABK or w.group(1).isdigit() or len(w.group(1)) == 1):
            continue
        bounds.add(m.end())
    bounds = sorted(bounds)
    out, pending = [], set(first)
    for a, b in zip(bounds, bounds[1:]):
        seg = p[a:b]
        t = re.sub(r"\s+", " ", seg).strip()
        if len(re.findall(r"[A-Za-zÄÖÜäöüß]{2,}", t)) < 4:
            continue
        ist_erster = any(f <= a for f in pending)
        pending = {f for f in pending if f > a}
        out.append((a + len(seg) - len(seg.lstrip()), t, ist_erster))
    return out


def satzmass(t):
    """-> (wörter, nebensätze, vorfeld, einschub) für einen Satz."""
    t = re.sub(r"\(\s*(?:[^()]*?)\)", lambda m: m.group(0) if len(m.group(0).split()) >= 5 else " ", t)
    woerter = len(re.findall(r"[0-9A-Za-zÄÖÜäöüß][\wÄÖÜäöüß\-/.,]*", t))
    teile = [x.strip() for x in re.split(r",(?!\d)|\(|\)", t) if x.strip()]
    sub = [bool(NEBEN.match(", " + x)) for x in teile]
    if teile:
        sub[0] = bool(VORSUB.match(teile[0]))
    neben = sum(sub) + t.count("(")
    # Nebensätze vor dem Hauptsatz: Satz beginnt mit Nebensatz, der nächste Teil ist wieder einer
    vorfeld = 0
    for s in sub:
        if not s:
            break
        vorfeld += 1
    # Einschub: Nebensatz, nach dem der Hauptsatz mit einem kleingeschriebenen Wort weiterläuft
    einschub = any(sub[i] and i > 0 and not sub[i - 1] and i + 1 < len(teile) and not sub[i + 1]
                   and re.match(r"[a-zäöüß]", teile[i + 1]) and not KONJ.match(teile[i + 1])
                   and not KEIN_VERB.match(teile[i + 1])
                   for i in range(len(teile)))
    return woerter, neben, vorfeld, einschub


def _ns(n):
    return f"{n} Nebensatz" if n == 1 else f"{n} Nebensätze"


def satzbau(raw, p, add):
    for pos, t, erster in saetze(raw, p):
        w, n, vor, ein = satzmass(t)
        anfang = "„" + " ".join(t.split()[:12]) + " …“"
        gruende = []
        if w > SATZ_MAX_WOERTER:
            gruende.append(f"{w} Wörter")
        if n >= SATZ_MAX_NEBENSAETZE:
            gruende.append(f"{_ns(n)}")
        if vor >= 2:
            gruende.append(f"{vor} Nebensätze vor dem Hauptsatz")
        if n == 2 and w > 28:
            gruende.append(f"2 Nebensätze in {w} Wörtern")
        if ein and (w > 25 or n >= 2):
            gruende.append("Nebensatz mitten im Hauptsatz")
        if gruende:
            add(pos, "schachtelsatz", ", ".join(gruende) + " | " + anfang)
        elif erster and (w > ERSTER_MAX_WOERTER or (n >= ERSTER_MAX_NEBENSAETZE and w > 20) or ein):
            add(pos, "erster-satz", f"erster Satz im Abschnitt länger oder voller als nötig ({w} Wörter, {_ns(n)}"
                + (", Einschub" if ein else "") + "), ein normaler guter Satz reicht | " + anfang)


def files_from(only):
    if only:
        return [Path(x).resolve() for x in only]
    # Eigenständigkeitserklärung: vorgegebener Wortlaut der Uni, nicht prüfen
    return sorted(f for f in CHAPTER_DIR.glob("*.tex") if not f.name.startswith("00_"))


def run(only=None):
    """Für check.py: -> Liste (datei, regel, anzahl, beispielzeile)."""
    begriffe = load_begriffe()
    res = []
    for f in files_from(only):
        _raw, out = check_file(f, begriffe)
        c = Counter(r for _, r, _, _ in out)
        for regel, n in c.items():
            first = next(z for z, r, _, _ in out if r == regel)
            res.append((f, regel, n, first))
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", action="append")
    ap.add_argument("--summe", action="store_true")
    ap.add_argument("--regel", action="append", help="nur diese Regel(n)")
    a = ap.parse_args()
    begriffe = load_begriffe()
    total = Counter()
    for f in files_from(a.file):
        raw, out = check_file(f, begriffe)
        if a.regel:
            out = [o for o in out if o[1] in a.regel]
        rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
        c = Counter(r for _, r, _, _ in out)
        total.update(c)
        if a.summe:
            if c:
                print(f"{rel}: " + ", ".join(f"{r} {n}" for r, n in sorted(c.items())))
            continue
        for z, regel, msg, pos in out:
            if regel in ("schachtelsatz", "erster-satz"):
                print(f"{rel}:{z}: {regel}: {msg}")
            else:
                print(f"{rel}:{z}: {regel}: {msg} | …{snippet(raw, pos)}…")
    print(f"\nSumme: " + (", ".join(f"{r} {n}" for r, n in sorted(total.items())) or "keine Funde"))


if __name__ == "__main__":
    main()
