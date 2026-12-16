"""Handlage am Ende jeder Fahrt, einmal zur Meldung 'reached' (wie v7_auswerten.py) und einmal zum Ende der Bewegung t_E."""
import sys, os, glob, json, csv
import numpy as np
EVAL, AUF, OUT = sys.argv[1:4]
sys.path.insert(0, EVAL)
from v7_auswerten import Aufzeichnung
import eval_common as ec
from v6_armplaner import Model
model = Model(ec.default_urdf()); g = model.geom
idx = model.ap.joint_indices_for(["right"])
REAL = {"15-10-02","15-12-45","15-13-24","15-14-03","15-14-39","15-15-14","15-15-52","15-37-42","15-38-18","15-38-53"}
def tcp(q14, w):
    full = np.zeros(29); full[12:15] = w; full[15:29] = q14; g.set_base(full)
    return g.fk(full[idx][None], ["right"])["right"]["tcp"][0]
def t_E(A, k):
    s = A.steps[k]; t0, tr = A.step_start(s), float(s["t_ende"])
    t2 = A.step_start(A.steps[k + 1]) if k + 1 < len(A.steps) else A.ist_t[-1]
    sel = (A.ist_t >= t0) & (A.ist_t <= t2); ts, qs = A.ist_t[sel], np.degrees(A.ist_q[sel][:, 7:14])
    if np.abs(qs - qs[0]).max() < 1.0: return tr
    ok = np.all(np.abs(qs - qs[-1]) < 0.2, axis=1); i = len(ok)
    while i > 0 and ok[i - 1]: i -= 1
    return ts[i]
R = {}
for f in sorted(glob.glob(os.path.join(AUF, "*"))):
    A = Aufzeichnung(f); n = os.path.basename(f)[-8:]; out = []
    for k, s in enumerate(A.steps):
        pose = A.summary.get("posen", {}).get(s["pose"], {})
        res = {"pose": s["pose"], "schritt": k + 1}
        for lab, t in (("reached", float(s["t_ende"])), ("tE", t_E(A, k))):
            q = A.q_at(t); w = A.waist_at(t)
            qg = q.copy(); qg[7:14] = pose["right_arm"]
            res[lab] = (tcp(q, w) * 1000.0, tcp(qg, w) * 1000.0, qg, w)
        out.append(res)
    R[n] = out
sim = [r for r in R if r not in REAL]; real = [r for r in R if r in REAL]
rows = []
for lab in ("reached", "tE"):
    for k in range(len(R[sim[0]])):
        sz = [np.linalg.norm(R[a][k][lab][0] - R[a][k][lab][1]) for a in sim]
        # wie v7_auswerten.py: Ziel mit der Taille des Simulationslaufs, je Paar
        rz = [np.linalg.norm(R[b][k][lab][0] - tcp(R[a][k][lab][2], R[a][k][lab][3]) * 1000.0) for a in sim for b in real]
        sr = [np.linalg.norm(R[a][k][lab][0] - R[b][k][lab][0]) for a in sim for b in real]
        rr = [np.linalg.norm(R[a][k][lab][0] - R[b][k][lab][0]) for i, a in enumerate(real) for b in real[i + 1:]]
        ss = [np.linalg.norm(R[a][k][lab][0] - R[b][k][lab][0]) for i, a in enumerate(sim) for b in sim[i + 1:]]
        f = lambda v: [round(float(np.median(v)), 1), round(float(min(v)), 1), round(float(max(v)), 1)]
        rows.append([lab, k + 1, R[sim[0]][k]["pose"], *f(sz), *f(rz), *f(sr), *f(rr), *f(ss)])
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "hand_ende_tE.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["ende", "schritt", "pose"] + [f"{a}_{b}" for a in ("sim_ziel", "rob_ziel", "sim_rob", "rob_rob", "sim_sim") for b in ("median", "min", "max")])
    w.writerows(rows)
for r in rows: print(r)
