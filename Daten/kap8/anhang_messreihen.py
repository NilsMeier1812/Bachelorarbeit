#!/usr/bin/env python3
"""Tabellenzeilen für Anhang D (Messreihen) aus den Zip-Dateien in Daten/kap8/ erzeugen.

Aufruf aus der Repo-Wurzel: python3 Daten/kap8/anhang_messreihen.py
Gibt die LaTeX-Zeilen für tab:anh_echtzeit, tab:anh_planer und tab:anh_nothalt aus (Thread „Anhang stimmig aufbauen“, 08.12.2026).
"""
import csv, io, math, statistics as st, zipfile
from pathlib import Path

B = Path(__file__).resolve().parent


def rows(zipf, name):
    t = zipfile.ZipFile(B / zipf).read(name).decode()
    return list(csv.DictReader(io.StringIO("\n".join(l for l in t.splitlines() if not l.startswith("#")))))


def de(x, n):
    return f"{x:.{n}f}".replace(".", ",")


FALL = {"stillstand": "Stand", "arm": "Armfahrten", "gehen": "Gehen"}
KREIS = {"arm_regler": "Armregler", "lauf_regler": "Ersatzregler", "sim_zustand": "Simulationszustand"}

print("% tab:anh_echtzeit")
k = rows("uni-2026-12-04/v4_echtzeit.zip", "v4_echtzeit/2026-12-04_10-08-05/kreise.csv")
e = rows("uni-2026-12-04/v4_echtzeit.zip", "v4_echtzeit/2026-12-04_10-08-05/echtzeitfaktor.csv")
for f, fn in FALL.items():
    v = [float(r["echtzeitfaktor"]) for r in e if r["fall"] == f]
    print(f"% {fn}: Echtzeitfaktor Mittel {de(st.mean(v),3)}, kleinstes 1-s-Fenster {de(min(v),2)}, n={len(v)}")
    for kr, kn in KREIS.items():
        r = next(r for r in k if r["fall"] == f and r["kreis"] == kr)
        ms = lambda c: de(float(r[c]) * 1000, 1)
        print(f"        {fn} & {kn} & {de(float(r['soll_hz']),0)} & {de(float(r['ist_hz_wand']),1)} & "
              f"{ms('dt_p50_s')} & {ms('dt_p95_s')} & {ms('dt_p99_s')} & {ms('dt_max_s')}\\\\")

print("% tab:anh_planer")
GR = {"frei": "frei", "tisch": "Tisch", "hindernis_mitte": "Hindernis", "ziel_nah_tisch": "nah am Tisch",
      "hand_auf_tisch": "Hand auf Tisch", "beidarmig": "beidarmig", "unerreichbar": "unerreichbar", "zufall": "Zufall"}
GRUND = {"no_path_found": "keine Bahn", "goal_in_collision": "Ziel in Kollision", "ik_failed": "keine IK-Lösung"}
pre = "headless-2026-12-03/v6_armplaner/"
f = rows("headless-2026-12-03.zip", pre + "faelle.csv")
l = rows("headless-2026-12-03.zip", pre + "laeufe.csv")
for c in f:
    lr = [r for r in l if r["fall"] == c["id"]]
    ok = sum(int(r["erfolg"]) for r in lr)
    pz = [float(r["planzeit_wand_s"]) * 1000 for r in lr]
    ab = [float(r["abstand_min_mitte_m"]) for r in lr if int(r["erfolg"])]
    ab = [a for a in ab if math.isfinite(a)]
    grund = "" if ok == len(lr) else ", ".join(sorted(GRUND.get(g, g) for g in {r["grund"] for r in lr if not int(r["erfolg"])}))
    print(f"        {c['id']} & {GR[c['gruppe']]} & {ok}/{len(lr)} & {de(st.median(pz),0)} & {de(max(pz),0)} & "
          f"{de(min(ab)*100,1) if ab else '--'} & {grund}\\\\")

print("% tab:anh_nothalt")
n1 = rows("uni-2026-12-07/v8_real.zip", "v8_real/nothalt_real.csv")
n2 = rows("uni-2026-12-07/v8_real_handy.zip", "v8_real_handy/nothalt_real.csv")
for wer, liste in (("Controller", n1[:5]), ("Bedienoberfläche", n1[5:11]), ("Smartphone", n2)):
    for i, r in enumerate(liste, 1):
        ruhe = de(float(r["t_hand_ruhe_ms"]) / 1000, 1) if r["t_hand_ruhe_ms"] else "--"
        print(f"        {wer} & {i} & {de(float(r['t_antrieb_aus_ms']),0)} & {de(float(r['nachlauf_ziel_mm']),1)} & "
              f"{de(float(r['absacken_mm']),0)} & {ruhe}\\\\")
