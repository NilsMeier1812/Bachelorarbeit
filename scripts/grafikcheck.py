#!/usr/bin/env python3
"""Layout-Prüfung der Abbildungen im Arbeits-PDF (Nils, 02.12.2026).

  python3 scripts/grafikcheck.py --kapitel 7            alle Abbildungen von Kap. 7
  python3 scripts/grafikcheck.py --label fig:regelkette nur diese Abbildung(en)
  python3 scripts/grafikcheck.py                        ganze Arbeit
  python3 scripts/grafikcheck.py --kapitel 7 --nur-fehler

Braucht einen aktuellen Build (python3 scripts/build.py). Vermisst jede Abbildung so, wie sie im 12-pt-PDF steht:
Kästen (geschlossene Pfade), Texte (Wörter, zu Beschriftungen zusammengefasst) und Linien/Pfeile. Geprüft wird nach
den Regeln in Richtlinien-BA.md §6.6. FEHLER sind sichtbare Defekte (Überlappung, Text über Rand oder Linie),
WARNUNG sind Abweichungen vom Raster (Innenabstand, Zentrierung, gleiche Größen, bündige Kanten, Abstände).
Je Abbildung entsteht ein Bild mit nummerierten Markierungen unter ../ba-build/grafikcheck/. Das Bild bleibt
die Grundlage: Ob eine Warnung gewollt ist, entscheidet das Modell beim Ansehen. Fotos und eingebundene
Rastergrafiken werden nur gemeldet, nicht vermessen.
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abbildungen as ab  # noqa: E402

OUT = ab.BUILD / "grafikcheck"
MM = 72 / 25.4

# ---- Schwellen in pt (Richtlinien-BA.md §6.6) ----
TOL = 0.6            # Messtoleranz (Strichstärke, Rundung)
PAD_MIN = 2.0        # Mindestabstand Text zu Kastenrand innen (ba block: inner sep 3 pt)
ZENTR = 2.0          # erlaubte Differenz oben/unten bzw. links/rechts in einem Kasten
GRUPPE = 3.0         # erlaubte Differenz der Innenabstände eines Rahmens mit Inhalt
GLEICH = 1.0         # Kästen einer Reihe/Spalte: Höhe/Breite/Kanten gelten ab dieser Differenz als ungleich
BUENDIG = 4.0        # Kanten näher als das gelten als „gemeint bündig“
REIHE = 3.0          # Mittelpunkte näher als das gelten als eine Reihe/Spalte
ABSTAND = 2.5        # erlaubte Differenz der Zwischenräume in einer Reihe/Spalte
NAH = 1.5            # Text näher als das an einer Linie oder einem fremden Kasten „klebt“


def inter(a, b, shrink=0.0):
    return (min(a[2], b[2]) - max(a[0], b[0]) > shrink) and (min(a[3], b[3]) - max(a[1], b[1]) > shrink)


def contains(a, b, tol=TOL):
    return a[0] - tol <= b[0] and a[1] - tol <= b[1] and a[2] + tol >= b[2] and a[3] + tol >= b[3]


def union(bs):
    return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))


def dist(a, b):
    dx = max(0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0, max(a[1], b[1]) - min(a[3], b[3]))
    return (dx * dx + dy * dy) ** 0.5


def seg_hits_box(p, q, b):
    """Liang-Barsky: schneidet die Strecke p-q das Rechteck b?"""
    x0, y0 = p
    dx, dy = q[0] - x0, q[1] - y0
    t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, x0 - b[0]), (dx, b[2] - x0), (-dy, y0 - b[1]), (dy, b[3] - y0)):
        if pp == 0:
            if qq < 0:
                return False
        else:
            t = qq / pp
            if pp < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
    return t0 < t1


class Fig:
    def __init__(self, page, region):
        import pdfplumber  # noqa: F401
        self.region = region
        c = page.crop(region, strict=False)
        self.boxes, self.lines, self.texts = [], [], []
        self.gestrichelt = set()
        self.formen = []   # Hüllboxen aller Formen (auch nicht rechteckige, z. B. Rahmen mit Aussparung)
        self.masken = []   # gefüllte Flächen: verdecken Linien, die dahinter laufen
        self.bilder = len(c.images)
        for o in list(c.curves) + list(c.rects):
            bb = (o["x0"], o["top"], o["x1"], o["bottom"])
            w, h = bb[2] - bb[0], bb[3] - bb[1]
            pts = o.get("pts") or [(bb[0], bb[1]), (bb[2], bb[1]), (bb[2], bb[3]), (bb[0], bb[3]), (bb[0], bb[1])]
            closed = o.get("object_type") == "rect" or (abs(pts[0][0] - pts[-1][0]) < 0.5 and abs(pts[0][1] - pts[-1][1]) < 0.5)
            self.formen.append(bb)
            if closed and o.get("fill"):
                self.masken.append(bb)
            weiss = o.get("non_stroking_color") in (1, 1.0, (1,), (1.0,), (1, 1, 1), (1.0, 1.0, 1.0), [1], [1.0])
            sichtbar = o.get("stroke") or (o.get("fill") and not weiss)
            # nur rechteckige Formen sind Kästen (Punkte liegen auf dem Rand der Hüllbox); Flächen wie Hüllen nicht
            eckig = sum(min(abs(x - bb[0]), abs(x - bb[2]), abs(y - bb[1]), abs(y - bb[3])) < 3.5 for x, y in pts) >= 0.9 * len(pts)
            if closed and sichtbar and eckig and w >= 10 and h >= 7:
                if not any(all(abs(bb[i] - x[i]) < 1.0 for i in range(4)) for x in self.boxes):
                    self.boxes.append(bb)
                    if o.get("dash") and o["dash"][0]:
                        self.gestrichelt.add(bb)
            elif not closed:
                self.lines.append([(float(x), float(y)) for x, y in pts])
        for o in c.lines:
            self.lines.append([(float(x), float(y)) for x, y in o["pts"]])
        # Kandidaten für Trenner zwischen Teilbildern (ba trenner): gerade, lange, senkrechte oder waagerechte Strecken
        self.gerade = []
        for o in list(c.lines) + [o for o in c.curves if len(o.get("pts") or []) == 2]:
            col = o.get("stroking_color")
            # nur in der Trennerfarbe baHellgrau (RGB 217/217/217), sonst sind es Achsen, Pfeile, Hilfslinien
            if not (isinstance(col, (tuple, list)) and len(col) == 3 and all(abs(v - 0.851) < 0.02 for v in col)):
                continue
            ln = [(float(x), float(y)) for x, y in o["pts"]]
            if True:
                (x0, y0), (x1, y1) = ln
                if abs(x0 - x1) < 0.5 and abs(y1 - y0) > 40:
                    self.gerade.append(("senkrecht", (x0 + x1) / 2, min(y0, y1), max(y0, y1)))
                elif abs(y0 - y1) < 0.5 and abs(x1 - x0) > 40:
                    self.gerade.append(("waagerecht", (y0 + y1) / 2, min(x0, x1), max(x0, x1)))
        # x_tolerance klein, sonst klebt pdfplumber Wörter ohne Leerzeichen zusammen; gedrehte Schrift auslassen
        c = c.filter(lambda o: o.get("object_type") != "char" or o.get("upright", True))
        words = c.extract_words(extra_attrs=["size"], x_tolerance=1.5, keep_blank_chars=False, use_text_flow=False)
        words.sort(key=lambda w: (round(w["top"]), w["x0"]))
        labels = []
        for w in words:
            bb = [w["x0"], w["top"], w["x1"], w["bottom"]]
            for lab in labels:
                if abs(lab["bb"][1] - bb[1]) < 1.2 and 0 <= bb[0] - lab["bb"][2] < 0.6 * w["size"]:
                    lab["bb"] = [lab["bb"][0], min(lab["bb"][1], bb[1]), bb[2], max(lab["bb"][3], bb[3])]
                    lab["text"] += " " + w["text"]
                    break
            else:
                labels.append({"bb": bb, "text": w["text"]})
        self.texts = [(tuple(l["bb"]), l["text"]) for l in labels]

    def parent(self, bb, exclude=None):
        cands = [b for b in self.boxes if b != exclude and contains(b, bb) and b != bb]
        return min(cands, key=lambda b: (b[2] - b[0]) * (b[3] - b[1])) if cands else None


def pruefen(f):
    out = []   # (art, bbox, meldung)
    T, B = f.texts, f.boxes

    def kurz(t):
        return "„" + (t if len(t) <= 28 else t[:26] + "…") + "“"

    # F1 Text überlappt Text
    for i in range(len(T)):
        for j in range(i + 1, len(T)):
            if inter(T[i][0], T[j][0], 0.8):
                out.append(("FEHLER", union([T[i][0], T[j][0]]), f"Texte überlappen: {kurz(T[i][1])} und {kurz(T[j][1])}"))
    def art(tx):   # Formelzeichen/Kurzlabels an Geometrie (P, C, 1) sind oft gewollt: nur Warnung
        return "WARNUNG" if len(tx.replace(" ", "")) <= 2 else "FEHLER"

    # F2 Text schneidet Kastenrand
    for tb, tx in T:
        for b in B:
            if inter(tb, b, 0.8) and not contains(b, tb, 0.4) and not contains(tb, b):
                if b in f.gestrichelt and any(contains(m, tb, 0.4) and not contains(m, b) for m in f.masken):
                    out.append(("WARNUNG", tb, f"Beschriftung {kurz(tx)} liegt auf einer gestrichelten Rahmenlinie (verdeckt sie)"))
                else:
                    out.append((art(tx), tb, f"Text {kurz(tx)} ragt über einen Kastenrand"))
    # F3 Kästen überlappen teilweise
    for i in range(len(B)):
        for j in range(i + 1, len(B)):
            a, b = B[i], B[j]
            if inter(a, b, 1.0) and not contains(a, b, 1.0) and not contains(b, a, 1.0):
                out.append(("FEHLER", union([a, b]), "Kästen überlappen sich teilweise"))
    # F4 Linie/Pfeil durch Text
    for tb, tx in T:
        inner = (tb[0] + 0.8, tb[1] + 1.0, tb[2] - 0.8, tb[3] - 1.0)
        if inner[2] <= inner[0] or inner[3] <= inner[1]:
            continue
        deck = [m for m in f.masken if contains(m, tb, 0.4)]
        for ln in f.lines:
            # Linie läuft hinter einer gefüllten Fläche (Kasten, Beschriftungshintergrund) durch: verdeckt, kein Fund
            if any(not all(contains(m, (x, y, x, y), 0.4) for x, y in ln) for m in deck):
                continue
            if any(seg_hits_box(ln[k], ln[k + 1], inner) for k in range(len(ln) - 1)):
                out.append((art(tx), tb, f"Linie oder Pfeil läuft durch Text {kurz(tx)}"))
                break
    # Inhalt je Kasten
    kinder = {b: [c for c in B if c != b and f.parent(c) == b] for b in B}
    texte = {b: [t for t in T if f.parent(t[0]) == b] for b in B}
    for b in B:
        ks, ts = kinder[b], texte[b]
        if not ks and ts:
            # W1/W2 Blatt-Kasten mit Text: Mindestabstand und Zentrierung
            u = union([t[0] for t in ts])
            g = {"oben": u[1] - b[1], "unten": b[3] - u[3], "links": u[0] - b[0], "rechts": b[2] - u[2]}
            eng = [k for k, v in g.items() if v < PAD_MIN]
            if eng:
                out.append(("WARNUNG", b, f"Text {kurz(ts[0][1])} zu nah am Rand ({', '.join(f'{k} {g[k]:.1f} pt' for k in eng)}, mind. {PAD_MIN:g} pt)"))
            if abs(g["oben"] - g["unten"]) > ZENTR:
                out.append(("WARNUNG", b, f"Text {kurz(ts[0][1])} nicht vertikal mittig (oben {g['oben']:.1f} pt, unten {g['unten']:.1f} pt)"))
            # linksbündiger Text (alle Zeilen gleich weit links, nahe am Innenabstand) ist gewollt, nicht prüfen
            linksb = g["links"] <= 7 and all(abs(t[0][0] - u[0]) < 1.0 for t in ts)
            if not linksb and min(g["links"], g["rechts"]) > 5 and abs(g["links"] - g["rechts"]) > ZENTR + 1:
                out.append(("WARNUNG", b, f"Text {kurz(ts[0][1])} nicht waagerecht mittig (links {g['links']:.1f} pt, rechts {g['rechts']:.1f} pt)"))
        elif ks:
            # W3 Rahmen mit Kästen: Titelstreifen und gleichmäßige Innenabstände
            kb = union(ks)
            frei = [t for t in ts if not inter(t[0], kb, 0)]
            inhalt = [t for t in ts if inter(t[0], kb, 0)]
            cb = union(ks + [t[0] for t in inhalt])
            oben_t = [t for t in frei if t[0][3] <= cb[1] + TOL]
            unten_t = [t for t in frei if t[0][1] >= cb[3] - TOL]
            g = {"links": cb[0] - b[0], "rechts": b[2] - cb[2], "oben": cb[1] - b[1], "unten": b[3] - cb[3]}
            if oben_t:
                tt = union([t[0] for t in oben_t])
                a1, a2 = tt[1] - b[1], cb[1] - tt[3]
                if abs(a1 - a2) > ZENTR:
                    out.append(("WARNUNG", tt, f"Titel {kurz(oben_t[0][1])} nicht mittig zwischen Oberkante und Inhalt (oben {a1:.1f} pt, unten {a2:.1f} pt)"))
                g["oben"] = a2
            if unten_t:
                tt = union([t[0] for t in unten_t])
                a1, a2 = tt[1] - cb[3], b[3] - tt[3]
                if abs(a1 - a2) > ZENTR:
                    out.append(("WARNUNG", tt, f"Titel {kurz(unten_t[0][1])} nicht mittig zwischen Inhalt und Unterkante (oben {a1:.1f} pt, unten {a2:.1f} pt)"))
                g["unten"] = a1
            if abs(g["links"] - g["rechts"]) > GRUPPE:
                out.append(("WARNUNG", b, f"Rahmen: Innenabstand links {g['links']:.1f} pt, rechts {g['rechts']:.1f} pt"))
            if abs(g["oben"] - g["unten"]) > GRUPPE:
                out.append(("WARNUNG", b, f"Rahmen: Innenabstand oben {g['oben']:.1f} pt, unten {g['unten']:.1f} pt"
                            + (" (ohne Titelstreifen)" if oben_t or unten_t else "")))
    # W4/W5 Reihen und Spalten unter demselben Elternteil
    textkaesten = [b for b in B if texte[b] and not kinder[b]]
    gruppen = {}
    for b in textkaesten:
        gruppen.setdefault(f.parent(b), []).append(b)
    for _, bs in gruppen.items():
        for achse in ("reihe", "spalte"):
            mitte = (lambda b: (b[1] + b[3]) / 2) if achse == "reihe" else (lambda b: (b[0] + b[2]) / 2)
            bs2 = sorted(bs, key=mitte)
            cl, cur = [], [bs2[0]] if bs2 else []
            for b in bs2[1:]:
                if abs(mitte(b) - mitte(cur[-1])) < REIHE:
                    cur.append(b)
                else:
                    cl.append(cur)
                    cur = [b]
            if cur:
                cl.append(cur)
            for c in cl:
                if len(c) < 2:
                    continue
                if achse == "reihe":
                    c.sort(key=lambda b: b[0])
                    hs = [b[3] - b[1] for b in c]
                    if max(hs) - min(hs) > GLEICH:
                        out.append(("WARNUNG", union(c), f"Reihe aus {len(c)} Kästen ungleich hoch ({min(hs):.1f} bis {max(hs):.1f} pt)"))
                    gaps = [c[k + 1][0] - c[k][2] for k in range(len(c) - 1)]
                    # nur echte Reihen/Spalten (Abstände in derselben Größenordnung), keine weit getrennten Gruppen
                    if len(gaps) > 1 and max(gaps) - min(gaps) > ABSTAND and max(gaps) <= 3 * max(min(gaps), 5):
                        out.append(("WARNUNG", union(c), f"Reihe: ungleiche Zwischenräume ({', '.join(f'{x:.1f}' for x in gaps)} pt)"))
                else:
                    c.sort(key=lambda b: b[1])
                    ws = [b[2] - b[0] for b in c]
                    if max(ws) - min(ws) > GLEICH:
                        out.append(("WARNUNG", union(c), f"Spalte aus {len(c)} Kästen ungleich breit ({min(ws):.1f} bis {max(ws):.1f} pt)"))
                    gaps = [c[k + 1][1] - c[k][3] for k in range(len(c) - 1)]
                    # nur echte Reihen/Spalten (Abstände in derselben Größenordnung), keine weit getrennten Gruppen
                    if len(gaps) > 1 and max(gaps) - min(gaps) > ABSTAND and max(gaps) <= 3 * max(min(gaps), 5):
                        out.append(("WARNUNG", union(c), f"Spalte: ungleiche Zwischenräume ({', '.join(f'{x:.1f}' for x in gaps)} pt)"))
    # W6 fast, aber nicht ganz bündige Kanten (gilt für alle Kästen mit Text)
    for i in range(len(textkaesten)):
        for j in range(i + 1, len(textkaesten)):
            a, b = textkaesten[i], textkaesten[j]
            for k, name in ((0, "linke"), (2, "rechte"), (1, "obere"), (3, "untere")):
                d = abs(a[k] - b[k])
                if GLEICH < d < BUENDIG:
                    out.append(("WARNUNG", union([a, b]), f"{name} Kanten zweier Kästen um {d:.1f} pt versetzt (bündig oder deutlich versetzt)"))
                    break
    # W9 Nachbarkästen nebeneinander (bzw. übereinander) weder oben/unten noch mittig ausgerichtet
    # (Nils, 10.12.2026, Abb. Rückfallkette: „Ziel abgelehnt“ neben dem Abschlusskasten, beide Kanten um > 4 pt versetzt).
    # W6 meldet nur knapp versetzte Kanten (GLEICH bis BUENDIG); deutlich versetzte Nachbarn galten bisher als gewollt.
    # Gewollt ist aber nur: eine Kante bündig oder die Mitten gleich. Sonst Warnung.
    NACHBAR = 15 * MM
    for i in range(len(textkaesten)):
        for j in range(i + 1, len(textkaesten)):
            a, b = textkaesten[i], textkaesten[j]
            # nur nebeneinander: übereinander versetzte Spalten sind in Ablaufbildern oft gewollt (viele Fehlalarme)
            for quer, laengs, name in (((1, 3), (0, 2), "nebeneinander"),):
                lo, hi = quer
                ueberl = min(a[hi], b[hi]) - max(a[lo], b[lo])
                kleiner = min(a[hi] - a[lo], b[hi] - b[lo])
                if kleiner <= 0 or ueberl < 0.5 * kleiner:
                    continue
                # nur etwa gleich hohe Kästen (Höhe weicht < 25 % ab): ungleich hohe sind bewusst anders gesetzt
                if kleiner < 0.75 * max(a[hi] - a[lo], b[hi] - b[lo]):
                    continue
                # ein Kasten liegt quer ganz im Bereich des anderen (z. B. breiter Sammelkasten unter mehreren): gewollt
                if (a[lo] - TOL <= b[lo] and b[hi] <= a[hi] + TOL) or (b[lo] - TOL <= a[lo] and a[hi] <= b[hi] + TOL):
                    continue
                l0, l1 = laengs
                abst = max(a[l0], b[l0]) - min(a[l1], b[l1])
                if abst <= 0 or abst > NACHBAR:
                    continue
                zwischen = [c for c in textkaesten if c is not a and c is not b
                            and min(a[l1], b[l1]) - TOL <= c[l0] and c[l1] <= max(a[l0], b[l0]) + TOL
                            and min(c[hi], a[hi], b[hi]) - max(c[lo], a[lo], b[lo]) > 0]
                if zwischen:
                    continue
                d1, d2 = abs(a[lo] - b[lo]), abs(a[hi] - b[hi])
                dm = abs((a[lo] + a[hi]) - (b[lo] + b[hi])) / 2
                if d1 > GLEICH and d2 > GLEICH and dm > GLEICH:
                    kanten = ("oben", "unten") if name == "nebeneinander" else ("links", "rechts")
                    out.append(("WARNUNG", union([a, b]), f"zwei Kästen {name} nicht auf gleicher Höhe ({kanten[0]} {d1:.1f} pt, {kanten[1]} {d2:.1f} pt, Mitte {dm:.1f} pt versetzt)"))
    # W8 Trenner zwischen Teilbildern mittig: gleicher Abstand zur nächsten Kante links und rechts (bzw. oben/unten).
    # Trenner = lange gerade Linie, die keinen Kasten berührt und links wie rechts Inhalt hat.
    for lage, pos, a, e in f.gerade:
        if lage == "senkrecht":
            lb = (pos - 0.3, a, pos + 0.3, e)
            spanne = lambda o: o[1] < e and o[3] > a
            vor = lambda o: o[2] <= pos - 0.3
            nach = lambda o: o[0] >= pos + 0.3
            abst_v, abst_n = (lambda o: pos - o[2]), (lambda o: o[0] - pos)
            namen = ("links", "rechts")
        else:
            lb = (a, pos - 0.3, e, pos + 0.3)
            spanne = lambda o: o[0] < e and o[2] > a
            vor = lambda o: o[3] <= pos - 0.3
            nach = lambda o: o[1] >= pos + 0.3
            abst_v, abst_n = (lambda o: pos - o[3]), (lambda o: o[1] - pos)
            namen = ("oben", "unten")
        if any(inter(lb, b, -0.01) for b in B):
            continue   # Achse, Gitterlinie oder Verbindung an einem Kasten, kein Trenner
        objekte = f.formen + [t[0] for t in T] + [union([(x, y, x, y) for x, y in ln]) for ln in f.lines]
        objekte = [o for o in objekte if not inter(o, lb, -0.01)]   # der Trenner selbst und Linien, die ihn kreuzen
        objekte = [o for o in objekte if spanne(o)]
        v = [abst_v(o) for o in objekte if vor(o)]
        n = [abst_n(o) for o in objekte if nach(o)]
        if not v or not n:
            continue
        dv, dn = min(v), min(n)
        if abs(dv - dn) > GLEICH:
            out.append(("WARNUNG", lb, f"Trenner nicht mittig zwischen den Teilbildern ({namen[0]} {dv:.1f} pt, {namen[1]} {dn:.1f} pt)"))
    # W7 Text klebt an fremdem Kasten oder an einer Linie
    for tb, tx in T:
        for b in B:
            if not inter(tb, b, -0.01) and not contains(b, tb) and 0 < dist(tb, b) < NAH:
                out.append(("WARNUNG", tb, f"Text {kurz(tx)} nur {dist(tb, b):.1f} pt von einem Kasten entfernt"))
                break
    # doppelte Meldungen zusammenfassen
    seen, res = set(), []
    for o in out:
        k = (o[0], o[2], tuple(round(v) for v in o[1]))
        if k not in seen:
            seen.add(k)
            res.append(o)
    return res


def markieren(idx, region, funde, name):
    from PIL import Image, ImageDraw
    dpi = 110
    s = dpi / 72
    png = OUT / f"{name}.png"
    subprocess.run(["pdftoppm", "-f", str(idx + 1), "-l", str(idx + 1), "-r", str(dpi), "-png", "-singlefile",
                    "-x", str(int(region[0] * s)), "-y", str(int(region[1] * s)),
                    "-W", str(int((region[2] - region[0]) * s)), "-H", str(int((region[3] - region[1]) * s)),
                    str(ab.PDF), str(png.with_suffix(""))], check=True)
    im = Image.open(png).convert("RGB")
    d = ImageDraw.Draw(im)
    for n, (art, bb, _) in enumerate(funde, 1):
        col = (220, 30, 30) if art == "FEHLER" else (230, 130, 0)
        r = [(bb[0] - region[0]) * s - 2, (bb[1] - region[1]) * s - 2, (bb[2] - region[0]) * s + 2, (bb[3] - region[1]) * s + 2]
        d.rectangle(r, outline=col, width=2)
        d.rectangle([r[0], r[1] - 13, r[0] + 9 + 7 * len(str(n)), r[1]], fill=col)
        d.text((r[0] + 3, r[1] - 12), str(n), fill=(255, 255, 255))
    im.save(png)
    return png


def region_von(idx, nummer):
    W, H, lines = ab.zeilen(idx)
    import re
    cap = [l for l in lines if re.match(r"Abbildung\s+" + re.escape(nummer) + r"[:.]", l[4])]
    if not cap:
        return None
    c = cap[0]
    breite = max((l[2] - l[0]) for l in lines) if lines else W
    body = [l for l in lines if l[3] < c[1] and (l[3] - l[1]) >= 10.3 and (l[2] - l[0]) > 0.6 * breite and l[1] > 60]
    oben = max((l[3] for l in body), default=60.0)
    return (40.0, oben + 2, W - 40.0, c[1] - 3)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kapitel")
    ap.add_argument("--label", action="append")
    ap.add_argument("--nur-fehler", action="store_true", help="Warnungen nicht ausgeben")
    a = ap.parse_args()
    if not ab.PDF.exists():
        sys.exit("Kein Build vorhanden: python3 scripts/build.py")
    import pdfplumber
    idx = ab.seiten_index()
    figs = ab.figuren()
    if a.label:
        figs = [f for f in figs if f[0] in a.label]
    elif a.kapitel:
        figs = [f for f in figs if f[1].split(".")[0] == a.kapitel]
    OUT.mkdir(parents=True, exist_ok=True)
    summe = {"FEHLER": 0, "WARNUNG": 0}
    with pdfplumber.open(str(ab.PDF)) as pdf:
        for label, nummer, seite in figs:
            i = idx.get(seite)
            if i is None:
                continue
            region = region_von(i, nummer)
            if region is None:
                print(f"Abb. {nummer} ({label}): Bildunterschrift nicht gefunden, übersprungen")
                continue
            f = Fig(pdf.pages[i], region)
            if f.bilder and not f.boxes and len(f.texts) < 3:
                print(f"Abb. {nummer} ({label}), S. {seite}: Rastergrafik/Foto, nicht vermessen")
                continue
            funde = pruefen(f)
            if a.nur_fehler:
                funde = [x for x in funde if x[0] == "FEHLER"]
            for x in funde:
                summe[x[0]] += 1
            tex, grafik = ab.grafikdatei(label)
            quelle = next((g for g in grafik if g.startswith("Bilder/")), tex)
            kopf = f"Abb. {nummer} ({label}), S. {seite}, {quelle}: {len(f.boxes)} Kästen, {len(f.texts)} Texte"
            if not funde:
                print(kopf + ": keine Funde")
                continue
            png = markieren(i, region, funde, f"abb-{nummer}-{label.split(':', 1)[1]}")
            print(kopf + f", Markierungen: {png}")
            for n, (art, _, msg) in enumerate(funde, 1):
                print(f"  {n:>2}. {art}: {msg}")
    print(f"\nSumme: {summe['FEHLER']} Fehler, {summe['WARNUNG']} Warnungen")


if __name__ == "__main__":
    main()
