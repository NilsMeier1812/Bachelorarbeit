"""Kap. 8, Versuch V1 (Eigenleistung, Claude für Nils, 25.11.2026).
Aufruf: python3 v1_betriebsart.py <Pfad zu G1/g1pilot> [--csv v1_betriebsart.csv]
Bezugsstand: G1 Branch BA-Stable @ 7fe95c5 (14.12.2026 neu erzeugt, vorher c50a8bf mit 60 Stellen in 10 Dateien).

V1: Stellen im Python-Code, an denen die Betriebsart (Sim/Real) ausgewertet wird.
Zaehlt per AST: Aufrufe is_sim_mode()/_sim_mode(...), Zugriffe auf Attribut/Name 'sim_mode',
Lesen von G1_SIM_MODE ueber os.getenv/env.get. Keine Kommentare, Docstrings, Importe."""
import ast, sys, pathlib, collections
root = pathlib.Path(sys.argv[1])
res = collections.OrderedDict()
for f in sorted(root.rglob("*.py")):
    rel = f.relative_to(root)
    if rel.parts[0] == "test": continue
    try: tree = ast.parse(f.read_text(encoding="utf-8"))
    except Exception: continue
    lines = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            fn = n.func
            name = fn.id if isinstance(fn, ast.Name) else fn.attr if isinstance(fn, ast.Attribute) else None
            if name in ("is_sim_mode", "_sim_mode"):
                lines.add(n.lineno)
            if name in ("getenv", "get") and n.args and isinstance(n.args[0], ast.Constant) and n.args[0].value == "G1_SIM_MODE":
                lines.add(n.lineno)
        elif isinstance(n, ast.Attribute) and n.attr == "sim_mode" and isinstance(n.ctx, ast.Load):
            lines.add(n.lineno)
    if lines: res[str(rel)] = sorted(lines)
# Zweckgruppen je Fundstelle (Datei, Zeile), von Hand nach Lesen des Codes zugeordnet (BA-Stable @ c50a8bf),
# am 14.12.2026 per Zeilenabgleich auf 7fe95c5 übertragen, neue Stellen von Hand zugeordnet.
G = {
 'Verbindung': [('g1pilot/utils/common.py', 28), ('g1pilot/utils/common.py', 38), ('g1pilot/utils/common.py', 53)],
 'Fortbewegung und Onboard-Regler': [('g1pilot/manipulation/arm_controller.py', 2635), ('g1pilot/teleoperation/demo_gui.py', 1495), ('g1pilot/teleoperation/demo_gui.py', 1680), ('g1pilot/teleoperation/demo_gui.py', 1925), ('g1pilot/teleoperation/demo_gui.py', 1931), ('g1pilot/teleoperation/phone/link.py', 250), ('g1pilot/teleoperation/phone/link.py', 420), ('g1pilot/teleoperation/ps4_arm_teleop.py', 959)],
 'Taille': [('g1pilot/manipulation/arm_controller.py', 1211), ('g1pilot/manipulation/arm_controller.py', 1212), ('g1pilot/manipulation/arm_controller.py', 1992), ('g1pilot/manipulation/arm_controller.py', 2139), ('g1pilot/manipulation/arm_controller.py', 2167), ('g1pilot/manipulation/arm_controller.py', 2231), ('g1pilot/manipulation/arm_controller.py', 2288)],
 'Start, Übergabe und Schutz': [('g1pilot/manipulation/arm_controller.py', 1080), ('g1pilot/manipulation/arm_controller.py', 1518), ('g1pilot/manipulation/arm_controller.py', 2053), ('g1pilot/manipulation/arm_controller.py', 2151), ('g1pilot/manipulation/arm_controller.py', 2587), ('g1pilot/manipulation/arm_controller.py', 2646), ('g1pilot/teleoperation/demo_gui.py', 1101), ('g1pilot/teleoperation/demo_gui.py', 1189), ('g1pilot/teleoperation/demo_gui.py', 2687), ('g1pilot/teleoperation/demo_gui.py', 2690), ('g1pilot/teleoperation/demo_gui.py', 2714), ('g1pilot/teleoperation/phone/link.py', 233), ('g1pilot/teleoperation/phone/link.py', 408), ('g1pilot/teleoperation/ps4_arm_teleop.py', 1319)],
 'Hände': [('g1pilot/utils/hand_profile.py', 47), ('g1pilot/utils/hand_profile.py', 58), ('g1pilot/utils/hand_profile.py', 88)],
 'Anzeige und Bedienoberfläche': [('g1pilot/manipulation/arm_controller.py', 2332), ('g1pilot/teleoperation/demo_gui.py', 1098), ('g1pilot/teleoperation/demo_gui.py', 1107), ('g1pilot/teleoperation/demo_gui.py', 1138), ('g1pilot/teleoperation/demo_gui.py', 1212), ('g1pilot/teleoperation/demo_gui.py', 1223), ('g1pilot/teleoperation/demo_gui.py', 1383), ('g1pilot/teleoperation/demo_gui.py', 1398), ('g1pilot/teleoperation/demo_gui.py', 1410), ('g1pilot/teleoperation/demo_gui.py', 1411), ('g1pilot/teleoperation/demo_gui.py', 1412), ('g1pilot/teleoperation/demo_gui.py', 1434), ('g1pilot/teleoperation/demo_gui.py', 1436), ('g1pilot/teleoperation/demo_gui.py', 1442), ('g1pilot/teleoperation/demo_gui.py', 1512), ('g1pilot/teleoperation/demo_gui.py', 1557), ('g1pilot/teleoperation/demo_gui.py', 2656), ('g1pilot/teleoperation/demo_gui.py', 2694), ('g1pilot/teleoperation/demo_gui.py', 2860), ('g1pilot/teleoperation/phone/link.py', 107), ('g1pilot/teleoperation/phone/link.py', 405), ('g1pilot/teleoperation/phone/link.py', 439), ('g1pilot/teleoperation/phone/link.py', 468)],
 'Diagnosewerkzeuge (nur Simulation)': [('g1pilot/tools/sim_arm_monitor.py', 55), ('g1pilot/tools/sim_arm_wiggle.py', 55), ('g1pilot/tools/sim_dds_check.py', 44), ('g1pilot/tools/sim_leg_hold.py', 68)],
 'Messwerkzeug der Evaluation': [('tools/eval/eval_common.py', 51)],
}
gefunden = {(k, l) for k, v in res.items() for l in v}
zugeordnet = [x for v in G.values() for x in v]
tot = 0
for k, v in res.items():
    tot += len(v); print(f"{len(v):3d}  {k}  {v}")
print(f"Summe: {tot} Stellen in {len(res)} Dateien")
fehlt = gefunden - set(zugeordnet); zuviel = set(zugeordnet) - gefunden
print("nicht zugeordnet:", sorted(fehlt) or "keine", "| veraltet:", sorted(zuviel) or "keine")
if "--csv" in sys.argv:
    with open(sys.argv[sys.argv.index("--csv") + 1], "w", encoding="utf-8") as f:
        # Semikolon als Trenner (Gruppennamen enthalten Kommas); idx für pgfplots, absteigend sortiert
        f.write("idx;anzahl;gruppe\n")
        for i, (g, v) in enumerate(sorted(G.items(), key=lambda kv: len(kv[1]))):
            f.write(f"{i};{len(v)};{g}\n")
for g, v in G.items():
    print(f"{len(v):3d}  {g}")
