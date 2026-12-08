"""K5.1 aus V7-Aufzeichnungen: groesste Geschwindigkeit der Hand (TCP des Planers) waehrend der Fahrten.
Aufruf: python3 v7_handgeschwindigkeit.py <G1-eval-dir> <aufzeichnungen-dir> <out.csv> lauf1 lauf2 ...
TCP ueber Vorwaertskinematik (v6_armplaner.Model, wie v7_auswerten.py), Ist-Gelenkwinkel auf 100 Hz,
Geschwindigkeit als zentrale Differenz ueber 20 ms (+-10 ms), nur zwischen Fahrtbeginn (executing) und reached."""
import sys, os, gzip, shutil, tempfile, json
import numpy as np
evaldir, base, out = sys.argv[1:4]
sys.path.insert(0, evaldir)
import eval_common as ec
from v7_auswerten import Aufzeichnung
from v6_armplaner import Model
model = Model(ec.default_urdf()); g = model.geom
idx = {s: model.ap.joint_indices_for([s]) for s in ("left", "right")}
def tcp(q14, w):
    full = np.zeros(29); full[12:15] = w; full[15:29] = q14; g.set_base(full)
    return {s: g.fk(full[idx[s]][None], [s])[s]["tcp"][0] for s in ("left", "right")}
rows = []
for lauf in sys.argv[4:]:
    src = os.path.join(base, lauf); tmp = tempfile.mkdtemp()
    for f in os.listdir(src):
        p = os.path.join(src, f)
        if f.endswith(".gz"):
            with gzip.open(p, "rb") as i, open(os.path.join(tmp, f[:-3]), "wb") as o: shutil.copyfileobj(i, o)
        else: shutil.copy(p, tmp)
    A = Aufzeichnung(tmp)
    for k, st in enumerate(A.steps):
        t0 = A.step_start(st); t1 = st.get("t_ende")
        if t0 is None or t1 is None: continue
        grid = np.arange(t0, float(t1), 0.01)
        if len(grid) < 3: continue
        P = np.array([tcp(A.q_at(t), A.waist_at(t))["right"] for t in grid])
        v = np.linalg.norm(P[2:] - P[:-2], axis=1) / 0.02
        rows.append([lauf, A.mode, k + 1, st.get("pose"), round(float(t1) - t0, 3), round(float(v.max()) * 1000, 1)])
    shutil.rmtree(tmp)
with open(out, "w") as f:
    f.write("lauf,betriebsart,schritt,pose,dauer_s,v_hand_max_mm_s\n")
    for r in rows: f.write(",".join(str(x) for x in r) + "\n")
for m in sorted({r[1] for r in rows}):
    vs = [r[5] for r in rows if r[1] == m]
    print(m, len(vs), "Fahrten, max", max(vs), "median", float(np.median(vs)))
