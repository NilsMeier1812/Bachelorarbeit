# K5.1 Handgeschwindigkeit aus den V7-Aufzeichnungen (Auswertung 08.12.2026)

`v7_handgeschwindigkeit.py` (Auswertung in der Cloud, G1 BA-Stable `6d519dc`, FK wie `v7_auswerten.py`):
TCP der rechten Hand (`right_hand_point_contact`, Planer-Geometrie) aus den Ist-Gelenkwinkeln auf 100 Hz,
Geschwindigkeit als zentrale Differenz über 20 ms, nur zwischen Fahrtbeginn (executing) und `reached`.
Ergebnis je Fahrt in `v7_handgeschwindigkeit.csv` (10 Roboter- und 10 Simulationsläufe aus `../aufzeichnungen/`).

| Fahrt zu Pose | Roboter Median (Min–Max) mm/s | Simulation Median (Min–Max) mm/s |
|---|---|---|
| 1 vorne in Brusthöhe | 527 (421–648) | 212 (193–272) |
| 2 seitlich ausgestreckt | 358 (310–629) | 211 (195–250) |
| 3 vorne tief | 381 (252–650) | 205 (187–246) |
| 4 nah vor dem Körper | 193 (135–240) | 136 (124–155) |
| 5 zurück zur Startpose | 198 (151–256) | 199 (180–220) |

Stichprobe Soll-Befehl (Lauf 15-12-45, Fahrt zu Pose 1): am Roboter bis 430 mm/s, in der Simulation (15-43-11) bis 198 mm/s.
OFFEN: Der Armregler begrenzt im Realbetrieb auf `ee_velocity_limit` 0,25 m/s (`arm_controller.py:1175,1195,1634-1651@6d519dc`),
der Planer auf 0,95 davon. Warum der Befehl am Roboter darüber liegt, ist ungeklärt. Noch NICHT im Text verwendet.
