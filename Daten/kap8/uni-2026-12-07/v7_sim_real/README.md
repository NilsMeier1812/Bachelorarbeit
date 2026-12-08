# V7 Simulation gegen Roboter, 07.12.2026

Ablauf „V7“ (nur rechter Arm, Posen 5 → 1 → 2 → 3 → 4 → 5, je 0,5 s Pause), Aufzeichnung mit
`v7_gelenkwinkel_aufzeichnen.py` (Roboter: Ablauf in der Bedienoberfläche „Am Stück“, Simulation: `--trigger auto`).
Code-Stand am PC nicht mitgeschrieben (kein .git im Container), Auswertung mit G1 BA-Stable `6d519dc`.

- `aufzeichnungen/`: nur vollständige Läufe (6/6 Schritte erreicht).
  - Roboter (10): 15-10-02, 15-12-45, 15-13-24, 15-14-03, 15-14-39, 15-15-14, 15-15-52, 15-37-42, 15-38-18, 15-38-53.
  - Simulation (10): 15-42-08 bis 15-46-52, mit gestopptem Real-Container gemessen.
  - Nicht verwendet (im Zip von Nils): Simulation 15-20-05 (abgebrochen), 15-21-13 (leer), 15-20-18 und 15-22-40 bis 15-28-54
    (vollständig, aber parallel zum Real-Container, Simulation deutlich langsamer), Roboter 15-35-53 (leer), 15-36-16 (1/6).
- `vergleiche/`: `v7_auswerten.py <sim> <roboter>` für alle 100 Paare (a = Simulation, b = Roboter), je `gelenke.csv`,
  `hand_ende.csv`, `schritte.csv`, `summary.json` (Abgleich je Schritt am Fahrtbeginn).

Ergebnis rechte Hand am Ende jeder Pose, Median (Min–Max) über 100 Paare, in mm:

| Pose | Simulation zu Ziel | Roboter zu Ziel | Simulation zu Roboter |
|---|---|---|---|
| 5 Start | 0,2 (0,1–2,3) | 7,3 (3,4–7,7) | 7,4 (3,5–8,6) |
| 1 vorne Brusthöhe | 5,3 (3,9–6,5) | 32,6 (28,7–37,9) | 27,4 (22,4–34,1) |
| 2 seitlich | 4,4 (3,5–5,3) | 25,8 (22,7–27,2) | 21,8 (18,5–24,1) |
| 3 vorne tief | 5,6 (4,3–7,6) | 22,2 (17,3–27,8) | 16,5 (10,1–23,5) |
| 4 nah vor dem Körper | 4,5 (3,2–5,5) | 14,5 (13,2–17,5) | 10,4 (8,1–14,6) |
| 5 Ende | 2,4 (1,5–3,1) | 10,7 (9,4–12,5) | 8,6 (6,3–11,1) |

Gelenkwinkel rechter Arm, mittlere Abweichung (Median über Paare): Schulter Pitch 3,1°, Roll 3,1°, Yaw 1,9°, Ellbogen 6,0°,
Handgelenk Roll 1,5°, Pitch 1,6°, Yaw 1,8°; größter Einzelwert 42,2° (Ellbogen, mitten in einer Fahrt).
Fahrtdauer (Median) Simulation / Roboter: Pose 1 4,72 / 3,43 s, Pose 2 4,72 / 4,51 s, Pose 3 4,72 / 4,28 s, Pose 4 2,01 / 2,75 s, Ende 2,84 / 5,09 s.
Reglerverstärkung Arm: Roboter kp 60 / kd 1,5 (bringup_real.launch.py), Simulation kp 150 / kd 12 (arm_controller.py).

## Wiederholbarkeit (ausgewertet 08.12.2026)

`wiederholbarkeit/`: `v7_auswerten.py` für alle Paare innerhalb einer Umgebung, `real_<lauf>_<lauf>` (45 Paare Roboter)
und `sim_<lauf>_<lauf>` (45 Paare Simulation). Abstand der rechten Hand am Ende jeder Pose (`hand_ende.csv`, `abw_ab_mm`), Median / Max in mm:

| Pose | Simulation | Roboter |
|---|---|---|
| 5 Start | 0,1 / 2,6 | 2,6 / 5,2 |
| 1 vorne Brusthöhe | 0,8 / 2,6 | 2,9 / 9,7 |
| 2 seitlich | 0,8 / 1,8 | 2,9 / 6,9 |
| 3 vorne tief | 1,1 / 3,4 | 4,4 / 11,1 |
| 4 nah vor dem Körper | 0,8 / 2,4 | 1,4 / 4,3 |
| 5 Ende | 0,6 / 1,6 | 2,1 / 4,3 |

## Verlauf mit normierter Fahrtdauer (ausgewertet 08.12.2026, Wunsch Nils)

`normiert/v7_normiert.py` (nutzt `Aufzeichnung` und Vorwärtskinematik aus G1 `g1pilot/tools/eval/v7_auswerten.py`):
jede Fahrt vom Beginn (executing) bis `reached` auf 101 Phasenpunkte, Simulation gegen Roboter für alle 100 Paare.
`paare_schritte.csv` je Paar und Fahrt, `summary.json` zusammengefasst. Ergebnis: Gelenke rechter Arm im Mittel 0,4–1,8°
(Median über Paare je Gelenk), höchstens 11,3° (Ellbogen, Rückfahrt zur Startpose); größter Handabstand unterwegs je Fahrt
im Median 19–46 mm (Fahrten 2–6), höchstens 61 mm. Ohne Normierung waren es bis 42,2°.
