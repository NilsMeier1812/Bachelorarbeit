# Messdaten Uni, 04.12.2026 (G1 BA-Stable 955ac56/6119836)

Rohdaten aus `eval_paket_2026-12-04_11-39-07.zip` (Nils), große CSV als `.csv.gz` (unverändert, nur komprimiert).

## V4 Echtzeitfaktor (Sim, faps-pc, je 10 min, `mittag.sh`)
`v4_echtzeit/2026-12-04_10-08-05/` – `kreise.csv`, `echtzeitfaktor.csv`, `ereignisse.csv.gz` (jede Nachricht), `summary.json`.

| Lastfall | Echtzeitfaktor | Armregler Ist (Soll 250 Hz) | Armregler Zyklen > 1,5× Soll |
|---|---|---|---|
| stillstand | 0,99 | 248,0 Hz | 10,4 % |
| arm | 0,984 | 215,8 Hz | 18,7 % |
| gehen | 0,99 | 249,3 Hz | 9,6 % |

Sim-Zustand und Laufregler je ca. 49,2–49,5 Hz (Soll 50), Roboterzustand ca. 99,5 Hz. Diagramme fehlen (kein matplotlib im Container).

## V8 real: Not-Halt während einer Armfahrt (echter G1)
`v7_gelenkwinkel/` = vier Aufzeichnungen mit `--posen "Neben Box"`. Mit Not-Halt nur `08-56-00` und `09-12-01`
(`09-01-11`: Kollisions-Gate hielt an, kein Not-Halt; `09-11-33`: Pose erreicht, kein Not-Halt).
Auswertung `v8_real/` (`v8_real_auswerten.py`, Stand PR #72):

| Lauf | kp = 0 nach | Zielbewegung endet nach | Nachlauf zum Ziel | Absacken | Hand ruht nach |
|---|---|---|---|---|---|
| 08-56-00 | 96 ms | 98 ms | 7,5 mm | 158 mm | 2,2 s |
| 09-12-01 | 105 ms | 115 ms | 8,1 mm | 124 mm | > 5 s (Aufnahmeende) |

Am echten G1 schaltet NOT-HALT die Arme kraftlos und gedämpft (kp = 0), sie sacken ab. Zeiten ab Ankunft der
Not-Halt-Nachricht im Rekorder. Erst n = 2, weitere Läufe nötig.
