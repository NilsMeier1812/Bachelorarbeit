# Headless-Messungen vom 03.12.2026 (Cloud, ohne ROS)

Werkzeuge aus G1 PR #69, Branch `claude/project-thread-1fr226`, Commit `057dcbf`
(= BA-Stable `b58d319` + Messwerkzeuge). Rechner: Cloud-VM, siehe `meta` in jeder
`summary.json` und im Kopf jeder CSV.

| Ordner | Versuch | Weg | Rohdaten |
|---|---|---|---|
| `v1_code_vergleich/` | V1 | Quelltext-Analyse | `abfragen.csv`, `launch.csv`, `images.csv`, `konfiguration.csv` |
| `v5_fortbewegung/` | V5 | MuJoCo-Nachbau mit dem Reglercode von loco_sim, ohne ROS/DDS, 3 Policies × 10 Läufe + 10 Stöße | `verlauf.csv.gz` (jede Probe, 50 Hz), `abschnitte.csv`, `stoesse.csv` |
| `v6_armplaner/` | V6 | Planer im eigenen Prozess, 64 Fälle × 10 | `laeufe.csv`, `faelle.csv` |

Hinweise:
- V5 headless ist kein Ersatz für die echte Sim (Bridge, DDS, Lockstep nachgebildet). Die
  Wiederholungen unterscheiden sich nur durch ein kleines Rauschen auf der Anfangsstellung
  der Beine (0,01 rad, Seed 12345).
- V1 zählt mit dem Werkzeug aus PR #69 anders als `Daten/kap8/v1_betriebsart.py` (77 Abfragen
  in 15 Dateien gegen 60 in 10): das Werkzeug zählt auch indirekte Abfragen und andere Dateien.
- V6: Robotermodell Rubber-Hand (Standard seit b58d319). Die Planer-Tischstudie aus Kap. 7
  (83 Fahrten × 3) ist eine eigene Messreihe.
