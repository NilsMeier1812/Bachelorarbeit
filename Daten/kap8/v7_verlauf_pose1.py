"""Kap. 7, Versuch Sim-Real-Vergleich (alt V7): Gelenkwinkelverlauf der Fahrt zur Pose 1 für Abb. fig:v7_verlauf.
Eigenleistung, Claude für Nils, 09.12.2026, am 17.12.2026 auf Wunsch von Nils auf normierte Zeit umgestellt.
Aufruf (aus Daten/kap8): python3 v7_verlauf_pose1.py
Liest uni-2026-12-07/v7_sim_real.zip (Läufe vor 15:40 = Roboter, danach = Simulation), je Lauf ist.csv.gz und
ereignisse.csv. Schritt 1 = Fahrt von der Startpose zur Pose 1 (vorne in Brusthöhe). Fortschritt p = (t - t_executing)
/ (t_E - t_executing), t_E = Ende der Bewegung (alle sieben Gelenke des rechten Arms bleiben danach innerhalb 0,2° ihres Endwerts;
Nils 17.12.: die Meldung „reached“ kommt am Roboter bei 95 bis 96 %, in der Simulation bei 97 bis 99 % der Bewegung), 0 bis 108 % in Schritten von 1 %, linear interpoliert, Winkel in Grad.
Schreibt v7_verlauf_pose1_sim.csv und _real.csv (je Lauf, durch nan getrennt) sowie _diff.csv
(Mittel Roboter minus Mittel Simulation je Prozentpunkt)."""
import csv, gzip, io, math, zipfile, sys
PMAX=1.08  # danach beginnt in der Simulation die nächste Fahrt (ab rund 109 % von t_E)
Z = zipfile.ZipFile("uni-2026-12-07/v7_sim_real.zip")
PRE = "v7_sim_real/aufzeichnungen/"
runs = sorted({n[len(PRE):].split("/")[0] for n in Z.namelist() if n.startswith(PRE) and n[len(PRE):].count("/") >= 1})
runs=[r for r in runs if r]
def lese(r):
    ist = gzip.decompress(Z.read(f"{PRE}{r}/ist.csv.gz")).decode()
    rd = list(csv.DictReader(l for l in io.StringIO(ist) if not l.startswith("#")))
    ev = list(csv.DictReader(l for l in io.StringIO(Z.read(f"{PRE}{r}/ereignisse.csv").decode()) if not l.startswith("#")))
    ex = [float(e["t_s"]) for e in ev if e["quelle"] == "status" and '"executing"' in e["inhalt"]]
    rc = [float(e["t_s"]) for e in ev if e["quelle"] == "status" and '"reached"' in e["inhalt"]]
    t0, t2 = ex[1], ex[2]
    # Ende der Bewegung t_E: ab hier bleiben alle sieben Gelenke des rechten Arms bis zum nächsten Schritt innerhalb 0,2° ihres Endwerts
    J = ["shoulder_pitch", "shoulder_roll", "shoulder_yaw", "elbow", "wrist_roll", "wrist_pitch", "wrist_yaw"]
    pts = [(float(d["t_s"]), [math.degrees(float(d["q_r_" + j])) for j in J]) for d in rd if t0 <= float(d["t_s"]) <= t2]
    fin = pts[-1][1]
    tE = next(p[0] for i, p in enumerate(pts) if all(abs(v - f) < 0.2 for q in pts[i:] for v, f in zip(q[1], fin)))
    return rd, t0, tE, t2
N=int(PMAX*100)
P=[i/100 for i in range(N+1)]
def interp(ts,vs,p):
    for i in range(1,len(ts)):
        if ts[i]>=p:
            a=(p-ts[i-1])/(ts[i]-ts[i-1]) if ts[i]>ts[i-1] else 0
            return vs[i-1]+a*(vs[i]-vs[i-1])
    return None
mean={}
for g,sel in (("real",[r for r in runs if r<"2026-12-07_15-40"]),("sim",[r for r in runs if r>"2026-12-07_15-40"])):
    curves=[]
    with open(f"v7_verlauf_pose1_{g}.csv","w") as f:
        f.write("p,schulter,ellbogen\n")
        for r in sel:
            rd,t0,t1,t2=lese(r); D=t1-t0
            if t2 is not None and (t2-t0)/D<PMAX: print(g,r,"nächster Schritt startet bei",round((t2-t0)/D,2))
            ts=[];s=[];e=[]
            for d in rd:
                t=(float(d["t_s"])-t0)/D
                if -0.02<=t<=PMAX+0.02:
                    ts.append(t);s.append(math.degrees(float(d['q_r_shoulder_pitch'])));e.append(math.degrees(float(d['q_r_elbow'])))
            cs=[interp(ts,s,p) for p in P]; ce=[interp(ts,e,p) for p in P]
            curves.append((cs,ce))
            for p,a,b in zip(P,cs,ce):
                if a is not None: f.write(f"{p*100:.0f},{a:.2f},{b:.2f}\n")
            f.write("nan,nan,nan\n")
    mean[g]=[[ (lambda v: sum(v)/len(v) if v else None)([c[k][i] for c in curves if c[k][i] is not None]) for i in range(N+1)] for k in (0,1)]
with open("v7_verlauf_pose1_diff.csv","w") as f:
    f.write("p,schulter,ellbogen\n")
    for i,p in enumerate(P):
        a=[mean['real'][k][i] for k in (0,1)]; b=[mean['sim'][k][i] for k in (0,1)]
        if None in a or None in b: continue
        f.write(f"{p*100:.0f},{a[0]-b[0]:.2f},{a[1]-b[1]:.2f}\n")
print('Endwerte (108 %):', open('v7_verlauf_pose1_diff.csv').read().split()[-1])
