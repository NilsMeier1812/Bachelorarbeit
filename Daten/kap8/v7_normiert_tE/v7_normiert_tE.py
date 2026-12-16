#!/usr/bin/env python3
"""V7 mit normierter Fahrtdauer (17.12.2026, Nils: Ende = Ende der Bewegung t_E statt Meldung 'reached'): jede Fahrt (Beginn bis t_E) wird auf
Phase 0..1 (101 Punkte) abgebildet, dann Simulation gegen Roboter je Phase verglichen.
Gelenke rechter Arm (Grad) und Lage der rechten Hand (TCP wie v7_auswerten.py, mm).
Aufruf: python3 v7_normiert.py <G1/g1pilot/tools/eval> <aufzeichnungen> <out>"""
import csv, glob, json, os, sys
import numpy as np
EVAL, AUF, OUT = sys.argv[1:4]
sys.path.insert(0, EVAL)
os.makedirs(OUT, exist_ok=True)
from v7_auswerten import Aufzeichnung
import eval_common as ec
from v6_armplaner import Model
model = Model(ec.default_urdf()); g = model.geom
idx = model.ap.joint_indices_for(["right"])
PH = np.linspace(0, 1, 101)
REAL = {"15-10-02","15-12-45","15-13-24","15-14-03","15-14-39","15-15-14","15-15-52","15-37-42","15-38-18","15-38-53"}
def tcp(q14, w):
    full = np.zeros(29); full[12:15] = w; full[15:29] = q14; g.set_base(full)
    return g.fk(full[idx][None], ["right"])["right"]["tcp"][0]
runs = {}
TE = []
for f in sorted(glob.glob(os.path.join(AUF, "*"))):
    A = Aufzeichnung(f); name = os.path.basename(f)[-8:]
    steps = []
    for s in A.steps:
        t0, tr = A.step_start(s), s.get("t_ende")
        # Ende der Bewegung t_E (Nils 17.12.): ab hier bleiben alle sieben Gelenke des rechten Arms bis zum
        # nächsten Schritt innerhalb 0,2 Grad ihres Endwerts; Endwert = letzter Wert vor dem nächsten Schritt
        k = A.steps.index(s)
        t2 = A.step_start(A.steps[k + 1]) if k + 1 < len(A.steps) else A.ist_t[-1]
        sel = (A.ist_t >= t0) & (A.ist_t <= t2)
        ts, qs = A.ist_t[sel], np.degrees(A.ist_q[sel][:, 7:14])
        ok = np.all(np.abs(qs - qs[-1]) < 0.2, axis=1)
        i = len(ok)
        while i > 0 and ok[i - 1]: i -= 1
        t1 = ts[i] if np.abs(qs - qs[0]).max() >= 1.0 else tr  # Schritt ohne nennenswerte Bewegung (unter 1 Grad): Meldung bleibt das Ende
        TE.append((os.path.basename(f)[-8:], s["pose"], round(t1 - t0, 3), round(tr - t0, 3)))
        t = t0 + PH * (t1 - t0)
        q = A.ist_on(t)[:, 7:14]
        p = np.array([tcp(A.q_at(ti), A.waist_at(ti)) for ti in t])
        steps.append((s["pose"], np.degrees(q), p * 1000.0, t1 - t0))
    runs[name] = steps
sim = [r for r in runs if r not in REAL]; real = [r for r in runs if r in REAL]
rows = []
for a in sim:
    for b in real:
        for k, (sa, sb) in enumerate(zip(runs[a], runs[b])):
            dq = np.abs(sa[1] - sb[1]); dp = np.linalg.norm(sa[2] - sb[2], axis=1)
            rows.append([a, b, k + 1, sa[0], round(sa[3], 3), round(sb[3], 3),
                         round(dq.mean(), 3), round(dq.max(), 3),
                         *[round(x, 3) for x in dq.mean(axis=0)], *[round(x, 3) for x in dq.max(axis=0)],
                         round(dp.mean(), 2), round(dp.max(), 2)])
J = ["r_shoulder_pitch","r_shoulder_roll","r_shoulder_yaw","r_elbow","r_wrist_roll","r_wrist_pitch","r_wrist_yaw"]
head = ["sim","roboter","schritt","pose","dauer_sim_s","dauer_roboter_s","gelenk_mittel_grad","gelenk_max_grad",
        *[f"{j}_mittel_grad" for j in J], *[f"{j}_max_grad" for j in J], "hand_mittel_mm", "hand_max_mm"]
with open(os.path.join(OUT, "paare_schritte.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(head); w.writerows(rows)
R = np.array([r[6:] for r in rows], dtype=float); steps = np.array([r[2] for r in rows])
summ = {"paare": len(sim) * len(real), "phasenpunkte": len(PH), "je_schritt": {}, "gelenke": {}}
for k in sorted(set(steps)):
    m = R[steps == k]
    summ["je_schritt"][int(k)] = {"hand_mittel_mm_median": float(np.median(m[:, -2])), "hand_max_mm_median": float(np.median(m[:, -1])),
                                  "hand_max_mm_max": float(m[:, -1].max()), "gelenk_max_grad_median": float(np.median(m[:, 1])),
                                  "gelenk_max_grad_max": float(m[:, 1].max())}
for i, j in enumerate(J):
    summ["gelenke"][j] = {"mittel_grad_median": float(np.median(R[:, 2 + i])), "max_grad_max": float(R[:, 9 + i].max())}
summ["gesamt"] = {"gelenk_max_grad_max": float(R[:, 1].max()), "hand_max_mm_max": float(R[:, -1].max())}
json.dump(TE, open(os.path.join(OUT, "t_ende_bewegung.json"), "w"))
json.dump(summ, open(os.path.join(OUT, "summary.json"), "w"), indent=2)
print(json.dumps(summ, indent=1))
