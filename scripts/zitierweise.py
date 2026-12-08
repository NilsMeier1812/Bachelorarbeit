#!/usr/bin/env python3
"""Zitierweise im PDF: Satzquellen und Absatzquellen (Betreuerin, 08.12.2026).

Im LaTeX trägt weiter jeder Satz seinen Beleg (\\cite{X}\\ev{X.NN}). Sichtbar im PDF sein soll aber nur:
  * Satzquelle: [n] vor dem Punkt.
  * Haben zwei oder mehr direkt aufeinanderfolgende Sätze dieselbe Quelle, nur beim letzten.
  * Hat ein Absatz nur eine einzige Quelle (jeder Satz belegt, alle mit derselben Quelle),
    einmal hinter dem letzten Punkt des Absatzes: Absatzquelle.

Makros (ba-makros.tex):
  \\cite{X}\\ev{X.NN}    sichtbare Satzquelle (wie bisher)
  \\icite{X}\\ev{X.NN}   interner Satzbeleg, im PDF unsichtbar (zählt für check.py wie \\cite)
  \\acite{X}            Absatzquelle hinter dem letzten Punkt, ohne \\ev (die Belege stehen an den Sätzen)

Das Skript bestimmt je Absatz die Soll-Form und vergleicht sie mit dem Text:
  FEHLER   \\icite ohne sichtbaren Vermerk danach, \\acite an falscher Stelle oder in falschem Absatz
  HINWEIS  sichtbare Satzquelle, die wegfallen kann, bzw. fehlende Absatzquelle
Mit --fix wird die Soll-Form geschrieben (idempotent). Konservativ: Absätze mit Umgebungen,
\\item, Fußnoten oder Formeln bleiben unverändert, ebenso Zitate mitten im Satz und Zitate mit Seitenangabe.
Ein Satz ohne Zitat unterbricht eine Folge, und ein Absatz mit unbelegtem Satz bekommt keine Absatzquelle.

  python3 scripts/zitierweise.py [--file Kapitel/x.tex ...] [--fix] [--zeigen]
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_DIR = ROOT / "Kapitel"

CLUSTER_ITEM = re.compile(
    r"\\(?P<cmd>i?cite)(?P<opts>(?:\s*\[[^\]]*\]){0,2})\s*\{(?P<keys>[^}]+)\}\s*\\ev\{(?P<ids>[^}]*)\}")
ACITE_RE = re.compile(r"[ \t~]*\\acite\{(?P<keys>[^}]+)\}")
ANY_CITE = re.compile(r"\\[A-Za-z]*cite[a-z]*\b")
SKIP_RE = re.compile(r"\\begin\{|\\end\{|\\item\b|\\footnote|\\\[|\$\$|\\caption|\\(?:sub)*section\b|\\chapter\b|"
                     r"\\paragraph\b|\\label\{|(?<!\\)&|\\\\")
HEAD_LINE = re.compile(r"^\s*\\(?:chapter|(?:sub)*section|paragraph|label|FloatBarrier|noindent|vspace|clearpage|"
                       r"newpage|input|centering)\b")
# Abkürzungen, nach denen ein Punkt kein Satzende ist (alles andere trennt, das ist die sichere Seite)
ABK = {"z", "B", "d", "h", "u", "a", "bzw", "vgl", "ca", "Abb", "Tab", "Kap", "Nr", "S", "ggf", "inkl",
       "evtl", "sog", "al", "o", "Ä", "i", "R", "e", "V", "s", "max", "min", "Hrsg", "Bd"}


def mask_comments(text):
    """Kommentare durch Leerzeichen gleicher Länge ersetzen (Positionen bleiben gleich)."""
    return re.sub(r"(?<!\\)%[^\n]*", lambda m: " " * len(m.group(0)), text)


def paragraphs(raw, masked):
    """(start, end) je Absatz. Trenner sind echte Leerzeilen im Rohtext (Kommentarzeilen trennen nicht)."""
    out, pos, start = [], 0, None
    for line in raw.split("\n"):
        end = pos + len(line)
        blank = line.strip() == ""
        mline = masked[pos:end]
        head = bool(HEAD_LINE.match(mline)) or mline.strip() == ""  # Kopfzeile oder reine Kommentarzeile
        if blank:
            if start is not None:
                out.append((start, last_end))
            start = None
        elif start is None:
            if not head:
                start, last_end = pos, end
        else:
            if mline.strip():
                last_end = end
        pos = end + 1
    if start is not None:
        out.append((start, last_end))
    return out


def sentence_ends(seg):
    """Indizes (exklusiv) der Satzenden im maskierten Absatz."""
    ends = []
    for m in re.finditer(r"[.!?](?=\s+\S|\s*$)", seg):
        i = m.start()
        if seg[i] == ".":
            w = re.search(r"([A-Za-zÄÖÜäöüß]+)$", seg[:i])
            if w and w.group(1) in ABK and seg[i - len(w.group(1)) - 1: i - len(w.group(1))] in (" ", "~", "(", "", "\n", "."):
                # 'z. B.' usw.; ein Wort wie 'Abb' am Satzende ohne Leerzeichen davor ist selten
                nxt = seg[m.end():].lstrip()
                if nxt and not nxt.startswith("\\"):
                    continue
        ends.append(m.end())
    if not ends or seg[ends[-1]:].strip():
        ends.append(len(seg.rstrip()))
    return ends


def clusters(seg):
    """Folgen von \\cite/\\icite+\\ev, nur durch Leerraum/~ getrennt."""
    res, items = [], list(CLUSTER_ITEM.finditer(seg))
    cur = []
    for it in items:
        if cur and seg[cur[-1].end(): it.start()].strip(" \t\n~") == "":
            cur.append(it)
        else:
            if cur:
                res.append(cur)
            cur = [it]
    if cur:
        res.append(cur)
    return res


def analyse(raw):
    """Liefert Liste von Absätzen mit Ist- und Soll-Form."""
    masked = mask_comments(raw)
    result = []
    for a, b in paragraphs(raw, masked):
        seg = masked[a:b]
        if not ANY_CITE.search(seg):
            continue
        par = {"start": a, "end": b, "skip": None, "cl": [], "acite": None, "soll_acite": None}
        ac = list(ACITE_RE.finditer(seg))
        if SKIP_RE.search(seg):
            par["skip"] = "Umgebung/Formel/Fußnote im Absatz"
        elif len(ac) > 1:
            par["skip"] = "mehrere \\acite"
        if ac:
            par["acite"] = ac[-1]
        seg_noac = ACITE_RE.sub(lambda m: " " * len(m.group(0)), seg)
        cls = clusters(seg_noac)
        ends = sentence_ends(seg_noac)
        # Sätze klassifizieren
        sents, s0 = [], 0
        for e in ends:
            sents.append({"a": s0, "e": e, "cl": [], "kind": "none", "keys": None})
            s0 = e
        for c in cls:
            for s in sents:
                if s["a"] <= c[0].start() < s["e"]:
                    s["cl"].append(c)
                    break
        for s in sents:
            if not s["cl"]:
                continue
            c = s["cl"][-1]
            tail = seg_noac[c[-1].end(): s["e"]].strip()
            opts = any(it.group("opts").strip() for it in c)
            other = ANY_CITE.search(seg_noac[s["a"]: c[0].start()])
            if len(s["cl"]) == 1 and tail in (".", "!", "?") and not opts and not other:
                s["kind"] = "end"
                s["keys"] = frozenset(k.strip() for it in c for k in it.group("keys").split(",") if k.strip())
            else:
                s["kind"] = "fixed"
        # weitere Zitatformen (\textcite o. Ä.) ohne \ev machen den Satz fest
        for s in sents:
            if s["kind"] == "none" and ANY_CITE.search(seg_noac[s["a"]: s["e"]]):
                s["kind"] = "fixed"
        par["sents"] = sents
        # Soll-Form
        soll = {}
        real = [s for s in sents if seg_noac[s["a"]: s["e"]].strip()]
        if par["skip"] is None:
            if (len(real) >= 2 and all(s["kind"] == "end" for s in real)
                    and len({s["keys"] for s in real}) == 1 and len(real[0]["keys"]) == 1):
                for s in real:
                    soll[id(s["cl"][0])] = "icite"
                par["soll_acite"] = next(iter(real[0]["keys"]))
            else:
                for i, s in enumerate(real):
                    if s["kind"] != "end":
                        continue
                    nxt = real[i + 1] if i + 1 < len(real) else None
                    hide = nxt is not None and nxt["kind"] == "end" and nxt["keys"] == s["keys"]
                    soll[id(s["cl"][0])] = "icite" if hide else "cite"
        par["soll"] = soll
        par["allcl"] = cls
        result.append(par)
    return result


def befunde(raw, rel):
    """(fehler, hinweise) als Listen von 'datei:zeile: text'."""
    fehler, hinweise = [], []

    def ln(pos):
        return raw.count("\n", 0, pos) + 1

    for p in analyse(raw):
        a = p["start"]
        if p["skip"]:
            for c in p["allcl"]:
                for it in c:
                    if it.group("cmd") == "icite":
                        fehler.append(f"{rel}:{ln(a + it.start())}: \\icite in nicht prüfbarem Absatz "
                                      f"({p['skip']}), dort sichtbares \\cite verwenden")
            if p["acite"]:
                fehler.append(f"{rel}:{ln(a + p['acite'].start())}: \\acite in nicht prüfbarem Absatz ({p['skip']})")
            continue
        for s in p["sents"]:
            for c in s["cl"]:
                soll = p["soll"].get(id(c))
                for it in c:
                    ist = it.group("cmd")
                    if ist == "icite" and soll != "icite":
                        fehler.append(f"{rel}:{ln(a + it.start())}: \\icite{{{it.group('keys')}}} ohne sichtbaren "
                                      "Vermerk (kein Folgesatz mit derselben Quelle, keine Absatzquelle)")
                    elif ist == "cite" and soll == "icite":
                        hinweise.append(f"{rel}:{ln(a + it.start())}: \\cite{{{it.group('keys')}}} kann im PDF "
                                        "wegfallen (Folgesatz oder Absatz hat dieselbe Quelle)")
        ac, sa = p["acite"], p["soll_acite"]
        if ac and ac.group("keys").strip() != sa:
            fehler.append(f"{rel}:{ln(a + ac.start())}: \\acite{{{ac.group('keys')}}} passt nicht: Absatzquelle nur, "
                          "wenn jeder Satz des Absatzes mit genau dieser einen Quelle belegt ist")
        elif ac and raw[a:p["end"]][ac.end():].strip():
            fehler.append(f"{rel}:{ln(a + ac.start())}: \\acite muss am Absatzende hinter dem letzten Punkt stehen")
        elif sa and not ac:
            hinweise.append(f"{rel}:{ln(a)}: Absatz hat nur die Quelle {sa}, Absatzquelle \\acite{{{sa}}} möglich")
    return fehler, hinweise


def fix(raw):
    edits = []  # (start, end, neu)
    for p in analyse(raw):
        if p["skip"]:
            continue
        a = p["start"]
        for s in p["sents"]:
            for c in s["cl"]:
                soll = p["soll"].get(id(c))
                if soll is None:
                    continue
                for it in c:
                    if it.group("cmd") != soll:
                        edits.append((a + it.start("cmd"), a + it.end("cmd"), soll))
        ac, sa = p["acite"], p["soll_acite"]
        if ac and (not sa or ac.group("keys").strip() != sa):
            edits.append((a + ac.start(), a + ac.end(), ""))
            ac = None
        if sa and not ac:
            edits.append((p["end"], p["end"], f" \\acite{{{sa}}}"))
    for s, e, neu in sorted(edits, reverse=True):
        raw = raw[:s] + neu + raw[e:]
    return raw


def files(only):
    if only:
        return [Path(f).resolve() for f in only]
    return sorted(CHAPTER_DIR.rglob("*.tex"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", action="append")
    ap.add_argument("--fix", action="store_true", help="Soll-Form in die Dateien schreiben")
    ap.add_argument("--zeigen", action="store_true", help="auch Hinweise einzeln ausgeben")
    args = ap.parse_args()
    nf = nh = 0
    for f in files(args.file):
        raw = f.read_text(encoding="utf-8")
        rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
        if args.fix:
            neu = fix(raw)
            if neu != raw:
                f.write_text(neu, encoding="utf-8")
                raw = neu
                print(f"{rel}: umgestellt")
        fe, hi = befunde(raw, rel)
        nf += len(fe)
        nh += len(hi)
        for x in fe:
            print("FEHLER  " + x)
        if args.zeigen:
            for x in hi:
                print("HINWEIS " + x)
        elif hi:
            print(f"{rel}: {len(hi)} Hinweise (--zeigen)")
    print(f"Zitierweise: {nf} Fehler, {nh} Hinweise")
    sys.exit(1 if nf else 0)


if __name__ == "__main__":
    main()
