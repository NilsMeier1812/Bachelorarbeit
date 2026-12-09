"""Kap. 7, Versuch Sim-Real-Vergleich (alt V7): Gelenkwinkelverlauf der Fahrt zur Pose 1 für Abb. fig:v7_verlauf.
Eigenleistung, Claude für Nils, 09.12.2026.
Aufruf (aus Daten/kap8): python3 v7_verlauf_pose1.py
Liest uni-2026-12-07/v7_sim_real.zip (Ordner aufzeichnungen: Läufe vor 15:40 = Roboter, danach = Simulation,
siehe v7_sim_real.README.md), je Lauf ist.csv.gz (q_r_shoulder_pitch, q_r_elbow in rad) und ereignisse.csv
(Status „executing“/„reached“). Schritt 1 = Fahrt von der Startpose zur Pose 1 (vorne in Brusthöhe).
Zeit ab „executing“ des Schritts, von -0,3 s bis „reached“ + 0,4 s, ausgedünnt auf 20 Hz, Winkel in Grad.
Schreibt v7_verlauf_pose1_sim.csv und v7_verlauf_pose1_real.csv, Läufe durch eine Zeile nan getrennt."""
import csv, gzip, io, math, zipfile
Z = zipfile.ZipFile("uni-2026-12-07/v7_sim_real.zip")
PRE = "v7_sim_real/aufzeichnungen/"
runs = sorted({n[len(PRE):].split("/")[0] for n in Z.namelist() if n.startswith(PRE) and n[len(PRE):].count("/") >= 1})
runs = [r for r in runs if r]
SCHRITT = 1

def lese(r):
    ist = gzip.decompress(Z.read(f"{PRE}{r}/ist.csv.gz")).decode()
    rd = list(csv.DictReader(l for l in io.StringIO(ist) if not l.startswith("#")))
    ev = list(csv.DictReader(l for l in io.StringIO(Z.read(f"{PRE}{r}/ereignisse.csv").decode()) if not l.startswith("#")))
    ex = [float(e["t_s"]) for e in ev if e["quelle"] == "status" and '"executing"' in e["inhalt"]]
    rc = [float(e["t_s"]) for e in ev if e["quelle"] == "status" and '"reached"' in e["inhalt"]]
    return rd, ex[SCHRITT], rc[SCHRITT]

for gruppe, auswahl in (("real", [r for r in runs if r < "2026-12-07_15-40"]),
                        ("sim", [r for r in runs if r > "2026-12-07_15-40"])):
    with open(f"v7_verlauf_pose1_{gruppe}.csv", "w") as f:
        f.write("t,schulter,ellbogen\n")
        for r in auswahl:
            rd, t0, t1 = lese(r)
            naechste = -0.3
            for d in rd:
                t = float(d["t_s"]) - t0
                if -0.3 <= t <= t1 - t0 + 0.4 and t >= naechste:
                    f.write(f"{t:.3f},{math.degrees(float(d['q_r_shoulder_pitch'])):.2f},{math.degrees(float(d['q_r_elbow'])):.2f}\n")
                    naechste += 0.05
            f.write("nan,nan,nan\n")
            print(gruppe, r, "Fahrtdauer", round(t1 - t0, 2), "s")
