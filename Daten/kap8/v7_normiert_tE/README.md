# Sim-Real-Vergleich, normiert auf das Ende der Bewegung (17.12.2026)

Nils 17.12.: Die Meldung „reached“ kommt, bevor der Arm stillsteht (Roboter bei 95–96 %, Simulation bei 97–99 % der Bewegung).
Als Ende der Bewegung t_E gilt deshalb der Zeitpunkt, ab dem alle sieben Gelenke des rechten Arms bis zum nächsten Schritt
innerhalb 0,2° ihres Endwerts bleiben. Schritte mit weniger als 1° Bewegung (Schritt 1, Arm schon in der Startpose) behalten die Meldung.

- `v7_normiert_tE.py`: Verlauf unterwegs, 101 Phasenpunkte von Beginn bis t_E, 100 Paare -> `paare_schritte.csv`, `summary.json`, `t_ende_bewegung.json` (Lauf, Pose, t_E − Beginn, Meldung − Beginn in s).
- `v7_ende_tE.py`: Handlage am Ende jeder Fahrt, einmal zur Meldung (gleiche Werte wie Tab. tab:v7 bis 17.12.) und einmal zu t_E -> `hand_ende_tE.csv` (Median, Min., Max. in mm; Roboter zu Ziel wie `v7_auswerten.py` mit der Taille des Simulationslaufs je Paar).

Aufruf: `python3 <skript> <G1>/g1pilot/tools/eval <entpackte aufzeichnungen aus ../uni-2026-12-07/v7_sim_real.zip> <ausgabe>` (braucht pinocchio, Code-Stand 7fe95c5).
